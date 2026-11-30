"""Tests parametrizados de login alimentados desde datos/login.csv."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.datos import leer_csv_login

CASOS_LOGIN = leer_csv_login("datos/login.csv")


@pytest.mark.login
@pytest.mark.regression
@pytest.mark.parametrize(
    "usuario, clave, debe_funcionar, descripcion",
    CASOS_LOGIN,
    ids=[caso[3] for caso in CASOS_LOGIN],
)
def test_login_desde_csv(driver, usuario, clave, debe_funcionar, descripcion):
    """Test parametrizado que verifica el login con datos del archivo CSV."""
    login_page = LoginPage(driver)
    login_page.abrir_pagina().login(usuario, clave)

    if debe_funcionar:
        inventory_page = InventoryPage(driver)
        assert inventory_page.esta_en_pagina_inventario(), (
            f"Fallo en caso '{descripcion}': se esperaba ingreso al inventario para '{usuario}'"
        )
    else:
        mensaje_error = login_page.obtener_mensajes_error()
        assert "Epic sadface" in mensaje_error, (
            f"Fallo en caso '{descripcion}': se esperaba mensaje de error, se obtuvo '{mensaje_error}'"
        )


@pytest.mark.smoke
@pytest.mark.login
def test_login_usuario_valido_smoke(driver):
    """Test de smoke para verificar que al menos un login válido funciona correctamente."""
    usuario, clave, _, _ = next(caso for caso in CASOS_LOGIN if caso[2])

    login_page = LoginPage(driver)
    login_page.abrir_pagina().login(usuario, clave)

    inventory_page = InventoryPage(driver)
    assert inventory_page.esta_en_pagina_inventario(), (
        f"El smoke test de login falló para el usuario '{usuario}'"
    )
