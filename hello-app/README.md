# hello-app

A minimal Python HTTP server that responds with `Hello, World!` on port 8000. It uses no third-party dependencies — only the Python standard library — and runs inside the shared `dev` Docker image defined at the project root.

---

## Files

| File | Purpose |
|------|---------|
| `main.py` | HTTP server entry point |
| `pyproject.toml` | Project metadata and Python version constraint |
| `README.md` | This file |

---

## Running with Docker Compose

From the project root (where `docker-compose.yaml` lives):

**Start only the hello-app service:**

```bash
docker compose up hello
```

**Start in the background:**

```bash
docker compose up -d hello
```

**Stop it:**

```bash
docker compose down hello
```

Once running, open your browser or use curl:

```bash
curl http://localhost:8000
# Hello, World!
```

---

## Running manually inside the dev container

If you are already inside the `dev` container shell (`docker compose exec dev bash`), you can run the app directly:

```bash
cd /workspace/hello-app
python main.py
```

Then from your host machine:

```bash
curl http://localhost:8000
```

> The `dev` container does not expose port 8000 by default. To use this approach, either add a port mapping to the `dev` service in `docker-compose.yaml`, or test from inside the container with `curl http://127.0.0.1:8000`.

---

## How it works

`main.py` uses Python's built-in `http.server` module. The `Handler` class responds to every `GET` request with a plain-text `Hello, World!` and a `200 OK` status. No frameworks or packages are needed.

The `pyproject.toml` file declares the project name and the minimum Python version (`>=3.12`), which satisfies the `python:3.15-rc-bookworm` base image used by the Docker setup.
