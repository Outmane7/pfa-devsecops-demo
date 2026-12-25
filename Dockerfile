# ============================================================
# Étape 1 : Builder (installe les dépendances dans /install)
# ============================================================
FROM python:3.12-slim AS builder

WORKDIR /build
COPY app/requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ============================================================
# Étape 2 : Image finale légère et non-root
# ============================================================
FROM python:3.12-slim

# Variables Python recommandées en conteneur
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    DB_PATH=/data/tasks.db

# Création d'un utilisateur non-root (bonne pratique sécurité)
RUN addgroup --system appgroup && adduser --system --ingroup appgroup appuser

WORKDIR /app

# Copie uniquement des dépendances installées + du code applicatif
COPY --from=builder /install /usr/local
COPY app/app.py .
COPY app/templates ./templates

# Dossier pour la base SQLite avec droits adaptés
RUN mkdir -p /data && chown -R appuser:appgroup /app /data

USER appuser

EXPOSE 5000

# Vérification de santé intégrée
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health')" || exit 1

# Serveur WSGI adapté à la production
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]
