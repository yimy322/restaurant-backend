FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# 1) dependencias primero: Docker cachea esta capa si requirements no cambia
COPY requirements-api.txt .
RUN pip install -r requirements-api.txt

# 2) codigo de la aplicacion
COPY app/ ./app/
COPY static/ ./static/
COPY seed.py .

EXPOSE 8000

# 1 solo worker: SQLite no tolera bien varios procesos escribiendo a la vez
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1", "--proxy-headers", "--forwarded-allow-ips", "*"]
