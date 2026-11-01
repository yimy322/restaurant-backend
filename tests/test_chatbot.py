"""Pruebas de los endpoints que usa el agente de n8n."""


def test_menu_completo_agrupado(client):
    r = client.get("/api/chatbot/menu")
    assert r.status_code == 200
    categorias = [c["categoria"] for c in r.json()]
    assert categorias == ["Entradas", "Platos de Fondo", "Postres", "Bebidas"]
    assert all(len(c["platos"]) > 0 for c in r.json())


def test_menu_filtrado_por_categoria(client):
    r = client.get("/api/chatbot/menu", params={"categoria": "postres"})
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 1
    assert data[0]["categoria"] == "Postres"
    assert "Suspiro a la Limeña" in {p["nombre"] for p in data[0]["platos"]}


def test_menu_categoria_vacia_devuelve_todo(client):
    r = client.get("/api/chatbot/menu", params={"categoria": ""})
    assert len(r.json()) == 4


def test_horarios_en_espanol_y_ordenados(client):
    r = client.get("/api/chatbot/horarios")
    assert r.status_code == 200
    data = r.json()
    assert [h["dia"] for h in data] == [
        "Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo",
    ]
    domingo = data[-1]
    assert domingo["apertura"] == "12:00"
    assert domingo["cierre"] == "18:30"