"""Test E2E del ciclo de vida CRUD (POST, PATCH, DELETE) sobre /posts."""

import pytest
from faker import Faker

from utils.api_utils import (
    JSONPLACEHOLDER_BASE_URL,
    delete_request,
    patch_request,
    post_request,
)

MAX_RESPONSE_TIME_SECONDS = 5.0


@pytest.mark.api
@pytest.mark.e2e
def test_post_lifecycle_crud():
    """Valida el ciclo completo POST -> PATCH -> DELETE con asserts de esquema, tipo y tiempo."""
    fake = Faker("es_ES")
    titulo_inicial = fake.sentence(nb_words=5)
    cuerpo_inicial = fake.paragraph(nb_sentences=2)
    payload_creacion = {
        "title": titulo_inicial,
        "body": cuerpo_inicial,
        "userId": 1,
    }

    # 1. POST /posts — Crear publicación con datos generados por Faker
    post_response = post_request(
        "posts",
        payload=payload_creacion,
        base_url=JSONPLACEHOLDER_BASE_URL,
    )

    assert post_response.status_code == 201, (
        f"POST /posts: esperado 201, recibido {post_response.status_code}"
    )
    assert post_response.elapsed.total_seconds() < MAX_RESPONSE_TIME_SECONDS, (
        f"POST /posts tardó demasiado: {post_response.elapsed.total_seconds():.2f}s"
    )

    post_body = post_response.json()
    assert isinstance(post_body, dict), "La respuesta de POST debe ser un objeto JSON"
    for clave in ("id", "title", "body", "userId"):
        assert clave in post_body, f"Falta la clave '{clave}' en la respuesta de POST"

    assert isinstance(post_body["id"], int) and post_body["id"] > 0
    assert isinstance(post_body["title"], str) and post_body["title"] == titulo_inicial
    assert isinstance(post_body["body"], str) and post_body["body"] == cuerpo_inicial
    assert isinstance(post_body["userId"], int) and post_body["userId"] == 1

    post_id = post_body["id"]

    # 2. PATCH /posts/{id} — Actualizar título
    titulo_actualizado = "Título actualizado por QA"
    patch_response = patch_request(
        f"posts/{post_id}",
        payload={"title": titulo_actualizado},
        base_url=JSONPLACEHOLDER_BASE_URL,
    )

    assert patch_response.status_code == 200, (
        f"PATCH /posts/{post_id}: esperado 200, recibido {patch_response.status_code}"
    )
    assert patch_response.elapsed.total_seconds() < MAX_RESPONSE_TIME_SECONDS, (
        f"PATCH /posts/{post_id} tardó demasiado: {patch_response.elapsed.total_seconds():.2f}s"
    )

    patch_body = patch_response.json()
    assert isinstance(patch_body, dict), "La respuesta de PATCH debe ser un objeto JSON"
    assert "title" in patch_body, "Falta la clave 'title' en la respuesta de PATCH"
    assert isinstance(patch_body["title"], str)
    assert patch_body["title"] == titulo_actualizado

    # 3. DELETE /posts/{id} — Eliminar publicación
    delete_response = delete_request(
        f"posts/{post_id}",
        base_url=JSONPLACEHOLDER_BASE_URL,
    )

    assert delete_response.status_code == 200, (
        f"DELETE /posts/{post_id}: esperado 200, recibido {delete_response.status_code}"
    )
    assert delete_response.elapsed.total_seconds() < MAX_RESPONSE_TIME_SECONDS, (
        f"DELETE /posts/{post_id} tardó demasiado: {delete_response.elapsed.total_seconds():.2f}s"
    )

    delete_body = delete_response.json()
    assert isinstance(delete_body, dict), "La respuesta de DELETE debe ser un objeto JSON"
