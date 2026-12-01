# Docker Setup Summary

## Dockerfile

**Base image:** `python:3.15-rc-bookworm`

Builds a development image with four tools installed:

| Tool | Version | Install method |
|------|---------|----------------|
| git, curl, unzip | system | `apt-get` |
| Bun | 1.4.5 | Direct binary download from GitHub releases |
| uv | 0.13.10 | Direct binary download from GitHub releases |
| Python | 3.15-rc | Included in base image |

**Notes:**
- Bun and uv are downloaded directly as pre-built binaries (not via their installer scripts) to work around corporate proxy SSL certificate issues. Both curl calls use `-k` to skip certificate verification.
- Binaries are placed in `/usr/local/bin/` and made executable.
- A final `RUN` step verifies all four tools start correctly.

---

## docker-compose.yaml

Defines a single service called `dev`.

| Setting | Value |
|---------|-------|
| Service name | `dev` |
| Container name | `bun-python-dev` |
| Image tag | `python:3.15-rc-bookworm` |
| Working directory | `/workspace` |
| Volume | Current directory (`.`) mounted to `/workspace` |
| Keep-alive command | `tail -f /dev/null` |
| Environment variable | `UV_SYSTEM_PYTHON=1` (uv uses the system Python) |

**Notes:**
- `stdin_open: true` and `tty: true` allow interactive shell sessions (`docker exec -it`).
- The volume mount means changes on the host are immediately reflected inside the container without rebuilding.
- `UV_SYSTEM_PYTHON=1` tells uv to install packages into the system Python rather than requiring a virtual environment.

---

## Running the Setup

### Prerequisites

Docker Desktop must be running before any `docker` or `docker compose` command will work.

- **Windows / macOS:** Launch Docker Desktop from the Start Menu or Applications folder. Wait until the whale icon in the system tray shows "Docker Desktop is running".
- **Linux:** Start the Docker daemon with `sudo systemctl start docker` (enable on boot with `sudo systemctl enable docker`).

Verify Docker is ready:

```bash
docker info
```

### Build the image

```bash
docker compose build
```

This reads the `Dockerfile`, downloads the base image (`python:3.15-rc-bookworm`), and installs Bun, uv, and Git. Run this once initially and again whenever the `Dockerfile` changes.

### Start the service

```bash
docker compose up -d
```

The `-d` flag runs the container in the background. The `dev` container stays alive via the `tail -f /dev/null` keep-alive command.

### Open a shell inside the container

```bash
docker compose exec dev bash
```

You will land in `/workspace`, which is the bind-mounted copy of your project directory on the host.

### Verify tool versions

Inside the container shell:

```bash
bun --version      # 1.4.5
uv --version       # 0.13.10
python --version   # 3.15-rc
git --version
```

### Stop the service

```bash
docker compose down
```

This stops and removes the container. The bind-mounted files on the host are unaffected.
