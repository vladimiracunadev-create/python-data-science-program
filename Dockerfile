FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PROGRAM_HOST=0.0.0.0
ENV PROGRAM_PORT=8000
ENV UV_PROJECT_ENVIRONMENT=/opt/venv
ENV PATH="/opt/venv/bin:$PATH"
WORKDIR /workspace
COPY --from=ghcr.io/astral-sh/uv:0.11 /uv /usr/local/bin/uv
RUN addgroup --system appuser && adduser --system --ingroup appuser appuser
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --group curso --no-cache
COPY . .
RUN mkdir -p /workspace/app/saved_notebooks && chown -R appuser:appuser /workspace
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 CMD python -c "from urllib.request import urlopen; urlopen('http://127.0.0.1:8000/health').read()"
CMD ["python", "-m", "app.app"]
