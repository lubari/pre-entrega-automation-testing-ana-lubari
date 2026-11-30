"""Tests POM de interacción con el carrito de compras."""

import pytest

from pages.inventory_page import InventoryPage


@pytest.mark.cart
def test_carrito_inicialmente_vacio(usuario_logueado):
    """Verifica que el carrito comienza vacío al iniciar sesión."""
    inventory_page = InventoryPage(usuario_logueado)

    assert inventory_page.carrito_vacio(), "El carrito debería estar vacío inicialmente"


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.cart
def test_agregar_primer_producto_y_verificar_en_carrito(usuario_logueado):
    """Verifica el agregado del primer producto y su presencia en la página del carrito."""
    inventory_page = InventoryPage(usuario_logueado)
    assert inventory_page.carrito_vacio(), "El carrito debería estar vacío inicialmente"

    nombre_producto = inventory_page.agregar_primer_producto()
    assert inventory_page.obtener_contador_carrito() == "1", (
        "El contador del carrito debería mostrar 1 producto"
    )

    cart_page = inventory_page.ir_al_carrito()
    assert cart_page.esta_en_pagina_carrito(), "No se redirigió a la página del carrito"
    assert cart_page.obtener_cantidad_productos() == 1, (
        f"Debería haber 1 producto en el carrito, pero hay {cart_page.obtener_cantidad_productos()}"
    )
    assert cart_page.contiene_producto(nombre_producto), (
        f"El producto '{nombre_producto}' no se encuentra en el carrito"
    )


@pytest.mark.cart
@pytest.mark.parametrize(
    "nombre_producto",
    [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Bolt T-Shirt",
    ],
)
def test_agregar_producto_especifico_parametrizado(usuario_logueado, nombre_producto):
    """Verifica el agregado al carrito de distintos productos específicos por nombre."""
    inventory_page = InventoryPage(usuario_logueado)
    inventory_page.agregar_producto(nombre_producto)

    assert inventory_page.obtener_contador_carrito() == "1"

    cart_page = inventory_page.ir_al_carrito()
    assert cart_page.esta_en_pagina_carrito()
    assert cart_page.contiene_producto(nombre_producto), (
        f"El producto '{nombre_producto}' no apareció en el carrito"
    )
