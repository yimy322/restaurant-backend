"""Configuracion de pruebas: usa una base SQLite temporal, nunca la real."""
import os
import tempfile

# Las variables deben existir ANTES de importar la app
_tmp_dir = tempfile.mkdtemp()
os.environ["DATABASE_URL"] = f"sqlite:///{_tmp_dir}/test.db"
os.environ.setdefault("SECRET_KEY", "clave-solo-para-tests")
os.environ.setdefault("ADMIN_USERNAME", "admin")
os.environ.setdefault("ADMIN_PASSWORD_HASH", "hash-de-prueba")
os.environ.setdefault("GROQ_API_KEY", "gsk-de-prueba")

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402


@pytest.fixture(scope="session")
def client():
    # el "with" ejecuta el lifespan: crea tablas y corre el seed
    with TestClient(app) as c:
        yield c
