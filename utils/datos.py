"""Funciones auxiliares para cargar datos externos de prueba (CSV y JSON)."""

import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def _resolver_ruta(ruta_archivo):
    """Resuelve rutas relativas respecto a la raíz del proyecto."""
    ruta = Path(ruta_archivo)
    if not ruta.is_absolute():
        ruta = BASE_DIR / ruta
    return ruta


def leer_csv_login(ruta_archivo="datos/login.csv"):
    """Lee el archivo CSV de credenciales de login.

    Retorna una lista de tuplas (usuario, clave, debe_funcionar, descripcion)
    lista para usar con pytest.mark.parametrize.
    """
    ruta = _resolver_ruta(ruta_archivo)
    datos = []

    with ruta.open(mode="r", encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            usuario = fila["usuario"].strip()
            clave = fila["clave"].strip()
            debe_funcionar = fila["debe_funcionar"].strip().lower() == "true"
            descripcion = fila.get("descripcion", "").strip()
            datos.append((usuario, clave, debe_funcionar, descripcion))

    return datos


def leer_json_productos(ruta_archivo="datos/productos.json"):
    """Lee el archivo JSON de productos.

    Retorna la lista de diccionarios de productos para parametrización.
    """
    ruta = _resolver_ruta(ruta_archivo)

    with ruta.open(mode="r", encoding="utf-8") as archivo:
        return json.load(archivo)
