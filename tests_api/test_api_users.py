import requests

BASE_URL = "https://jsonplaceholder.typicode.com/users"


def test_api_obtener_usuario_exitoso():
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
