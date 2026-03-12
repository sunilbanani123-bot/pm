import pytest
from fastapi.testclient import TestClient
import sqlite3
import os
import tempfile
from main import app, init_db, sessions


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def temp_db():
    """Create a temporary database for testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        db_path = os.path.join(tmpdir, "test.db")
        conn = sqlite3.connect(db_path)
        conn.close()
        yield db_path
        if os.path.exists(db_path):
            os.remove(db_path)


def test_api_hello(client):
    """Test that /api/hello returns correct JSON."""
    response = client.get("/api/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "hello"}


def test_logout_endpoint(client):
    """Logging out discards server session."""
    # manually insert a session
    sessions.add("testsess")
    client.cookies.set("session_id", "testsess")
    resp = client.post("/api/logout")
    assert resp.status_code == 200
    assert "testsess" not in sessions


def test_kanban_requires_auth(client):
    """GET /api/kanban returns 401 when not logged in."""
    response = client.get("/api/kanban")
    assert response.status_code == 401


def test_db_initialization():
    """Test that database is created on init."""
    with tempfile.TemporaryDirectory() as tmpdir:
        original_cwd = os.getcwd()
        try:
            os.chdir(tmpdir)
            db_path = init_db()
            assert os.path.exists(db_path)
        finally:
            os.chdir(original_cwd)
