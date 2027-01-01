FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    HEXORA_MEMORY_DIR=/data/.hexora_memory

WORKDIR /app
COPY pyproject.toml setup.py README.md ./
COPY config.py main.py ./
COPY data ./data
COPY features ./features
COPY hexora ./hexora
RUN python -m pip install --no-cache-dir .

RUN groupadd --system hexora \
    && useradd --system --gid hexora --create-home hexora \
    && mkdir -p /data \
    && chown hexora:hexora /data

WORKDIR /data
USER hexora

ENTRYPOINT ["hexora"]
