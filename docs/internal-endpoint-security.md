# Internal layer endpoint access control

Layered HTTP deployments (`DEPLOYMENT_LAYER=controller|service|repository`,
`COMMUNICATION_PROTOCOL=http`) call each other over internal HTTP endpoints
(`/internal/*` on the service layer, `/repository/*` on the repository layer).

| Mode | Internal HTTP endpoints |
|---|---|
| `monolithic` | Not registered (services are called in-process) |
| `controller` | Not registered (controller is a client only) |
| `service` / `repository` over HTTP | Registered, shared secret required |
| any layer over gRPC | Not registered (layers talk gRPC) |

## Configuration

- `INTERNAL_API_TOKEN` — shared secret, at least 32 characters, identical on the
  controller, service, repository and Celery worker containers. There is no default:
  a service or repository layer refuses to start without it.
  Generate one with `python -c "import secrets; print(secrets.token_urlsafe(48))"`.
- Clients send it in the `X-Internal-Token` header automatically.
- Supply it through an env file or your orchestrator's secret store
  (`k8s/secrets.yaml` key `INTERNAL_API_TOKEN`); never commit a real value.

## Network exposure

Service (5001) and repository (5002) layers are internal-only: the layered compose
file uses `expose`, not `ports`, so they are reachable only on the compose network.
Only the controller port is published. In Kubernetes they are `ClusterIP` services
and must not be routed by an ingress.

## Rate limiting

Internal endpoints are not exempt from rate limiting; only requests that carry the
valid secret skip the limiter.
