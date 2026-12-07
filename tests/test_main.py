import pytest

from main import app


def test_status():
    response = app.test_client().get("/")

    assert response.status_code == 200
    assert response.get_json() == {"SERVIÇO": "OPSTACK", "STATUS": "ONLINE"}


@pytest.mark.parametrize(
    ("route", "expected_text"),
    [
        ("/help", "Qual a sua duvida?"),
        ("/usuarios", "João Pedro"),
        ("/sobre", "Api direcionada aos usuarios"),
        ("/equipe", "Bento"),
    ],
)
def test_information_routes(route, expected_text):
    response = app.test_client().get(route)

    assert response.status_code == 200
    assert expected_text in response.get_data(as_text=True)


def test_unknown_route_returns_not_found():
    response = app.test_client().get("/rota-inexistente")

    assert response.status_code == 404


def test_status_rejects_post():
    response = app.test_client().post("/")

    assert response.status_code == 405
    allowed_methods = response.headers["Allow"].split(", ")
    assert "GET" in allowed_methods
    assert "POST" not in allowed_methods
