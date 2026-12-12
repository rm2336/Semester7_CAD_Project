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