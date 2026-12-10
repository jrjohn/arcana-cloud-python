# Inter-layer gRPC access control

In layered / microservices deployments with `COMMUNICATION_PROTOCOL=grpc`, the
controller calls the service layer (`UserService`, port 50051) and the service layer
calls the repository layer (`RepositoryService`, port 50052) over gRPC. These gRPC
servers are **internal only**: no end user ever talks to them directly. End users
reach the system through the controller's HTTP API, which authenticates them with
their JWT as before.

| Caller | Endpoint | Authentication |
|---|---|---|
| End user | Controller HTTP API | User JWT (unchanged) |
| Controller -> service, service -> repository | gRPC (50051 / 50052) | Shared secret `GRPC_SHARED_SECRET` |
| Layers over HTTP (`COMMUNICATION_PROTOCOL=http`) | `/internal/*`, `/repository/*` | `INTERNAL_API_TOKEN` (see `internal-endpoint-security.md`) |

The two secrets are independent: `GRPC_SHARED_SECRET` protects the gRPC transport,
`INTERNAL_API_TOKEN` protects the internal HTTP transport. A deployment uses one
transport between layers, but setting both is harmless.

## How it works

- Every gRPC server is created with a server interceptor that reads the
  `x-internal-auth` metadata value, hashes it and the configured secret with SHA-256
  and compares the digests in constant time. A missing or wrong value is answered with
  `UNAUTHENTICATED` before any handler runs (including `HealthCheck`).
- Every inter-layer gRPC channel is wrapped with a client interceptor that adds the
  `x-internal-auth` metadata to each call automatically.
- Implementation: `app/grpc_protos/inter_layer_auth.py`.

The environment variable name, metadata key and minimum length are the same across
the Arcana Cloud implementations, so layers written in different languages can call
each other.

## Configuration

- `GRPC_SHARED_SECRET` — at least 32 characters, identical on the controller,
  service and repository containers. There is **no default**: a gRPC server refuses
  to start, and a gRPC client refuses to initialise, when it is unset or too short.
- Generate one with `openssl rand -hex 32`.
- Kubernetes: key `GRPC_SHARED_SECRET` in `arcana-cloud-secrets` (`k8s/secrets.yaml`).
  Never commit a real value.
- CI (Jenkins layered gRPC stage and the kind smoke test) generates a fresh random
  secret on every run.
- `scripts/start-grpc-*.sh` generate a random one per local run unless you export it.

## Network exposure

The service and repository gRPC ports are never published to the host: the CI
compose file uses `expose`, so they are reachable only on the compose network. In
Kubernetes they are `ClusterIP` services and must not be routed by an ingress. The
shared secret is defence in depth on top of that network isolation, not a
replacement for it. The channel itself is plaintext gRPC; run it inside a trusted
network or add mTLS / a service mesh if the network between layers is not trusted.
