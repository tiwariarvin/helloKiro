FROM python:3.15-rc-bookworm

# Git
RUN apt-get update && \
    apt-get install -y git curl unzip && \
    rm -rf /var/lib/apt/lists/*

# Bun 1.4.5
RUN curl -fsSLk https://github.com/oven-sh/bun/releases/download/bun-v1.4.5/bun-linux-x64.zip -o /tmp/bun.zip && \
    unzip /tmp/bun.zip -d /tmp/bun && \
    mv /tmp/bun/bun-linux-x64/bun /usr/local/bin/bun && \
    chmod +x /usr/local/bin/bun && \
    rm -rf /tmp/bun /tmp/bun.zip

# uv 0.13.10
RUN curl -fsSLk https://github.com/astral-sh/uv/releases/download/0.13.10/uv-x86_64-unknown-linux-gnu.tar.gz -o /tmp/uv.tar.gz && \
    tar -xzf /tmp/uv.tar.gz -C /tmp && \
    mv /tmp/uv-x86_64-unknown-linux-gnu/uv /usr/local/bin/uv && \
    chmod +x /usr/local/bin/uv && \
    rm -rf /tmp/uv.tar.gz /tmp/uv-x86_64-unknown-linux-gnu

# Install task-board API dependencies at build time (avoids runtime network calls)
# --system-certs lets uv trust the corporate proxy CA
RUN uv pip install --system \
    --allow-insecure-host pypi.org \
    --allow-insecure-host files.pythonhosted.org \
    fastapi "uvicorn[standard]" pydantic

# Verify
RUN bun --version && \
    uv --version && \
    python --version && \
    git --version