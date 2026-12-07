import pytest

from main import app


def test_status():
    response = app.test_client().get("/")

    assert response.status_code == 200
    assert response.get_json() == {"SERVIÇO": "OPSTACK", "STATUS": "OFFLINE"}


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
