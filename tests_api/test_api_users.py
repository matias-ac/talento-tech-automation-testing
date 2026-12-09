import requests

BASE_URL = "https://jsonplaceholder.typicode.com/users"


def test_api_obtener_usuario():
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


def test_api_crear_usuario():
    payload = {
        "name": "Juan Pérez",
        "username": "juanperez123",
        "email": "juan.perez@example.com",
    }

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


def test_api_eliminar_usuario():
    response = requests.delete(f"{BASE_URL}/1")

    assert response.status_code == 200
    assert "application/json" in response.headers.get("Content-Type", "")
    assert response.elapsed.total_seconds() < 3
    assert response.json() == {}
