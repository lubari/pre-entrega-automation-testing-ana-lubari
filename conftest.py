"""Fixtures globales de pytest para la suite de automatización de SauceDemo."""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver():
    """Inicializa una instancia limpia de Chrome optimizada por test y asegura su cierre."""
    chrome_options = Options()
    chrome_options.add_argument("--incognito")
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--disable-notifications")
    # Descomentar para ejecutar sin interfaz gráfica:
    # chrome_options.add_argument("--headless=new")
    # chrome_options.add_argument("--window-size=1920,1080")

    service = Service()
    driver_instance = webdriver.Chrome(service=service, options=chrome_options)
    driver_instance.implicitly_wait(5)
    driver_instance.set_page_load_timeout(25)

    try:
        yield driver_instance
    finally:
        driver_instance.quit()


@pytest.fixture(
    scope="session",
    params=[
        {"usuario": "standard_user", "password": "secret_sauce"},
        {"usuario": "problem_user", "password": "secret_sauce"},
        {"usuario": "performance_glitch_user", "password": "secret_sauce"},
    ],
)
def credenciales_validas(request):
    """Provee pares de credenciales válidas de SauceDemo para tests parametrizados."""
    return request.param


@pytest.fixture(
    scope="session",
    params=[
        {"usuario": "usuario_invalido", "password": "secret_sauce"},
        {"usuario": "standard_user", "password": "password_incorrecta"},
        {"usuario": "", "password": "secret_sauce"},
        {"usuario": "standard_user", "password": ""},
    ],
)
def credenciales_invalidas(request):
    """Provee combinaciones de credenciales inválidas para tests de fallo de login."""
    return request.param


@pytest.fixture(scope="session")
def usuario_bloqueado():
    """Provee las credenciales del usuario bloqueado de SauceDemo."""
    return {"usuario": "locked_out_user", "password": "secret_sauce"}


@pytest.fixture(scope="function")
def usuario_logueado(driver):
    """Inicia sesión con standard_user y retorna el driver en la página de inventario."""
    login_page = LoginPage(driver)
    login_page.abrir_pagina().login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.esta_en_pagina_inventario(), (
        "No se pudo iniciar sesión con el usuario estándar"
    )
    return driver
