
# Arcana Cloud Python - Enterprise Flask Microservices Platform

[![Python](.github/badges/python-3-15-blue-svg-b08be6b1.svg)](https://www.python.org/downloads/)
[![Flask](.github/badges/flask-3-1-3-green-svg-4fe465e2.svg)](https://flask.palletsprojects.com/)
[![gRPC](.github/badges/grpc-1-86-1-00add8-svg-e4d35fcd.svg)](https://grpc.io/)
![License](.github/badges/license-mit-blue-svg-cd905e0a.svg)

<!-- agent-managed badges START -->
<p align="center">
  <a href="https://arcana.boo/sonarqube/dashboard?id=python-app"><img src=".github/badges/quality-gate-ok-brightgreen-7365c32e.svg" alt="Quality Gate"></a>
  <a href="https://arcana.boo/jenkins/job/python-app-pipeline-mb/job/main/"><img src=".github/badges/build-passing-brightgreen-f2a434e1.svg" alt="Build"></a>
</p>
<!-- agent-managed badges END -->
<!-- arch-rank START -->
<p align="center">
  <img src=".github/badges/arch-qube-100-100-blue-2f391344.svg" alt="arch-qube">
  <img src=".github/badges/grade-a-brightgreen-1f1e6c73.svg" alt="Grade">
  <img src=".github/badges/arch-gate-pass-brightgreen-887cab17.svg" alt="Architecture Gate">
</p>
<!-- arch-rank END -->

Flask cloud platform template with a Controller → Service → Repository layering that can run
in one process or split into layers talking gRPC (default) or HTTP. Every item in **Key Features**
is wired into the running app and covered by tests, or explicitly marked *Experimental* with its
current state; the machine-checked mapping is [`docs/readme-claims.yaml`](docs/readme-claims.yaml)
(arch-qube rule `readme-claims`).

Earlier versions of this README published speed-ups ("2.78x / 6.30x faster"), test counts
("83/83", "100% coverage") and a self-assigned "A+ 92/100" rank that had no reproducible
measurement behind them in this repo; they were removed on 2026-12-10.

## Start here

| Task | Command / rule |
|---|---|
| AI coding agents (Claude Code, Codex, Cursor, Copilot, Gemini) | Read [`AGENTS.md`](AGENTS.md) first — it is the single source of the layering rules. A task is not done until `tools/arch-check.sh` exits 0. |
| New product | `tools/new-app.sh <app-name> <dest-dir>` — copies the full layered skeleton + `AGENTS.md` + checks and installs the git hooks. Do **not** copy individual folders into a new project: the rules and checks would not come along. |
| New feature | `tools/new-feature.sh <FeatureName>` |
| Fresh clone of this repo | Run `tools/install-hooks.sh` once (git does not install hooks on clone). |
| Architecture check | `tools/arch-check.sh` — needs Docker only; pulls the pinned arch-qube image (version in `tools/arch-qube.version`, kept current by Renovate) from public ghcr.io, no login. No Docker: use the `pipx` command in `AGENTS.md`. |
| No CI server needed | Run `tools/arch-check.sh` before every commit/PR (AI agents must run it before reporting done). If you do have CI, wire the same script in. |

## Key Features

- **3-Layer Clean Architecture** — Controller / Service / Repository with interface + `impl/` and a DI container
- **Dual protocol between layers** — gRPC (default) or HTTP REST, selected by `COMMUNICATION_PROTOCOL`
- **Deployment: monolithic and layered (Docker Compose)** — `deployment/monolithic/`, `deployment/layered/`
- **Kubernetes layered gRPC** — validated in CI on a kind cluster (`deployment/kubernetes/ci/kind-ci-grpc.yaml`); the fuller manifests in `k8s/` are not exercised by CI
- **Microservices mode** — Experimental: `deployment/docker-compose.microservices.yml` references a Dockerfile that does not exist and `DEPLOYMENT_LAYER=microservice` registers no routes
- **OAuth2-style JWT auth** with access + refresh tokens
- **Token revocation** — database-backed (`is_revoked`, revoke-all endpoint)
- **Role-based access** — `@token_required`, `@role_required` decorators
- **Password hashing** — Werkzeug `generate_password_hash` (no bcrypt)
- **Input validation** — Marshmallow schemas via `@validate_schema`
- **SQLAlchemy ORM** data access (parameterised queries)
- **CORS** — origins from `CORS_ORIGINS` (comma-separated, default `*`), applied to `/api/*`, never with credentials; the nginx proxy adds no CORS headers of its own
- **Rate limiting** — Flask-Limiter, default 200/day and 50/hour per client IP, counted in Redis (`REDIS_URL`) and, while Redis cannot be reached, by each process for itself; `/health` and `/ready` exempt; disable with `RATELIMIT_ENABLED=false`
- **Health probes** — `/health` and `/ready`
- **Celery background tasks** — Experimental: `app/tasks/` defines a worker, but no application code enqueues tasks

Not provided (removed from earlier README versions): Prometheus metrics / monitoring, XSS input
sanitisation, bcrypt, mypy in CI.

---

## 🚀 Quick Start

### Prerequisites

- Python 3.15+
- MySQL 8.0+
- Redis
- Docker & Docker Compose (optional)

### Local Development

```bash
git clone https://github.com/jrjohn/arcana-cloud-python.git
cd arcana-cloud-python
python3.15 -m venv venv && source venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env            # edit database / Redis settings
export FLASK_ENV=development    # without it, SECRET_KEY and JWT_SECRET_KEY are required
python scripts/init_db.py       # creates the tables (drops existing ones) and prints the passwords of the first users
export DEPLOYMENT_MODE=monolithic
python wsgi.py                  # port 5000; if macOS AirPlay uses it: PORT=5001 python wsgi.py

# In a second terminal
curl http://localhost:5000/health   # {"status": "healthy"}
```

### Docker

```bash
# The compose files have no default signing secrets
export SECRET_KEY=$(openssl rand -hex 32) JWT_SECRET_KEY=$(openssl rand -hex 32)
export INTERNAL_API_TOKEN=$(openssl rand -hex 32)      # layered only

# The base image of both modes
docker build -f docker/Dockerfile.base -t arcanacloud/arcana-cloud-base:1.0.0 .

# Monolithic (single app container): http://localhost:5001
docker compose -f deployment/monolithic/docker-compose.yml up -d --wait
# First start only: creates the tables (drops existing ones), prints the passwords of the first users
docker compose -f deployment/monolithic/docker-compose.yml exec app python scripts/init_db.py

# Layered (Controller / Service / Repository containers): http://localhost:5003
docker compose -f deployment/monolithic/docker-compose.yml down
docker compose -f deployment/layered/docker-compose.yml up -d --wait
# First start only: this mode has its own database
docker compose -f deployment/layered/docker-compose.yml exec repository-layer python scripts/init_db.py
```

### Configuration

```bash
DEPLOYMENT_MODE=monolithic          # monolithic | layered
DEPLOYMENT_LAYER=controller         # controller | service | repository (layered mode)
COMMUNICATION_PROTOCOL=grpc         # grpc (default) | http
DATABASE_URL=mysql+pymysql://user:pass@localhost:3306/arcana_cloud
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=                         # required, >= 32 characters: openssl rand -hex 32
JWT_SECRET_KEY=                     # signs the tokens, same rule
CORS_ORIGINS=https://app.example.com,https://admin.example.com
RATELIMIT_ENABLED=true
SERVICE_URL=localhost:50051         # layered: service layer
REPOSITORY_URL=localhost:50052      # layered: repository layer
```

`SECRET_KEY` and `JWT_SECRET_KEY` have no default: the application does not start when one is
missing, shorter than 32 characters or an example value. Only with `FLASK_ENV=development` or
`testing` may they stay unset; each process then uses a random value, logs a warning, and
sessions end at restart. Set them explicitly when you run several processes (layers, workers).

Layered mode is meant for a private network: the service and repository layers' internal
endpoints do not authenticate the caller, so do not publish their ports to the internet.

---

## 📖 API Documentation

### Base URL

```
http://localhost:5000/api/v1
```

### Authentication Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/auth/register` | User registration | ❌ |
| POST | `/auth/login` | User login | ❌ |
| POST | `/auth/logout` | User logout | ✅ Token |
| POST | `/auth/refresh` | Refresh access token | ✅ Refresh Token |
| GET | `/auth/me` | Get current user | ✅ Token |

### User Management Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/users` | List users (paginated) | ✅ Admin |
| POST | `/users` | Create user | ✅ Admin |
| GET | `/users/{id}` | Get user details | ✅ Token (own) or Admin |
| PUT | `/users/{id}` | Update user | ✅ Token (own) or Admin |
| DELETE | `/users/{id}` | Delete user | ✅ Admin |
| PUT | `/users/{id}/password` | Change password | ✅ Token (own) |
| POST | `/users/{id}/verify` | Verify user email | ✅ Admin |
| PUT | `/users/{id}/status` | Update user status | ✅ Admin |

### Example: User Registration

**Request:**
```bash
curl -X POST http://localhost:5000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "SecurePass123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

**Response (201 Created):**
```json
{
  "success": true,
  "message": "Registration successful",
  "data": {
    "access_token": "<ACCESS_TOKEN>",
    "refresh_token": "<REFRESH_TOKEN>",
    "token_type": "Bearer",
    "expires_in": 3600,
    "user": {
      "id": 1,
      "username": "johndoe",
      "email": "john@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "role": "USER",
      "is_active": true,
      "created_at": "2025-11-24T10:30:00Z"
    }
  }
}
```

📖 Request samples: [`docs/api/`](docs/api/)

---

## 🧪 Testing

```bash
# What CI runs (Jenkins "Unit Tests" stage)
docker compose -f docker-compose.test.yml run --rm --build test

# Locally
TEST_DATABASE_URL=sqlite:////tmp/arcana-test.db pytest
```

Measured 2026-12-28 with the CI command above: **867 passed, 0 skipped** (801 in `tests/unit`, 66 in
`tests/integration`), line coverage of `app/` **99%** (pytest-cov; CI fails below 80%). `tests/unit/test_security/test_route_access.py`
lists who may call each API route. In CI a skipped test fails the run.

Jenkins additionally runs a layered gRPC integration stage (`deployment/layered/docker-compose-ci-grpc.yml`)
and a kind-cluster gRPC stage.

---

## 📄 License

MIT License
