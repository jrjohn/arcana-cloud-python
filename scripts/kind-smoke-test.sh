#!/bin/bash
# K8s smoke test using kind for arcana-cloud-python
# Usage: ./scripts/kind-smoke-test.sh <image:tag> <protocol> [timeout_seconds]
#
# Examples:
#   ./scripts/kind-smoke-test.sh localhost:5000/arcana/python-app:build-42 grpc 480

set -euo pipefail

IMAGE="${1:-localhost:5000/arcana/python-app:latest}"
PROTOCOL="${2:-grpc}"
TIMEOUT="${3:-480}"

# Configuration
CLUSTER_NAME="arcana-ci-python-${PROTOCOL}"
IMAGE_ALIAS="arcana-cloud-python:ci"
NS="arcana-ci-kind-python"
NODE_PORT="30095"
MANIFEST="deployment/kubernetes/ci/kind-ci-grpc.yaml"

# Use isolated kubeconfig to avoid interference from concurrent Kind clusters
export KUBECONFIG="/tmp/kubeconfig-${CLUSTER_NAME}"

echo "=== Kind K8s Smoke Test: ${PROTOCOL} ==="
echo "    Cluster:  ${CLUSTER_NAME}"
echo "    Image:    ${IMAGE} → ${IMAGE_ALIAS}"
echo "    Manifest: ${MANIFEST}"
echo "    Timeout:  ${TIMEOUT}s"
echo "    Kubeconfig: ${KUBECONFIG}"

# ---------------------------------------------------------------------------
# Cleanup helper
# ---------------------------------------------------------------------------
cleanup() {
  echo "[cleanup] Disconnecting from kind network ..."
  docker network disconnect kind "$(hostname)" 2>/dev/null || true
  echo "[cleanup] Deleting kind cluster ${CLUSTER_NAME} ..."
  kind delete cluster --name "${CLUSTER_NAME}" 2>/dev/null || true
  rm -f "${KUBECONFIG}" 2>/dev/null || true
}
trap cleanup EXIT

# ---------------------------------------------------------------------------
# Create kind cluster
# ---------------------------------------------------------------------------
echo "[kind] Creating cluster ${CLUSTER_NAME} ..."
# This cluster is thrown away after the test, so etcd need not wait for the disk: on a busy
# host its fsync takes so long that kubeadm times out. Never do this where data must survive.
# extraArgs is a map in the kubeadm API v1beta3 and a list from v1beta4 on; kind applies the
# patch whose apiVersion its node image uses and skips the other one without a word, hence
# the check after the creation.
kind create cluster --name "${CLUSTER_NAME}" --wait 60s --kubeconfig "${KUBECONFIG}" --config - <<'EOF'
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
kubeadmConfigPatches:
  - |
    apiVersion: kubeadm.k8s.io/v1beta3
    kind: ClusterConfiguration
    etcd:
      local:
        extraArgs:
          unsafe-no-fsync: "true"
  - |
    apiVersion: kubeadm.k8s.io/v1beta4
    kind: ClusterConfiguration
    etcd:
      local:
        extraArgs:
          - name: unsafe-no-fsync
            value: "true"
EOF
docker exec "${CLUSTER_NAME}-control-plane" grep -q -- --unsafe-no-fsync=true /etc/kubernetes/manifests/etcd.yaml \
    || echo "WARNING: etcd still waits for fsync (kubeadm API changed?)"

# Rewrite kubeconfig server URL: 127.0.0.1 -> kind control-plane container IP
# (Jenkins runs inside Docker, so 127.0.0.1 in kubeconfig points to Jenkins itself, not the host)
# Connect Jenkins container to kind network so kubectl can reach the control plane
JENKINS_CONTAINER=$(hostname)
docker network connect kind "${JENKINS_CONTAINER}" 2>/dev/null || true

CP_IP=$(docker inspect "${CLUSTER_NAME}-control-plane" --format '{{.NetworkSettings.Networks.kind.IPAddress}}' 2>/dev/null)
if [ -n "${CP_IP}" ]; then
  echo "[kind] Rewriting kubeconfig server to ${CP_IP} (Jenkins joined kind network) ..."
  kubectl config set-cluster "kind-${CLUSTER_NAME}" --server="https://${CP_IP}:6443" --insecure-skip-tls-verify=true
fi

# Verify kubectl connectivity
echo "[kind] Verifying kubectl connectivity ..."
kubectl cluster-info 2>&1 | head -3

# ---------------------------------------------------------------------------
# Load image into kind
# ---------------------------------------------------------------------------
echo "[kind] Loading image ${IMAGE} as ${IMAGE_ALIAS} ..."

# Pull image from local registry if needed
if ! docker image inspect "${IMAGE}" > /dev/null 2>&1; then
  echo "[kind] Pulling ${IMAGE} from registry ..."
  docker pull "${IMAGE}"
fi

# Tag for kind (imagePullPolicy: Never)
docker tag "${IMAGE}" "${IMAGE_ALIAS}"
kind load docker-image "${IMAGE_ALIAS}" --name "${CLUSTER_NAME}"

# Pre-load infrastructure images using docker save/ctr import
# (kind load docker-image fails for multi-platform images like mysql)
CP_CONTAINER="${CLUSTER_NAME}-control-plane"
for INFRA_IMG in mysql:8.0 redis:7-alpine; do
  if docker image inspect "${INFRA_IMG}" > /dev/null 2>&1; then
    echo "[kind] Pre-loading ${INFRA_IMG} via docker save ..."
    docker save "${INFRA_IMG}" | docker exec -i "${CP_CONTAINER}" \
      ctr --namespace=k8s.io images import - 2>/dev/null || \
    echo "[kind] Warning: failed to pre-load ${INFRA_IMG}, will pull from registry"
  fi
done

# ---------------------------------------------------------------------------
# Apply manifest
# ---------------------------------------------------------------------------
echo "[k8s] Applying manifest ${MANIFEST} ..."
# Signing keys are random per run — nothing usable is committed to the repo
rand_hex() { openssl rand -hex 32 2>/dev/null || od -An -tx1 -N32 /dev/urandom | tr -d ' \n'; }
CI_JWT_SECRET_KEY="$(rand_hex)"
CI_SECRET_KEY="$(rand_hex)"
CI_GRPC_SHARED_SECRET="$(rand_hex)"
sed -e "s|\${CI_JWT_SECRET_KEY}|${CI_JWT_SECRET_KEY}|" \
    -e "s|\${CI_SECRET_KEY}|${CI_SECRET_KEY}|" \
    -e "s|\${CI_GRPC_SHARED_SECRET}|${CI_GRPC_SHARED_SECRET}|" \
    "${MANIFEST}" | kubectl apply -f -

# ---------------------------------------------------------------------------
# Wait for pods to be ready
# ---------------------------------------------------------------------------
wait_pods() {
  local elapsed=0
  local interval=10
  local label="$1"

  echo "[k8s] Waiting for pods (${label}) to be ready ..."
  while true; do
    local ready
    ready=$(kubectl get pods -n "${NS}" -l "app=${label}" \
      --field-selector=status.phase=Running \
      -o jsonpath='{.items[*].status.conditions[?(@.type=="Ready")].status}' 2>/dev/null || echo "")

    if [[ "${ready}" == *"True"* ]]; then
      echo "[k8s] Pod ${label} is ready after ${elapsed}s"
      return 0
    fi

    if [[ ${elapsed} -ge ${TIMEOUT} ]]; then
      echo "[k8s] TIMEOUT waiting for ${label} pods"
      echo "--- All pods in namespace ${NS} ---"
      kubectl get pods -n "${NS}" -o wide 2>&1 || true
      echo "--- Describe pod ${label} ---"
      kubectl describe pods -n "${NS}" -l "app=${label}" 2>&1 | tail -40 || true
      echo "--- Pod logs for ${label} ---"
      kubectl logs -n "${NS}" -l "app=${label}" --all-containers --tail=30 2>&1 || true
      return 1
    fi

    sleep ${interval}
    elapsed=$((elapsed + interval))
    # Print pod status every 120s for debugging
    if (( elapsed % 120 == 0 )); then
      echo "[k8s] --- Pod status at ${elapsed}s ---"
      kubectl get pods -n "${NS}" -o wide 2>&1 || true
    else
      echo "[k8s] ...${elapsed}s elapsed, waiting for ${label}"
    fi
  done
}

# Wait for all layers in order
wait_pods "arcana-ci-repository"
wait_pods "arcana-ci-service"
wait_pods "arcana-ci-controller"

# ---------------------------------------------------------------------------
# Get NodePort address
# ---------------------------------------------------------------------------
NODE_IP=$(kubectl get nodes -o jsonpath='{.items[0].status.addresses[?(@.type=="InternalIP")].address}' 2>/dev/null || echo "localhost")
BASE_URL="http://${NODE_IP}:${NODE_PORT}"

echo "[test] Smoke testing ${BASE_URL} ..."

# ---------------------------------------------------------------------------
# Wait for controller health
# ---------------------------------------------------------------------------
elapsed=0
interval=10
echo "[test] Waiting for controller health endpoint ..."
while true; do
  if curl -sf --max-time 5 "${BASE_URL}/health" > /dev/null 2>&1; then
    echo "[test] Controller is healthy after ${elapsed}s"
    break
  fi
  if [[ ${elapsed} -ge ${TIMEOUT} ]]; then
    echo "[test] TIMEOUT waiting for health endpoint"
    kubectl get pods -n "${NS}" 2>/dev/null || true
    exit 1
  fi
  sleep ${interval}
  elapsed=$((elapsed + interval))
  echo "[test] ...${elapsed}s elapsed"
done

# ---------------------------------------------------------------------------
# Smoke tests (self-contained — no python3/node dependency in Jenkins container)
# ---------------------------------------------------------------------------
PASS=0
FAIL=0

run_test() {
  local desc="$1"
  local expected="$2"
  local actual="$3"
  if echo "${actual}" | grep -qF "${expected}"; then
    echo "[PASS] ${desc}"
    PASS=$((PASS + 1))
  else
    echo "[FAIL] ${desc} — expected '${expected}' in: ${actual}"
    FAIL=$((FAIL + 1))
  fi
}

HEALTH=$(curl -sf --max-time 10 "${BASE_URL}/health" || echo '{}')
run_test "GET /health" "healthy" "${HEALTH}"

TIMESTAMP=$(date +%s%3N)
TEST_USER="kindsmoke${TIMESTAMP}"
TEST_EMAIL="${TEST_USER}@test.arcana"
TEST_PASS="KindSmoke@123!"

REGISTER=$(curl -sf --max-time 15 \
  -X POST "${BASE_URL}/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"${TEST_USER}\",\"email\":\"${TEST_EMAIL}\",\"password\":\"${TEST_PASS}\"}" \
  || echo '{"error":"register_failed"}')
# Python response: {"data":{"access_token":"...","refresh_token":"...","user":{...}}}
run_test "POST /api/v1/auth/register" "access_token" "${REGISTER}"

# Extract access_token using grep (no python3 in Jenkins container)
ACCESS_TOKEN=$(echo "${REGISTER}" | sed -n 's/.*"access_token" *: *"\([^"]*\)".*/\1/p' | head -1 || echo "")

if [[ -n "${ACCESS_TOKEN}" ]]; then
  LOGIN=$(curl -sf --max-time 15 \
    -X POST "${BASE_URL}/api/v1/auth/login" \
    -H "Content-Type: application/json" \
    -d "{\"username_or_email\":\"${TEST_USER}\",\"password\":\"${TEST_PASS}\"}" \
    || echo '{"error":"login_failed"}')
  run_test "POST /api/v1/auth/login" "access_token" "${LOGIN}"
else
  echo "[SKIP] Skipping login test (no token from register)"
  FAIL=$((FAIL + 1))
fi

# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------
TOTAL=$((PASS + FAIL))
echo ""
echo "=== Kind Results [${PROTOCOL}]: ${PASS}/${TOTAL} passed ==="

if [[ ${FAIL} -gt 0 ]]; then
  echo "KIND SMOKE TEST FAILED"
  exit 1
else
  echo "KIND SMOKE TEST PASSED"
  exit 0
fi
