# Scénario de démonstration en direct pour la soutenance (Livrable 8)

Durée idéale : **5 à 7 minutes**.  
Objectif : prouver que la chaîne fonctionne vraiment selon le cycle :  
**commit vulnérable → pipeline bloqué → correction → déploiement réussi**.

---

## Étape 1 – Montrer l'application et la branche propre (1 min)
- Ouvrir GitHub Actions : montrer les workflows `CI de base`, `Phase 2`, `Phase 3`, `Phase 4` au vert.
- Montrer l'application qui tourne localement (`docker compose up -d` → http://localhost:5000) et `/metrics`.

## Étape 2 – Créer une branche et introduire volontairement une petite erreur sécurité (1 min)
> **Astuce sécurité :** ne jamais utiliser une **vraie** clé API pour la démo ! Préférer une vulnérabilité **Bandit** (plus propre et sans risque de fuite).

Exemple simple dans `app/app.py` (sur une branche `demo/test-sast`) :
```python
# NE PAS FAIRE EN PRODUCTION - uniquement pour démontrer Bandit en soutenance
import subprocess
def demo_insecure(cmd):
    subprocess.call(cmd, shell=True)  # Alerte Bandit B602 (HIGH)
```
Faire un commit et ouvrir une **Pull Request** vers `main`.

## Étape 3 – Montrer le pipeline qui bloque automatiquement (1-2 min)
- Ouvrir la Pull Request sur GitHub.
- Montrer que le job **`sast-scan` (Bandit)** échoue automatiquement et bloque le merge (grâce aux règles de protection de branche).
- Montrer également les *artifacts* générés (rapports Bandit, Trivy, SBOM CycloneDX/SPDX, ZAP).

## Étape 4 – Corriger le code et voir le pipeline repasser au vert (1 min)
- Supprimer la fonction vulnérable (ou passer `shell=False` avec une liste d'arguments).
- Pousser le correctif sur la même Pull Request.
- Le pipeline repasse au **vert** ✅ : le merge devient possible !

## Étape 5 – Montrer la supervision et les livrables (1 min)
- Ouvrir **Prometheus** (`:9090`) / **Grafana** (`:3000`) et créer 2 tâches sur l'app pour montrer le compteur `tasks_created_total` qui augmente.
- Conclure avec le tableau avant/après ([rapport_tests_comparatif.md](rapport_tests_comparatif.md)) et la politique de sécurité ([politique_securite.md](politique_securite.md)).
