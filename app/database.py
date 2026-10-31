import os
from pathlib import Path
from sqlmodel import SQLModel, Session, create_engine

# La URL se lee del entorno:
#   - Local:  sqlite:///./restaurant.db        (valor por defecto)
#   - Azure:  sqlite:////home/data/restaurant.db (4 barras = ruta absoluta, carpeta persistente)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./restaurant.db")

# echo=True imprime todo el SQL en consola; en Azure llenaria los logs, por eso es opcional
DB_ECHO = os.getenv("DB_ECHO", "false").lower() == "true"

# si es SQLite, nos aseguramos de que la carpeta del archivo exista (ej. /home/data)
if DATABASE_URL.startswith("sqlite:///"):
    Path(DATABASE_URL.removeprefix("sqlite:///")).parent.mkdir(parents=True, exist_ok=True)

connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, echo=DB_ECHO, connect_args=connect_args)


def create_db_and_tables() -> None:
    """crea todas las tablas definidas en app/models.py si no existen aun."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """se inyecta en cada endpoint con Depends(get_session)."""
    with Session(engine) as session:
        yield session