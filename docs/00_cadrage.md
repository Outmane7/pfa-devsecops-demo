# Phase 0 – Cadrage et État de l'art (Couverture complète du PDF)

> **Projet PFA – CIR (2026-2027)**  
> **Sujet :** Mise en place d'une chaîne CI/CD sécurisée (DevSecOps)  
> **Approche :** Tous les éléments du PDF sont intégrés, mais avec des configurations **simples, courtes et commentées** (niveau accessible).

---

## 1. Problématique et objectifs

Les équipes livrent du code très fréquemment via des pipelines **CI/CD**. Si la sécurité n'est testée qu'à la fin, les failles sont détectées trop tard, coûtent cher à corriger et risquent d'arriver en production.

**Problématique :** Comment concevoir et mettre en œuvre une chaîne CI/CD qui détecte automatiquement les vulnérabilités, bloque les livraisons non conformes et se protège elle-même, sans ralentir les développeurs ?

---

## 2. Notions clés (État de l'art résumé)

### DevOps vs DevSecOps & *Shift Left*
- **DevOps :** automatise le travail entre développement (Dev) et exploitation (Ops).
- **DevSecOps :** intègre la sécurité (**Sec**) automatiquement à chaque étape du cycle de vie logiciel (**SDLC sécurisé**).
- **Shift Left :** tester la sécurité le plus tôt possible (dès l'écriture du code / commit).

### Types de tests de sécurité

| Type | Rôle simple | Moment dans le pipeline |
| :--- | :--- | :--- |
| **Secrets** | Détecter mots de passe, tokens ou clés privées (patterns / entropie) | Pre-commit + CI |
| **SAST** | Analyser le **code source** sans l'exécuter | CI (après build/lint) |
| **SCA** | Analyser les **dépendances externes** et licences (CVE, CVSS, EPSS, NVD) | CI |
| **IAST** | Analyse interactive pendant l'exécution (combinaison SAST + DAST) | Tests / préprod (concept documenté) |
| **Scan conteneur** | Analyser l'image Docker et les bonnes pratiques du `Dockerfile` | Après build image |
| **Scan IaC** | Vérifier Terraform, Ansible, Helm, Kubernetes (ports, droits, stockage) | Avant déploiement |
| **DAST** | Attaquer l'application **en cours d'exécution** (injections, XSS, headers) | Après déploiement staging |

### Notions de vulnérabilité
- **CVE :** identifiant unique d'une faille publique (ex. `CVE-2021-44228` pour Log4Shell).
- **NVD :** base de données publique américaine qui recense les CVE.
- **CVSS :** note de gravité de `0` à `10` (Low, Medium, High, Critical).
- **EPSS :** probabilité (en %) qu'une faille soit réellement exploitée dans les prochains jours.

### Référentiels et modèles
- **OWASP SAMM :** modèle de maturité sécurité logicielle.
- **OWASP DevSecOps Guideline :** guide pratique pour sécuriser un pipeline DevOps.
- **OWASP Top 10 & Top 10 CI/CD :** failles web courantes et risques propres aux pipelines.
- **NIST SSDF (SP 800-218) :** cadre de développement sécurisé.
- **SLSA :** cadre de sécurisation de la chaîne de build (provenance, intégrité, signature).
- **CIS Docker / Kubernetes Benchmark :** listes de vérifications pour durcir Docker et Kubernetes.

### Menaces *Supply Chain* connues
- **SolarWinds (2020) :** compromission du serveur de build pour diffuser une mise à jour piégée.
- **Codecov (2021) :** script CI modifié qui exfiltrait les secrets d'environnement.
- **event-stream (2018) :** bibliothèque npm reprise pour y injecter du code malveillant.
- **Log4Shell (2021) :** faille critique dans `Log4j`, dépendance Java massive.

---

## 3. Tous les outils du PDF et leur rôle dans notre projet

| Catégorie du PDF | Outils du PDF intégrés | Emplacement / Usage simple |
| :--- | :--- | :--- |
| **Code & CI/CD** | GitHub Actions *(+ `.gitlab-ci.yml` / `Jenkinsfile` en équivalents)* | `.github/workflows/` |
| **Conteneurs & Registre** | Docker, Docker Compose, Harbor *(config guide)*, Kubernetes (k3s / minikube) | `Dockerfile`, `docker-compose.yml`, `k8s/` |
| **Secrets** | pre-commit, Gitleaks, TruffleHog, HashiCorp Vault *(compose/guide)*, SOPS *(exemple)* | `.pre-commit-config.yaml`, CI, `security/` |
| **SAST** | Bandit, Semgrep, SonarQube Community | CI + `sonar-project.properties` |
| **SCA & Licences** | Trivy, Grype, OWASP Dependency-Check, Dependabot | CI + `.github/dependabot.yml` |
| **SBOM & Signature** | Syft, Trivy SBOM (CycloneDX/SPDX), Cosign (Sigstore) | CI (génération & signature) |
| **Lint & Benchmarks** | Hadolint, Docker Bench, kube-bench | CI + docs |
| **IaC** | Terraform, Ansible, Helm, Checkov, tfsec, KICS | `iac/` + CI |
| **GitOps & Politiques** | Argo CD, OPA Gatekeeper, Kyverno | `k8s/argocd-app.yaml`, `policies/` |
| **DAST** | OWASP ZAP, Nuclei | CI (scan sur app lancée) |
| **Durcissement CI** | CODEOWNERS, OIDC (exemple), OpenSSF Scorecard, Legitify | `.github/`, `docs/` |
| **Dashboards & Alertes** | DefectDojo, SonarQube, Prometheus, Grafana, notifications (Slack/Telegram/e-mail) | `monitoring/`, CI, `docs/` |

---

## 4. Architecture cible

```mermaid
flowchart LR
    A["Code / Commit"] --> B["Pre-commit : secrets, lint"]
    B --> C["Build + Tests unitaires"]
    C --> D["SAST + SCA + Secrets"]
    D --> E["Build image + Hadolint + Scan + SBOM + Signature"]
    E --> F["Deploiement staging via IaC (Terraform/Ansible/Helm/ArgoCD)"]
    F --> G["DAST (ZAP + Nuclei) + tests"]
    G --> H{"Quality gate"}
    H -- OK --> I["Production / K8s"]
    H -- KO --> J["Blocage + notification"]
    I --> K["Supervision (Prometheus/Grafana/DefectDojo)"]
```

---

## 5. Livrables du PDF suivis dans ce dépôt

1. Cahier des charges et état de l'art (`docs/00_cadrage.md`).
2. Application de démonstration web + API + base de données (`app/` + `Dockerfile`).
3. Pipeline CI/CD as code (`.github/workflows/`).
4. Infrastructure déployée par code (`iac/terraform/`, `iac/ansible/`, `iac/helm/`, `k8s/`).
5. Politique de sécurité du pipeline (`docs/politique_securite.md`).
6. Rapport de tests avant / après (`docs/rapport_tests_comparatif.md`).
7. Documentation et guide développeur (`README.md`, `docs/`).
8. Scénario de soutenance et démonstration (`docs/demo_scenario.md`).
