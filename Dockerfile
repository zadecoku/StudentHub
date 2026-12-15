# syntax=docker/dockerfile:1.7
# Development and test images. A production image is planned for Phase 5 (docs/DEPLOYMENT.md).

ARG PYTHON_IMAGE=python:3.14.11-slim-trixie
ARG UV_IMAGE=ghcr.io/astral-sh/uv:0.13.15

FROM ${UV_IMAGE} AS uv

FROM ${PYTHON_IMAGE} AS base
ARG TARGETARCH
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    PATH="/opt/venv/bin:${PATH}"

RUN apt-get update \
    && apt-get install --yes --no-install-recommends gettext \
    && rm -rf /var/lib/apt/lists/*

COPY --from=uv /uv /usr/local/bin/uv
COPY ops/install_tailwind.sh /tmp/install_tailwind.sh
RUN sh /tmp/install_tailwind.sh /usr/local/bin/tailwindcss "${TARGETARCH}" && rm /tmp/install_tailwind.sh

RUN groupadd --gid 1000 app && useradd --uid 1000 --gid app --create-home app
WORKDIR /app

FROM base AS dev
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-install-project
COPY --chown=app:app . .
USER app
EXPOSE 8000
CMD ["sh", "ops/dev/start.sh"]

FROM dev AS e2e
USER root
# Playwright's bundled Node runtime needs libatomic, which the slim image omits.
RUN apt-get update \
    && apt-get install --yes --no-install-recommends libatomic1 \
    && rm -rf /var/lib/apt/lists/* \
    && playwright install --with-deps chromium \
    && chmod -R a+rx /root/.cache/ms-playwright \
    && mv /root/.cache/ms-playwright /opt/ms-playwright
ENV PLAYWRIGHT_BROWSERS_PATH=/opt/ms-playwright
USER app
