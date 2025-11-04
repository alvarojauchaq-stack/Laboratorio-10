# tests/test_integration.py
from fastapi.testclient import TestClient
from main import app, ACCEPTED_API_KEY  # Importa la clave por defecto de main.py

client = TestClient(app)

def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_chat_endpoint():
    response = client.post(
        "/", 
        json={"prompt": "Hola"}, 
        headers={"x-api-key": ACCEPTED_API_KEY}  # asegura coincidencia con main.py
    )
    assert response.status_code == 200
    json_data = response.json()
    # La respuesta devuelve {"response": "..."} según main.py
    assert "response" in json_data
    assert isinstance(json_data["response"], str)
