"""Tests for main.py FastAPI endpoints."""

import pytest


class TestRootEndpoint:
    """Tests for the root endpoint."""

    def test_read_root_returns_200(self, client):
        response = client.get("/")
        assert response.status_code == 200

    def test_read_root_returns_hello_world(self, client):
        response = client.get("/")
        assert response.json() == {"message": "Hello World"}


class TestTodoEndpoint:
    """Tests for the /todo endpoint."""

    def test_read_todo_returns_200(self, client):
        response = client.get("/todo")
        assert response.status_code == 200

    def test_read_todo_returns_list(self, client):
        response = client.get("/todo")
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 3

    def test_read_todo_items_have_required_fields(self, client):
        response = client.get("/todo")
        data = response.json()
        for item in data:
            assert "id" in item
            assert "task" in item
            assert "completed" in item

    def test_read_todo_contains_expected_tasks(self, client):
        response = client.get("/todo")
        data = response.json()
        tasks = [item["task"] for item in data]
        assert "Buy groceries" in tasks
        assert "Read a book" in tasks
        assert "Write code" in tasks

    def test_read_todo_completed_status(self, client):
        response = client.get("/todo")
        data = response.json()
        completed_map = {item["task"]: item["completed"] for item in data}
        assert completed_map["Buy groceries"] is False
        assert completed_map["Read a book"] is True
        assert completed_map["Write code"] is False


class TestHealthEndpoint:
    """Tests for the /health endpoint."""

    def test_health_check_returns_200(self, client):
        response = client.get("/health")
        assert response.status_code == 200

    def test_health_check_returns_healthy_status(self, client):
        response = client.get("/health")
        assert response.json() == {"status": "healthy"}


class TestInvalidEndpoints:
    """Tests for invalid endpoints."""

    def test_invalid_endpoint_returns_404(self, client):
        response = client.get("/invalid")
        assert response.status_code == 404
