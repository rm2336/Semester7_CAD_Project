from fastapi.testclient import TestClient
from Backend.main import app

# Test comment, 1, 2, 3

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200

def test_read_recipes():
    response = client.get("/recipes/")
    assert response.status_code == 200

def test_read_ingredients():
    response = client.get("/ingredients/")
    assert response.status_code == 200

def test_read_prices():
    response = client.get("/prices/")
    assert response.status_code == 200