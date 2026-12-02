import pytest
import requests

from utils.logger import get_logger

BASE_URL = "https://jsonplaceholder.typicode.com"
REQUEST_TIMEOUT = 15

logger = get_logger("api_tests")

pytestmark = [pytest.mark.api, pytest.mark.regression]


@pytest.mark.smoke
def test_get_posts_list():
    """GET /posts: valida status 200, lista no vacía y estructura de claves esperada."""
    url = f"{BASE_URL}/posts"
    logger.info("REQUEST -> GET %s", url)
    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    logger.info("RESPONSE -> Status: %s | Items: %s", response.status_code, len(response.json()))

    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0

    expected_keys = {"userId", "id", "title", "body"}
    assert expected_keys.issubset(data[0].keys())


@pytest.mark.negative
def test_get_nonexistent_post_negative():
    """GET /posts/999999: escenario negativo, valida status 404 y cuerpo vacío."""
    url = f"{BASE_URL}/posts/999999"
    logger.info("REQUEST -> GET %s", url)
    response = requests.get(url, timeout=REQUEST_TIMEOUT)
    logger.info("RESPONSE -> Status: %s | Body: %s", response.status_code, response.text)

    assert response.status_code == 404
    assert response.json() == {}


@pytest.mark.smoke
def test_create_post():
    """POST /posts: crea recurso, valida status 201, payload devuelto e id generado."""
    url = f"{BASE_URL}/posts"
    payload = {
        "title": "Automatización QA con Pytest",
        "body": "Prueba de creación de recurso vía API REST",
        "userId": 1,
    }
    logger.info("REQUEST -> POST %s | Payload: %s", url, payload)
    response = requests.post(url, json=payload, timeout=REQUEST_TIMEOUT)
    logger.info("RESPONSE -> Status: %s | Body: %s", response.status_code, response.text)

    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data and data["id"] is not None


def test_delete_post():
    """DELETE /posts/1: elimina recurso existente y valida status 200 o 204."""
    url = f"{BASE_URL}/posts/1"
    logger.info("REQUEST -> DELETE %s", url)
    response = requests.delete(url, timeout=REQUEST_TIMEOUT)
    logger.info("RESPONSE -> Status: %s | Body: %s", response.status_code, response.text)

    assert response.status_code in (200, 204)


def test_chained_user_and_posts():
    """Encadenamiento: consulta GET /users/1, extrae id y valida GET /posts?userId={id}."""
    user_url = f"{BASE_URL}/users/1"
    logger.info("REQUEST -> GET %s", user_url)
    user_response = requests.get(user_url, timeout=REQUEST_TIMEOUT)
    logger.info("RESPONSE -> Status: %s | User ID: %s", user_response.status_code, user_response.json().get("id"))

    assert user_response.status_code == 200
    user_id = user_response.json()["id"]
    assert isinstance(user_id, int)

    posts_url = f"{BASE_URL}/posts"
    logger.info("REQUEST -> GET %s?userId=%s", posts_url, user_id)
    posts_response = requests.get(posts_url, params={"userId": user_id}, timeout=REQUEST_TIMEOUT)
    posts = posts_response.json()
    logger.info("RESPONSE -> Status: %s | Filtered posts: %d", posts_response.status_code, len(posts))

    assert posts_response.status_code == 200
    assert isinstance(posts, list)
    assert len(posts) > 0
    assert all(post["userId"] == user_id for post in posts)
