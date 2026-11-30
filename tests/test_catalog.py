"""Tests POM del catálogo de productos en la página de inventario."""

import pytest

from pages.inventory_page import InventoryPage


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.catalog
def test_titulo_y_url_catalogo(usuario_logueado):
    """Verifica la URL de inventario y el título de la página tras iniciar sesión."""
    inventory_page = InventoryPage(usuario_logueado)

    assert inventory_page.esta_en_pagina_inventario(), (
        "No se encuentra en la página de inventario"
    )
    assert inventory_page.obtener_titulo_pagina() == "Swag Labs", (
        f"Título inesperado: {inventory_page.obtener_titulo_pagina()}"
    )


@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.catalog
def test_productos_visibles_en_catalogo(usuario_logueado):
    """Verifica que el catálogo lista productos con nombre y precio en formato válido."""
    inventory_page = InventoryPage(usuario_logueado)

    assert inventory_page.obtener_cantidad_productos() > 0, (
        "No se encontraron productos en el catálogo"
    )

    primer_nombre = inventory_page.obtener_nombre_primer_producto()
    primer_precio = inventory_page.obtener_precio_primer_producto()
    assert primer_nombre, "El nombre del primer producto está vacío"
    assert primer_precio.startswith("$"), (
        f"Formato de precio inesperado: {primer_precio}"
    )


@pytest.mark.catalog
def test_elementos_interfaz_catalogo_visibles(usuario_logueado):
    """Verifica la visibilidad del carrito, menú hamburguesa y selector de ordenamiento."""
    inventory_page = InventoryPage(usuario_logueado)

    assert inventory_page.carrito_visible(), "El ícono del carrito no está visible"
    assert inventory_page.menu_visible(), "El menú hamburguesa no está visible"
    assert inventory_page.filtro_visible(), "El filtro de productos no está visible"
