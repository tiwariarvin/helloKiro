# Task Board

A small full-stack task management app that exercises the full dev stack:

| Layer | Tech |
|-------|------|
| API | Python 3.15 + FastAPI, managed by **uv** |
| Web server | **Bun** + TypeScript, proxies API calls |
| UI | Vanilla HTML/CSS/JS (no build step) |
| Persistence | JSON file on the host (`data/tasks.json`) |

---

## Project structure

```
task-board/
  api/
    main.py          # FastAPI app — CRUD endpoints for tasks
    pyproject.toml   # uv project manifest
  web/
    server.ts        # Bun HTTP server — serves HTML and proxies /api/*
    index.html       # Single-page UI (three-column kanban board)
    package.json     # Bun project manifest
  data/
    tasks.json       # Persisted tasks (auto-created if missing)
  README.md
```

---

## Running

From the project root (where `docker-compose.yaml` lives):

**Start both services:**

```bash
docker compose up task-api task-web
```

**Start in the background:**

```bash
docker compose up -d task-api task-web
```

**Stop:**

```bash
docker compose down task-api task-web
```

Once running:

| Service | URL |
|---------|-----|
| UI (Bun) | http://localhost:3000 |
| API (FastAPI) | http://localhost:8001/docs |

The FastAPI interactive docs at `/docs` let you test every endpoint directly in the browser.

---

## How it works

### API (`task-api` service)

- `uv pip install` pulls FastAPI, uvicorn, and pydantic into the system Python on container start.
- Uvicorn runs `main:app` with `--reload` so Python changes apply without restarting the container.
- Tasks are stored in `data/tasks.json`, which is bind-mounted from the host, so data survives container restarts.

Endpoints:

| Method | Path | Action |
|--------|------|--------|
| `GET` | `/tasks` | List all tasks |
| `POST` | `/tasks` | Create a task |
| `PATCH` | `/tasks/{id}` | Update title, description, or status |
| `DELETE` | `/tasks/{id}` | Delete a task |

Task statuses: `todo` → `in-progress` → `done`.

### Web (`task-web` service)

- Bun serves `index.html` for all non-API routes.
- Requests to `/api/*` are proxied to `http://task-api:8001` (Docker's internal network), so the browser never needs to know the API port.
- The UI is a three-column kanban board. Cards show action buttons based on their current status (Start / Done / Reopen / Delete).

---

## Developing

Changes to `index.html` are picked up immediately on the next browser refresh — no rebuild needed.

Changes to `main.py` are picked up automatically by uvicorn's `--reload` flag.

Changes to `server.ts` require restarting the `task-web` container:

```bash
docker compose restart task-web
```
