"""Endpoints de solo lectura pensados para el agente de n8n (bot de Telegram).

Devuelven los datos ya listos para una IA: carta agrupada por categoria y
horarios en espanol con horas en formato HH:MM. Asi el agente no tiene que
cruzar IDs ni traducir dias, que es donde los modelos suelen equivocarse.
"""

from typing import Optional

from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.database import get_session
from app.models import Category, Dish, OpeningHour

router = APIRouter(prefix="/api/chatbot", tags=["chatbot"])

DIAS_ES = {
    "monday": "Lunes",
    "tuesday": "Martes",
    "wednesday": "Miércoles",
    "thursday": "Jueves",
    "friday": "Viernes",
    "saturday": "Sábado",
    "sunday": "Domingo",
}
ORDEN_DIAS = list(DIAS_ES.keys())


@router.get("/menu")
def obtener_menu(categoria: Optional[str] = None, session: Session = Depends(get_session)):
    """Carta agrupada por categoria. `categoria` es opcional (ej. 'Postres')."""
    filtro = (categoria or "").strip().lower()
    categorias = session.exec(select(Category).order_by(Category.id)).all()

    resultado = []
    for cat in categorias:
        if filtro and cat.name.lower() != filtro:
            continue
        platos = session.exec(
            select(Dish).where(Dish.category_id == cat.id).order_by(Dish.id)
        ).all()
        resultado.append(
            {
                "categoria": cat.name,
                "platos": [
                    {"nombre": p.name, "descripcion": p.description, "precio_soles": p.price}
                    for p in platos
                ],
            }
        )
    return resultado


@router.get("/horarios")
def obtener_horarios(session: Session = Depends(get_session)):
    """Horarios de lunes a domingo, en espanol y con horas HH:MM."""
    horarios = session.exec(select(OpeningHour)).all()
    horarios = sorted(
        horarios,
        key=lambda h: ORDEN_DIAS.index(h.day_of_week) if h.day_of_week in ORDEN_DIAS else 99,
    )
    return [
        {
            "dia": DIAS_ES.get(h.day_of_week, h.day_of_week),
            "apertura": h.open_time.strftime("%H:%M"),
            "cierre": h.close_time.strftime("%H:%M"),
        }
        for h in horarios
    ]