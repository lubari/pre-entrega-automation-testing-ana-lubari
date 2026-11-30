"""Tests parametrizados de carrito alimentados desde datos/productos.json."""

import pytest

from pages.inventory_page import InventoryPage
from utils.datos import leer_json_productos

PRODUCTOS = leer_json_productos("datos/productos.json")


@pytest.mark.cart
@pytest.mark.regression
@pytest.mark.parametrize(
    "producto",
    PRODUCTOS,
    ids=[producto["nombre"] for producto in PRODUCTOS],
)
def test_agregar_producto_desde_json(usuario_logueado, producto):
    """Verifica el agregado individual al carrito de cada producto definido en el JSON."""
    nombre = producto["nombre"]
    xpath_boton = producto["xpath_add_button"]
    print(f"Agregando producto desde JSON: {nombre}")

    inventory_page = InventoryPage(usuario_logueado)
    inventory_page.agregar_producto_por_xpath(xpath_boton)

    assert inventory_page.obtener_contador_carrito() == "1", (
        f"Se esperaba 1 producto en el contador tras agregar '{nombre}'"
    )

    cart_page = inventory_page.ir_al_carrito()
    assert cart_page.esta_en_pagina_carrito(), "No se navegó a la página del carrito"
    assert cart_page.contiene_producto(nombre), (
        f"El producto '{nombre}' no aparece en el carrito"
    )


@pytest.mark.smoke
@pytest.mark.cart
def test_agregar_todos_los_productos_json_smoke(usuario_logueado):
    """Test de smoke que agrega todos los productos del JSON y valida el carrito."""
    inventory_page = InventoryPage(usuario_logueado)

    for producto in PRODUCTOS:
        inventory_page.agregar_producto_por_xpath(producto["xpath_add_button"])

    cantidad_esperada = len(PRODUCTOS)
    assert inventory_page.obtener_contador_carrito() == str(cantidad_esperada), (
        f"Se esperaban {cantidad_esperada} productos en el contador"
    )

    cart_page = inventory_page.ir_al_carrito()
    assert cart_page.esta_en_pagina_carrito()
    assert cart_page.obtener_cantidad_productos() == cantidad_esperada

    for producto in PRODUCTOS:
        assert cart_page.contiene_producto(producto["nombre"]), (
            f"Falta el producto '{producto['nombre']}' en el carrito"
        )
