# Phase 6 – Centralisation, métriques DevSecOps et notifications

Cette dernière étape regroupe **les résultats de sécurité** et permet de **mesurer l'efficacité** du pipeline.

---

## 1. Métriques DevSecOps à suivre

| Métrique | Signification simple | Exemple d'objectif |
| :--- | :--- | :--- |
| **Nombre de vulnérabilités par sévérité** | Combien de failles `Critical / High / Medium / Low` sont ouvertes | `0` Critical, `0` High |
| **MTTR** (*Mean Time To Remediate*) | Temps moyen pour corriger une vulnérabilité détectée | `< 48h` pour Critical |
| **Durée du pipeline** | Temps total entre le `push` et le verdict CI/CD | `< 5–10 min` |
| **Taux de faux positifs** | % d'alertes qui ne sont pas de vraies failles | `< 15 %` |
| **Couverture des tests** | % du code couvert par les tests unitaires `pytest` | `> 70 %` |

---

## 2. Supervision avec Prometheus & Grafana

1. Démarrer l'application (Phase 1) :
   ```powershell
   docker compose up -d --build
   ```
2. Démarrer Prometheus et Grafana :
   ```powershell
   docker compose -f monitoring/docker-compose.monitoring.yml up -d
   ```
3. Ouvrir :
   - **Métriques brutes de l'app :** http://localhost:5000/metrics (`tasks_created_total`, requêtes, mémoire Python).
   - **Prometheus :** http://localhost:9090 (vérifier que la cible `devsecops-demo-app` est `UP`).
   - **Grafana :** http://localhost:3000 (`admin` / `admin`) → ajouter la source de données Prometheus (`http://prometheus:9090`) et créer un graphique simple avec `tasks_created_total`.

---

## 3. Centralisation des vulnérabilités avec DefectDojo

**DefectDojo** rassemble tous nos rapports en un seul tableau de bord pour faciliter le **triage** (classer : vraie faille, faux positif, risque accepté, corrigé).

Procédure simple :
1. Lancer DefectDojo en local via le `docker-compose.yml` officiel (`https://github.com/DefectDojo/django-DefectDojo`).
2. Créer un produit **`PFA DevSecOps Demo`**.
3. Importer les rapports archivés par GitHub Actions :
   - `reports/bandit-report.json` → type *Bandit Scan*
   - `reports/trivy-fs-report.json` → type *Trivy Scan*
   - `reports/zap-report.json` → type *ZAP Scan*
   - `reports/sbom-cyclonedx.json` → type *CycloneDX*
4. Suivre les vulnérabilités par sévérité et vérifier la diminution après correction.

*(Pour SonarQube, voir la commande de lancement simple dans [02_securite_code_source.md](02_securite_code_source.md).)*

---

## 4. Notifications automatiques (Slack, Telegram, e-mail)

Le workflow [phase6-notifications.yml](../.github/workflows/phase6-notifications.yml) :
- génère toujours un **résumé lisible** dans l'onglet GitHub Actions,
- envoie un message **Slack** si `SLACK_WEBHOOK_URL` est défini dans les secrets GitHub,
- envoie un message **Telegram** si `TELEGRAM_BOT_TOKEN` et `TELEGRAM_CHAT_ID` sont définis.
- *(Pour les e-mails, GitHub envoie déjà automatiquement une notification en cas d'échec du workflow.)*
