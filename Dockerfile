FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN useradd --create-home --uid 10001 appuser
WORKDIR /app
COPY api ./api
COPY tools ./tools
USER appuser
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD python -c "import api.service" || exit 1
CMD ["python", "-c", "import api.service; print('castforge-api ready')"]
