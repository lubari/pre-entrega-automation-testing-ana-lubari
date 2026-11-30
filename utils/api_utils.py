"""Utilidades HTTP para las pruebas de API REST (ReqRes y JSONPlaceholder)."""

import requests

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


def get_request(endpoint, params=None, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP GET contra el endpoint indicado."""
    return requests.get(
        _construir_url(endpoint, base_url=base_url),
        params=params,
        headers=_combinar_headers(headers),
        timeout=timeout,
    )


def post_request(endpoint, payload=None, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP POST con cuerpo JSON contra el endpoint indicado."""
    return requests.post(
        _construir_url(endpoint, base_url=base_url),
        json=payload,
        headers=_combinar_headers(headers),
        timeout=timeout,
    )


def put_request(endpoint, payload=None, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP PUT con cuerpo JSON contra el endpoint indicado."""
    return requests.put(
        _construir_url(endpoint, base_url=base_url),
        json=payload,
        headers=_combinar_headers(headers),
        timeout=timeout,
    )


def patch_request(endpoint, payload=None, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP PATCH con cuerpo JSON contra el endpoint indicado."""
    return requests.patch(
        _construir_url(endpoint, base_url=base_url),
        json=payload,
        headers=_combinar_headers(headers),
        timeout=timeout,
    )


def delete_request(endpoint, headers=None, timeout=DEFAULT_TIMEOUT, base_url=BASE_URL):
    """Ejecuta una petición HTTP DELETE contra el endpoint indicado."""
    return requests.delete(
        _construir_url(endpoint, base_url=base_url),
        headers=_combinar_headers(headers),
        timeout=timeout,
    )
