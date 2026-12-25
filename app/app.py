"""
Application de démonstration DevSecOps : gestion simple de tâches.
Contient :
- Une page web (/)
- Une API JSON (/api/tasks)
- Une base de données SQLite
- Un endpoint de santé (/health)
- Un endpoint de métriques Prometheus (/metrics)
"""

import os
import sqlite3
from flask import Flask, jsonify, render_template, request
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# Chemin de la base de données (configurable par variable d'environnement)
DB_PATH = os.environ.get("DB_PATH", "tasks.db")

# Compteur simple pour Prometheus (sera utilisé en Phase 6)
TASKS_CREATED = Counter("tasks_created_total", "Nombre total de taches creees")


def get_db_connection():
    """Ouvre une connexion propre à la base SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Crée la table 'tasks' si elle n'existe pas encore."""
    conn = get_db_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


# Initialisation au démarrage
init_db()


@app.after_request
def add_security_headers(response):
    """Ajoute quelques en-têtes HTTP de sécurité de base."""
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    return response


@app.route("/", methods=["GET"])
def index():
    """Affiche la page web avec la liste des tâches."""
    conn = get_db_connection()
    tasks = conn.execute("SELECT id, title FROM tasks ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("index.html", tasks=tasks)


@app.route("/api/tasks", methods=["GET"])
def list_tasks():
    """Retourne toutes les tâches en JSON."""
    conn = get_db_connection()
    rows = conn.execute("SELECT id, title FROM tasks ORDER BY id DESC").fetchall()
    conn.close()
    return jsonify([{"id": row["id"], "title": row["title"]} for row in rows])


@app.route("/api/tasks", methods=["POST"])
def create_task():
    """Ajoute une nouvelle tâche via requête SQL paramétrée (anti-injection)."""
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()

    if not title or len(title) > 120:
        return jsonify({"error": "Le titre doit contenir entre 1 et 120 caracteres."}), 400

    conn = get_db_connection()
    cursor = conn.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()

    TASKS_CREATED.inc()
    return jsonify({"id": task_id, "title": title}), 201


@app.route("/health", methods=["GET"])
def health():
    """Endpoint utilisé par Docker / Kubernetes pour vérifier que l'app tourne."""
    return jsonify({"status": "ok"}), 200


@app.route("/metrics", methods=["GET"])
def metrics():
    """Endpoint lu par Prometheus pour la supervision."""
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    # Lancement local simple (en conteneur, gunicorn est utilisé dans le Dockerfile)
    host = os.environ.get("FLASK_HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    app.run(host=host, port=port, debug=False)
