# Optional: API gateway in front of the model (stretch goal)

**Status:** *Not on the critical path.* After the "only local" decision the lab doesn't need it. Keep it only if the mentor says the "service available through an API" part must be a deliverable, or if the team has spare time.

## Original idea (from the first draft)
A **Go gateway** in front of any OpenAI-compatible model server (here: Ollama at `localhost:11434`).

### API
- `POST /v1/chat/completions`, `GET /v1/models`, SSE streaming (OpenAI-compatible)
- `POST /v1/tasks/{task}` with `task ∈ {explain, review, tests, fix}`
- `Accept` header selects output: text · markdown report · code only

### Ops
- Hashed per-person API keys, per-key rate limit + quota
- Global queue; 429/503 + `Retry-After`
- Admin API (localhost only): batch keys, revoke, maintenance mode, usage
- Usage stats per key – **no prompt content stored**
- Docker image + docker-compose, load-test tool

### Docs & quality
PRD, architecture, OpenAPI spec, runbook, tests, linter, static analysis, design/code/security reviews.

## Minimal version worth building (≈1–2 days)
1. Go reverse proxy that forwards `/v1/*` to Ollama.
2. API-key check (hashed keys in a file) + simple per-key rate limit.
3. `Dockerfile` + `docker-compose.yml` (gateway container → `host.docker.internal:11434`).
4. OpenAPI file + 5 tests.

## How it could be used in the lab (bonus demo)
Jan runs the gateway on one laptop; the final exercise shows the `openai` Python client calling the gateway with a personal key – a link to the course topic (services, APIs, rate limiting).

## Owners
Jan (implementation, Docker) · Slava (testing, docs).
