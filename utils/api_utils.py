"""Utilidades HTTP con logging unificado para pruebas de API REST."""

import logging

import requests

logger = logging.getLogger("api")

BASE_URL = "https://reqres.in/api"
JSONPLACEHOLDER_BASE_URL = "https://jsonplaceholder.typicode.com"
DEFAULT_HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json",
}
DEFAULT_TIMEOUT = 15


def _construir_url(endpoint, base_url=BASE_URL):
    """Construye la URL completa combinando base_url y el endpoint indicado."""
    return f"{base_url.rstrip('/')}/{endpoint.lstrip('/')}"


def _combinar_headers(headers=None):
    """Combina los headers por defecto con headers personalizados opcionales."""
    combinados = DEFAULT_HEADERS.copy()
    if headers:
        combinados.update(headers)
    return combinados


def _ejecutar_request(metodo, endpoint, base_url=BASE_URL, headers=None, timeout=DEFAULT_TIMEOUT, **kwargs):
    """Ejecuta la petición HTTP y registra el resultado en el log de la suite."""
    url = _construir_url(endpoint, base_url=base_url)
    logger.info("HTTP %s %s", metodo, url)
    response = requests.request(
        method=metodo,
        url=url,
        headers=_combinar_headers(headers),
        timeout=timeout,
        **kwargs,
    )
    logger.info(
        "HTTP %s %s -> %s (%.2fs)",
        metodo,
        url,
        response.status_code,
        response.elapsed.total_seconds(),
    )
    return response


def get_request(endpoint, params=None, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP GET contra el endpoint indicado."""
    return _ejecutar_request(
        "GET",
        endpoint,
        base_url=base_url,
        params=params,
        headers=headers,
        timeout=timeout,
    )


def post_request(endpoint, payload=None, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP POST con cuerpo JSON contra el endpoint indicado."""
    return _ejecutar_request(
        "POST",
        endpoint,
        base_url=base_url,
        json=payload,
        headers=headers,
        timeout=timeout,
    )


def put_request(endpoint, payload=None, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP PUT con cuerpo JSON contra el endpoint indicado."""
    return _ejecutar_request(
        "PUT",
        endpoint,
        base_url=base_url,
        json=payload,
        headers=headers,
        timeout=timeout,
    )


def patch_request(endpoint, payload=None, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP PATCH con cuerpo JSON contra el endpoint indicado."""
    return _ejecutar_request(
        "PATCH",
        endpoint,
        base_url=base_url,
        json=payload,
        headers=headers,
        timeout=timeout,
    )


def delete_request(endpoint, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP DELETE contra el endpoint indicado."""
    return _ejecutar_request(
        "DELETE",
        endpoint,
        base_url=base_url,
        headers=headers,
        timeout=timeout,
    )
