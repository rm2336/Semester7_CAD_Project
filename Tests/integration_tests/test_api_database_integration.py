import os, pytest
os.environ.setdefault("DATABASE_URL", "sqlite://")

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from Backend.database import Base
from Backend.main import app, get_db
from Backend.models import Recipe, Ingredient, Recipe_Ingredient

@pytest.fixture()
def db():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    TestingSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)

    def override_get_db():
        session = TestingSession()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_get_db
    yield TestingSession
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture()
def client(db):
    with TestClient(app) as test_client:
        yield test_client

def test_create_ingredient(client):
    response = client.post("/ingredients/", json={"name": "Flour", "price": 2})
    assert response.status_code == 200
    body = response.json()
    assert body["name"] == "Flour"
    assert body["price"] == 2
    assert isinstance(body["id"], int)

def test_read_ingredient(client):
    response = client.post("/ingredients/", json={"name": "Flour", "price": 2})
    assert response.status_code == 200
    response2 = client.get("/ingredients/")
    body = response2.json()
    assert response2.status_code == 200
    for item in body:
        assert item["name"] == "Flour"
        assert item["price"] == 2
        assert item["id"] == 1

def test_delete_ingredient(client):
    response = client.post("/ingredients/", json={"name": "Flour", "price": 2})
    assert response.status_code == 200
    response2 = client.delete("/ingredients/1")
    body = response2.json()
    assert response2.status_code == 200
    assert body == {'message': 'Ingredient successfully deleted.'}

def test_update_ingredient(client):
    response = client.post("/ingredients/", json={"name": "Flour", "price": 2})
    assert response.status_code == 200
    response2 = client.put("/ingredients/1", json={"name": "Maple Syrup", "price": 10})
    body = response2.json()
    assert response2.status_code == 200
    assert body["price"] == 10.0
    assert body["id"] == 1
    assert body["name"] == "Maple Syrup"