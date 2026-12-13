import os
import httpx

def test_live_server_read_recipes():
    base = os.environ["BASE_URL"].rstrip("/")
    response = httpx.get(f"{base}/recipes/", timeout=10)
    assert response.status_code == 200
    assert isinstance(response.json(), list)