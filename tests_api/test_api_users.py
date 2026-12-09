import requests

from utils.logger import logger

BASE_URL = "https://jsonplaceholder.typicode.com/users"


def test_api_obtener_usuario():
    try:
        logger.info("Iniciando GET %s/1", BASE_URL)
        response = requests.get(f"{BASE_URL}/1")

        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-type", "")
        assert response.elapsed.total_seconds() < 3

        data = response.json()
        assert isinstance(data, dict)
        assert "id" in data
        assert "name" in data
        assert "email" in data
        assert data["id"] == 1
        assert "@" in data["email"]
        logger.info(
            "GET usuario validado correctamente (status=%s)", response.status_code
        )
    except Exception:
        logger.exception("Error en test_api_obtener_usuario")
        raise


def test_api_crear_usuario():
    payload = {
        "name": "Juan Pérez",
        "username": "juanperez123",
        "email": "juan.perez@example.com",
    }

    try:
        logger.info("Iniciando POST %s", BASE_URL)
        response = requests.post(BASE_URL, json=payload)

        assert response.status_code == 201
        assert "application/json" in response.headers.get("Content-Type", "")
        assert response.elapsed.total_seconds() < 3

        data = response.json()
        assert isinstance(data, dict)
        assert "id" in data
        assert data["name"] == payload["name"]
        assert data["username"] == payload["username"]
        assert data["email"] == payload["email"]
        logger.info("POST usuario validado correctamente (id=%s)", data.get("id"))
    except Exception:
        logger.exception("Error en test_api_crear_usuario")
        raise


def test_api_eliminar_usuario():
    try:
        logger.info("Iniciando DELETE %s/1", BASE_URL)
        response = requests.delete(f"{BASE_URL}/1")

        assert response.status_code == 200
        assert "application/json" in response.headers.get("Content-Type", "")
        assert response.elapsed.total_seconds() < 3
        assert response.json() == {}
        logger.info(
            "DELETE usuario validado correctamente (status=%s)", response.status_code
        )
    except Exception:
        logger.exception("Error en test_api_eliminar_usuario")
        raise
