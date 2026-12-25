# Rapport de tests – Comparaison Avant / Après DevSecOps (Livrable 6)

Ce tableau permet de présenter **concrètement** l'apport de notre chaîne CI/CD sécurisée dans le rapport final et la soutenance.

> **Note :** remplace les valeurs marquées *(à mesurer)* par tes vrais résultats et captures d'écran après avoir lancé les workflows sur GitHub.

---

## 1. Tableau comparatif global

| Critère | Avant DevSecOps (Phase 1 seule) | Après DevSecOps (Phases 1 à 6) | Amélioration |
| :--- | :--- | :--- | :--- |
| **Secrets détectés avant push** | Aucun contrôle | `pre-commit` + Gitleaks + TruffleHog | Blocage immédiat |
| **Failles dans le code (SAST)** | Non analysées | Bandit + Semgrep + SonarQube | Détection automatique |
| **Failles dépendances / licences (SCA)** | Non analysées | Trivy + Grype + Dependency-Check + Dependabot | Mises à jour & blocage |
| **Qualité du Dockerfile** | Non vérifiée | Hadolint + multi-stage + non-root | Image durcie |
| **Vulnérabilités de l'image Docker** | Non scannées | Trivy + Grype | Blocage `CRITICAL/HIGH` |
| **Inventaire des composants (SBOM)** | Absent | Syft (CycloneDX & SPDX) | Traçabilité complète |
| **Signature d'artefact** | Aucune | Cosign (Sigstore OIDC) | Intégrité vérifiable |
| **Contrôle IaC & Kubernetes** | Absent | Checkov + tfsec + KICS + Kyverno + OPA | Erreurs bloquées tôt |
| **Tests à l'exécution (DAST)** | Absents | OWASP ZAP + Nuclei | Failles web détectées |
| **Temps moyen de correction (MTTR)** | *(plusieurs jours / prod)* | *(à mesurer en heures après push)* | Beaucoup plus rapide |
| **Durée totale du pipeline** | *(à mesurer : ~1 min)* | *(à mesurer : ~5–8 min)* | Compromis acceptable |
| **Taux de faux positifs** | N/A | *(à mesurer après triage)* | Réduit via exceptions |
| **Couverture des tests unitaires** | *(à mesurer : `pytest --cov`)* | *(à mesurer)* | Visibilité suivie |

---

## 2. Preuves à joindre au rapport final

- [ ] Capture du pipeline Phase 1 vert (`flake8`, `pytest`, `docker build`).
- [ ] Capture d'un pipeline **bloqué** par Gitleaks / Bandit / Trivy.
- [ ] Capture des rapports téléchargeables (*artifacts* : Bandit, Trivy, SBOM, ZAP, Nuclei).
- [ ] Capture d'un pipeline **vert** après correction.
- [ ] Capture de Prometheus (`UP`) / Grafana (`tasks_created_total`).
- [ ] Capture d'import dans DefectDojo (et SonarQube si lancé).
