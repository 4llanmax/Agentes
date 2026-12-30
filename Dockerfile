FROM debian:trixie-slim
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
    git curl ca-certificates build-essential pkg-config libssl-dev bubblewrap \
    php php-cli php-mbstring php-xml php-curl php-zip php-mysql php-pgsql php-sqlite3 \
    nodejs npm python3 python3-pip python3-venv \
    && rm -rf /var/lib/apt/lists/*
RUN curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y --profile minimal
ENV PATH="/root/.cargo/bin:/root/.local/bin:${PATH}"
RUN npm install -g @anthropic-ai/claude-code @openai/codex
RUN curl -fsSL https://antigravity.google/cli/install.sh | bash
WORKDIR /workspace