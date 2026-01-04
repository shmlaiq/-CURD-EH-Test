import pytest

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_read_todo():
    response = client.get("/todo")
    assert response.status_code == 200
    expected_todo_list = [
        {"id": 1, "task": "Buy groceries", "completed": False},
        {"id": 2, "task": "Read a book", "completed": True},
        {"id": 3, "task": "Write code", "completed": False},
    ]
    assert response.json() == expected_todo_list

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"} 