FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml README.md alembic.ini ./
COPY app ./app
COPY migrations ./migrations
COPY backend_phase_one_seed.py ./backend_phase_one_seed.py
COPY scripts ./scripts

RUN pip install --no-cache-dir -e .

# اجعل المنفذ قابل للتغيير من env
ARG APP_PORT=8000
ENV APP_PORT=${APP_PORT}
EXPOSE ${APP_PORT}

# HEALTHCHECK بسيط على endpoint الصحة
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import os, sys, urllib.request; urllib.request.urlopen(f'http://localhost:{os.environ.get(\"APP_PORT\", \"8000\")}/api/v1/health'); sys.exit(0)"

# شغل الهجرات، ثم bootstrap/seed إذا كان موجوداً، ثم السيرفر
CMD ["sh", "-c", "alembic upgrade head && if [ -f backend_phase_one_seed.py ]; then python backend_phase_one_seed.py; fi && uvicorn app.main:app --host 0.0.0.0 --port ${APP_PORT}"]
