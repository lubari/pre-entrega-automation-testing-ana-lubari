"""Fixtures globales, logging unificado y hooks de reporte HTML para pytest."""

from datetime import datetime
import logging
import os
from pathlib import Path
import re

import pytest
from pytest_html import extras
from pytest_metadata.plugin import metadata_key
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

logger = logging.getLogger("suite")
BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
LOGS_DIR = BASE_DIR / "logs"


def pytest_configure(config):
    """Asegura los directorios de evidencia y registra metadata del reporte."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    metadata = config.stash.get(metadata_key, None)
    if metadata is not None:
        metadata["Autor"] = "Ana Victoria Lubari"
        metadata["Proyecto"] = "SauceDemo & API Automation Framework"


def pytest_html_report_title(report):
    """Define el título principal del reporte HTML generado por pytest-html."""
    report.title = "Reporte de Automatización QA — UI (SauceDemo) & API"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Registra resultado en logs/suite.log y adjunta captura ante fallos UI."""
    outcome = yield
    report = outcome.get_result()
    report_extras = getattr(report, "extras", [])

    if report.when == "call":
        if report.passed:
            logger.info("PASSED: %s (%.2fs)", item.nodeid, report.duration)
        elif report.failed:
            logger.error("FAILED: %s (%.2fs)", item.nodeid, report.duration)
        elif report.skipped:
            logger.warning("SKIPPED: %s", item.nodeid)

    if report.when in ("setup", "call") and report.failed:
        driver_instance = item.funcargs.get("driver") or item.funcargs.get(
            "usuario_logueado"
        )
        if driver_instance is not None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_seguro = re.sub(r"[^a-zA-Z0-9_.-]+", "_", item.name)
            ruta_captura = SCREENSHOTS_DIR / f"{nombre_seguro}_{timestamp}.png"

            try:
                SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
                driver_instance.save_screenshot(str(ruta_captura))
                screenshot_b64 = driver_instance.get_screenshot_as_base64()
                report_extras.append(extras.png(screenshot_b64))
                logger.error("Captura de fallo UI guardada en: %s", ruta_captura)
            except Exception as exc:  # pragma: no cover - protección ante cierre abrupto
                logger.error("No se pudo capturar pantalla en fallo UI: %s", exc)

    report.extras = report_extras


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

    if os.getenv("CI", "").lower() == "true" or os.getenv("HEADLESS", "").lower() == "true":
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--window-size=1920,1080")

    logger.info("Iniciando navegador Chrome para test UI")
    service = Service()
    driver_instance = webdriver.Chrome(service=service, options=chrome_options)
    driver_instance.implicitly_wait(5)
    driver_instance.set_page_load_timeout(25)

    try:
        yield driver_instance
    finally:
        logger.info("Cerrando navegador Chrome")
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
    logger.info("Autenticando usuario estándar para precondición UI")
    login_page = LoginPage(driver)
    login_page.abrir_pagina().login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    assert inventory_page.esta_en_pagina_inventario(), (
        "No se pudo iniciar sesión con el usuario estándar"
    )
    return driver
