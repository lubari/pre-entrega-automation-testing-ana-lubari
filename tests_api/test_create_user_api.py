"""Tests de API parametrizados para el endpoint POST /api/users de ReqRes."""

from datetime import datetime, timezone

import pytest

from utils.api_utils import post_request

USUARIOS_A_CREAR = [
    ("Ana Lubari", "QA Automation Engineer"),
    ("Morpheus", "Leader"),
    ("Trinity", "Security Analyst"),
    ("Neo", "Backend Developer"),
]


@pytest.mark.api
@pytest.mark.regression
@pytest.mark.parametrize(
    "nombre, trabajo",
    USUARIOS_A_CREAR,
    ids=[f"{nombre}-{trabajo}" for nombre, trabajo in USUARIOS_A_CREAR],
)
def test_crear_usuario_api_parametrizado(nombre, trabajo):
    """Envía POST /api/users y valida status 201, datos creados y año actual en createdAt."""
    payload = {"name": nombre, "job": trabajo}
    response = post_request("users", payload=payload)

    assert response.status_code == 201, (
        f"Esperado 201 para '{nombre}', recibido {response.status_code}"
    )

    body = response.json()
    assert body.get("name") == nombre
    assert body.get("job") == trabajo
    assert body.get("id"), "La respuesta no incluyó un 'id' generado"

    created_at = body.get("createdAt", "")
    anio_actual = str(datetime.now(timezone.utc).year)
    assert anio_actual in created_at, (
        f"Se esperaba el año '{anio_actual}' en createdAt, recibido '{created_at}'"
    )
