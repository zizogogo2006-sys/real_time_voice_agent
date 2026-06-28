from fastapi.testclient import TestClient
from src.main import app
from src.database import init_db, check_inventory
import os

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_inventory():
    init_db()
    assert check_inventory("widgets") >= 0
