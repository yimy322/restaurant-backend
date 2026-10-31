"""Pruebas de humo de la API: verifican que arranca y que el seed cargo los datos."""


def test_root_responde_ok(client):
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_categorias_del_seed(client):
    r = client.get("/api/categories/")
    assert r.status_code == 200
    nombres = {c["name"] for c in r.json()}
    assert {"Entradas", "Platos de Fondo", "Postres", "Bebidas"} <= nombres


def test_platos_del_seed(client):
    r = client.get("/api/dishes/")
    assert r.status_code == 200
    nombres = {p["name"] for p in r.json()}
    assert "Lomo Saltado Criollo" in nombres
    assert all(p["price"] > 0 for p in r.json())


def test_horarios_siete_dias(client):
    r = client.get("/api/opening-hours/")
    assert r.status_code == 200
    dias = {h["day_of_week"] for h in r.json()}
    assert dias == {"monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"}
