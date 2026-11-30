"""Tests de API para el endpoint GET /api/users de ReqRes."""

import pytest

from utils.api_utils import get_request

CLAVES_REQUERIDAS_USUARIO = ("id", "email", "first_name", "last_name")


@pytest.mark.api
@pytest.mark.smoke
def test_obtener_usuarios_pagina_1_claves_requeridas():
    """Hace GET a /api/users?page=1 y verifica id, email, first_name y last_name en cada usuario."""
    response = get_request("users", params={"page": 1})

    assert response.status_code == 200, (
        f"Esperado 200, recibido {response.status_code}"
    )

    body = response.json()
    assert body.get("page") == 1, f"Página inesperada: {body.get('page')}"
    usuarios = body.get("data", [])
    assert isinstance(usuarios, list) and len(usuarios) > 0, (
        "La lista de usuarios está vacía"
    )

    for usuario in usuarios:
        for clave in CLAVES_REQUERIDAS_USUARIO:
            assert clave in usuario, (
                f"Falta la clave '{clave}' en el usuario: {usuario}"
            )
            assert usuario[clave] is not None and usuario[clave] != "", (
                f"La clave '{clave}' está vacía en el usuario: {usuario}"
            )


@pytest.mark.api
def test_avatar_usuarios_termina_en_jpg():
    """Valida que la URL del campo avatar de cada usuario termine en .jpg."""
    response = get_request("users", params={"page": 1})

    assert response.status_code == 200
    usuarios = response.json().get("data", [])
    assert len(usuarios) > 0, "La lista de usuarios está vacía"

    for usuario in usuarios:
        avatar = usuario.get("avatar", "")
        assert avatar.endswith(".jpg"), (
            f"El avatar del usuario {usuario.get('id')} no termina en .jpg: '{avatar}'"
        )
