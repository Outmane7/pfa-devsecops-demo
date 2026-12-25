"""Tests unitaires simples de l'application Flask."""

import os
import sys
import tempfile

# Permet d'importer app/app.py facilement
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))

import app as flask_app  # noqa: E402


def create_test_client():
    """Crée un client Flask avec une base SQLite temporaire."""
    db_fd, db_path = tempfile.mkstemp(suffix=".db")
    os.close(db_fd)
    flask_app.DB_PATH = db_path
    flask_app.init_db()
    flask_app.app.config["TESTING"] = True
    return flask_app.app.test_client(), db_path


def test_health_endpoint():
    client, db_path = create_test_client()
    try:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.get_json() == {"status": "ok"}
    finally:
        os.remove(db_path)


def test_create_and_list_task():
    client, db_path = create_test_client()
    try:
        res_post = client.post("/api/tasks", json={"title": "Tester le pipeline CI"})
        assert res_post.status_code == 201
        assert res_post.get_json()["title"] == "Tester le pipeline CI"

        res_get = client.get("/api/tasks")
        assert res_get.status_code == 200
        tasks = res_get.get_json()
        assert len(tasks) == 1
        assert tasks[0]["title"] == "Tester le pipeline CI"
    finally:
        os.remove(db_path)


def test_create_task_rejects_empty_title():
    client, db_path = create_test_client()
    try:
        response = client.post("/api/tasks", json={"title": "   "})
        assert response.status_code == 400
    finally:
        os.remove(db_path)


def test_security_headers_present():
    client, db_path = create_test_client()
    try:
        response = client.get("/")
        assert response.status_code == 200
        assert response.headers.get("X-Content-Type-Options") == "nosniff"
        assert response.headers.get("X-Frame-Options") == "DENY"
    finally:
        os.remove(db_path)
