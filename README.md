# Projet PFA – Chaîne CI/CD Sécurisée (DevSecOps)

Mise en place **étape par étape** et **accessible** d'une chaîne DevSecOps couvrant l'ensemble des catégories, outils et livrables du cahier des charges PFA (CIR 2026-2027).

## Avancement des étapes

- [x] **Phase 0** – Cadrage et état de l'art complet ([docs/00_cadrage.md](docs/00_cadrage.md))
- [x] **Phase 1** – Application Flask (web + API + SQLite), tests, Dockerfile sécurisé et pipeline CI de base
- [x] **Phase 2** – Sécurité du code source (pre-commit, Gitleaks, TruffleHog, Bandit, Semgrep, SonarQube, Trivy, Grype, Dependency-Check, Dependabot) – [guide](docs/02_securite_code_source.md)
- [x] **Phase 3** – Sécurité des conteneurs, SBOM, signature et IaC (Hadolint, Trivy, Syft, Cosign, Terraform, Ansible, Helm, Checkov, tfsec, KICS, Docker Bench / kube-bench, Harbor) – [guide](docs/03_conteneurs_et_iac.md)
- [x] **Phase 4** – Déploiement staging, Kubernetes, GitOps (Argo CD), politiques (OPA / Kyverno) et DAST (OWASP ZAP, Nuclei) – [guide](docs/04_deploiement_gitops_dast.md)
- [x] **Phase 5** – Sécurisation de la chaîne elle-même (Vault, SOPS, OIDC, CODEOWNERS, OpenSSF Scorecard, Legitify, pinning) – [guide](docs/05_securisation_pipeline.md) | [politique](docs/politique_securite.md)
- [x] **Phase 6** – Centralisation, métriques, dashboards (Prometheus, Grafana, DefectDojo, notifications) et démonstration finale – [guide](docs/06_centralisation_et_metriques.md) | [comparatif](docs/rapport_tests_comparatif.md) | [guide dev](docs/guide_developpeur.md) | [démo](docs/demo_scenario.md) | [rapport & slides](docs/plan_rapport_et_soutenance.md)

## Structure complète du projet

```text
cloud/
├── .github/
│   ├── CODEOWNERS
│   ├── dependabot.yml
│   └── workflows/
│       ├── ci-base.yml                  # Phase 1 : lint, tests, build Docker
│       ├── phase2-code-security.yml     # Phase 2 : Gitleaks, TruffleHog, Bandit, Semgrep, SonarQube, Trivy, Grype, Dependency-Check
│       ├── phase3-container-iac.yml     # Phase 3 : Hadolint, Trivy, Grype, Syft (SBOM), Cosign, Checkov, tfsec, KICS
│       ├── phase4-deploy-dast.yml       # Phase 4 : staging Docker Compose, OWASP ZAP, Nuclei
│       ├── phase5-cicd-hardening.yml    # Phase 5 : OpenSSF Scorecard, Legitify
│       └── phase6-notifications.yml     # Phase 6 : résumé + notifications Slack / Telegram
├── .gitlab-ci.yml                       # Équivalent simple GitLab CI (alternative PDF)
├── Jenkinsfile                          # Équivalent simple Jenkins (alternative PDF)
├── .pre-commit-config.yaml              # Hooks locaux avant commit
├── .gitleaks.toml                       # Config & exceptions Gitleaks
├── .trivyignore                         # Exceptions Trivy (faux positifs)
├── .sops.yaml                           # Exemple chiffrement SOPS
├── sonar-project.properties             # Config SonarQube Community
├── Dockerfile                           # Multi-stage, python:3.12-slim, non-root, HEALTHCHECK
├── docker-compose.yml                   # Lancement local durci
├── app/                                 # Application Flask + API + SQLite + /health + /metrics
├── tests/                               # Tests unitaires pytest
├── iac/
│   ├── terraform/main.tf                # Exemple Terraform durci
│   ├── ansible/                         # Playbook Ansible simple
│   └── helm/devsecops-app/              # Chart Helm sécurisé
├── k8s/                                 # Manifestes Kubernetes + Application Argo CD
├── policies/                            # Kyverno + OPA Gatekeeper
├── security/vault/                      # HashiCorp Vault (mode dev démo)
├── monitoring/                          # Prometheus + Grafana
└── docs/                                # Tous les guides et livrables écrits
```

## Démarrage rapide en local

### 1. Application web (Docker Compose)
```powershell
docker compose up --build
```
- App : http://localhost:5000
- API : http://localhost:5000/api/tasks
- Santé : http://localhost:5000/health
- Métriques : http://localhost:5000/metrics

### 2. Supervision (Prometheus + Grafana)
```powershell
docker compose -f monitoring/docker-compose.monitoring.yml up -d
```
- Prometheus : http://localhost:9090
- Grafana : http://localhost:3000 (`admin` / `admin`)
