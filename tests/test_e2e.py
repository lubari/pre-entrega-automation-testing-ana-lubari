"""Tests POM de flujo completo end-to-end en SauceDemo."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.e2e
@pytest.mark.regression
def test_flujo_completo_login_catalogo_carrito_y_logout(driver):
    """Recorre el flujo completo: login, agregado/eliminación en carrito, regreso y logout."""
    # 1. Login
    login_page = LoginPage(driver)
    login_page.abrir_pagina().login("standard_user", "secret_sauce")

    # 2. Verificar catálogo y agregar dos productos
    inventory_page = InventoryPage(driver)
    assert inventory_page.esta_en_pagina_inventario(), "No se ingresó al inventario"
    assert inventory_page.obtener_cantidad_productos() > 0

    primer_producto = inventory_page.agregar_primer_producto()
    segundo_producto = "Sauce Labs Bike Light"
    inventory_page.agregar_producto(segundo_producto)
    assert inventory_page.obtener_contador_carrito() == "2"

    # 3. Ir al carrito y verificar ambos productos
    cart_page = inventory_page.ir_al_carrito()
    assert cart_page.esta_en_pagina_carrito(), "No se navegó al carrito"
    assert cart_page.obtener_cantidad_productos() == 2
    assert cart_page.contiene_producto(primer_producto)
    assert cart_page.contiene_producto(segundo_producto)

    # 4. Eliminar un producto y confirmar actualización
    cart_page.eliminar_producto(segundo_producto)
    assert cart_page.obtener_cantidad_productos() == 1
    assert cart_page.contiene_producto(primer_producto)
    assert not cart_page.contiene_producto(segundo_producto)

    # 5. Volver al catálogo y cerrar sesión
    inventory_page = cart_page.continuar_comprando()
    assert inventory_page.esta_en_pagina_inventario()
    assert inventory_page.obtener_contador_carrito() == "1"

    login_page = inventory_page.cerrar_sesion()
    assert login_page.esta_en_pagina_login(), (
        "No se redirigió al login tras cerrar sesión"
    )
