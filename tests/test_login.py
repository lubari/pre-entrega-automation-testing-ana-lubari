"""Tests POM de autenticación (login válido, inválido, bloqueado y parametrizado)."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.login
def test_login_exitoso_credenciales_validas(driver, credenciales_validas):
    """Verifica que los usuarios válidos ingresan correctamente al inventario."""
    login_page = LoginPage(driver)
    login_page.abrir_pagina().login(
        credenciales_validas["usuario"],
        credenciales_validas["password"],
    )

    inventory_page = InventoryPage(driver)
    assert inventory_page.esta_en_pagina_inventario(), "No se redirigió al inventario"


@pytest.mark.login
def test_login_fallido_credenciales_invalidas(driver, credenciales_invalidas):
    """Verifica que las credenciales inválidas muestran el mensaje de error esperado."""
    login_page = LoginPage(driver)
    login_page.abrir_pagina().login(
        credenciales_invalidas["usuario"],
        credenciales_invalidas["password"],
    )

    mensaje_error = login_page.obtener_mensajes_error()
    assert "Epic sadface" in mensaje_error, f"Mensaje inesperado: {mensaje_error}"


@pytest.mark.regression
@pytest.mark.login
def test_login_usuario_bloqueado(driver, usuario_bloqueado):
    """Verifica que un usuario bloqueado recibe el error de cuenta bloqueada."""
    login_page = LoginPage(driver)
    login_page.abrir_pagina().login(
        usuario_bloqueado["usuario"],
        usuario_bloqueado["password"],
    )

    mensaje_error = login_page.obtener_mensajes_error()
    assert "locked out" in mensaje_error.lower(), f"Mensaje inesperado: {mensaje_error}"


@pytest.mark.regression
@pytest.mark.login
@pytest.mark.parametrize(
    "usuario,password,deberia_funcionar",
    [
        ("standard_user", "secret_sauce", True),
        ("locked_out_user", "secret_sauce", False),
        ("problem_user", "secret_sauce", True),
        ("usuario_inexistente", "secret_sauce", False),
        ("standard_user", "clave_incorrecta", False),
        ("", "", False),
    ],
)
def test_login_parametrizado(driver, usuario, password, deberia_funcionar):
    """Valida múltiples combinaciones de login exitoso y fallido mediante parametrización."""
    login_page = LoginPage(driver)
    login_page.abrir_pagina().login(usuario, password)

    if deberia_funcionar:
        inventory_page = InventoryPage(driver)
        assert inventory_page.esta_en_pagina_inventario(), (
            f"Se esperaba login exitoso para '{usuario}'"
        )
    else:
        mensaje_error = login_page.obtener_mensajes_error()
        assert "Epic sadface" in mensaje_error, (
            f"Se esperaba mensaje de error para '{usuario}', pero se obtuvo: {mensaje_error}"
        )
