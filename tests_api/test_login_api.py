"""Tests de API parametrizados para el endpoint POST /api/login de ReqRes."""

import pytest

from utils.api_utils import post_request

CASOS_LOGIN_API = [
    (
        {"email": "eve.holt@reqres.in", "password": "cityslicka"},
        200,
        "token",
        "login_valido_retorna_token",
    ),
    (
        {"email": "eve.holt@reqres.in"},
        400,
        "error",
        "login_invalido_sin_password",
    ),
    (
        {"email": "peter@klaven"},
        400,
        "error",
        "login_invalido_otro_email_sin_password",
    ),
]


@pytest.mark.api
@pytest.mark.login
@pytest.mark.parametrize(
    "payload, status_esperado, clave_esperada, descripcion",
    CASOS_LOGIN_API,
    ids=[caso[3] for caso in CASOS_LOGIN_API],
)
def test_login_api_parametrizado(payload, status_esperado, clave_esperada, descripcion):
    """Valida respuestas 200 (con token) y 400 (con error) del endpoint /api/login."""
    response = post_request("login", payload=payload)

    assert response.status_code == status_esperado, (
        f"Caso '{descripcion}': esperado {status_esperado}, recibido {response.status_code}"
    )

    body = response.json()
    assert clave_esperada in body, (
        f"Caso '{descripcion}': falta la clave '{clave_esperada}' en {body}"
    )
    assert body[clave_esperada], (
        f"Caso '{descripcion}': el valor de '{clave_esperada}' está vacío"
    )
