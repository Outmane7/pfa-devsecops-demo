# Guide simple pour les développeurs (Livrable 7)

## 1. Démarrer le projet sur sa machine

```powershell
# 1. Créer et activer un environnement virtuel Python
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Installer les dépendances
pip install -r app/requirements.txt -r app/requirements-dev.txt

# 3. Activer les hooks de sécurité avant chaque commit
pip install pre-commit
pre-commit install

# 4. Vérifier le code avant de pousser
flake8 --max-line-length=100 app tests
pytest -v
```

## 2. Que faire si le pipeline CI/CD bloque mon commit ?

| Outil qui bloque | Raison probable | Comment corriger simplement |
| :--- | :--- | :--- |
| **flake8** | Erreur de style Python | Aligner l'indentation / réduire la ligne (< 100 car.) |
| **pytest** | Un test unitaire échoue | Lire le message d'erreur et corriger le code ou le test |
| **Gitleaks** | Un mot de passe / clé est dans le code | Supprimer le secret, **le changer immédiatement**, utiliser une variable d'environnement |
| **Bandit** | Code Python risqué (ex. `eval`, SQL concaténé) | Remplacer par une alternative sûre (requête SQL paramétrée) |
| **Trivy** | Bibliothèque ou image avec faille `HIGH/CRITICAL` | Mettre à jour la version dans `app/requirements.txt` ou le `Dockerfile` |
| **Hadolint** | Mauvaise pratique dans le `Dockerfile` | Suivre la règle indiquée (ex. version figée, pas de `root`) |

## 3. Règle d'or

> **Ne jamais commiter de vrai secret dans Git, même pour un simple test**, car il reste dans l'historique Git !
