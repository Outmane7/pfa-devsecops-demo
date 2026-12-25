# Plan du Rapport Final & de la Présentation (Soutenance PFA)

> **Sujet :** Mise en place d'une chaîne CI/CD sécurisée (DevSecOps)  
> **Filière :** PFA – CIR (2026-2027)

---

## Partie 1 – Plan du rapport final (15 à 25 pages)

1. **Introduction générale**
   - Contexte du CI/CD moderne et risques d'une sécurité tardive.
   - Problématique et objectifs du projet.
   - Annonce du plan.

2. **Chapitre 1 : État de l'art et cadre théorique** *(s'appuyer sur [00_cadrage.md](00_cadrage.md))*
   - DevOps vs DevSecOps et principe du *Shift Left*.
   - Cycle de vie SDLC sécurisé.
   - Les types de tests : Secrets, SAST, SCA, IAST, conteneurs, IaC, DAST.
   - Notions clés : CVE, NVD, CVSS, EPSS, SBOM, signature d'artefacts.
   - Référentiels : OWASP Top 10, OWASP Top 10 CI/CD, OWASP SAMM, NIST SSDF, SLSA.
   - Exemples d'attaques *Supply Chain* : SolarWinds, Codecov, event-stream, Log4Shell.

3. **Chapitre 2 : Conception et architecture de la solution**
   - Schéma global de la chaîne cible (diagramme Mermaid de `00_cadrage.md`).
   - Justification du choix de la pile technique (application Python/Flask, Docker, GitHub Actions, outils gratuits et modulaires).
   - Politique de sécurité et *Quality Gates* ([politique_securite.md](politique_securite.md)).

4. **Chapitre 3 : Réalisation étape par étape**
   - **Phase 1 :** Application de démonstration (Flask + SQLite + `/health` + `/metrics`), `pytest`, `flake8`, `Dockerfile` multi-stage non-root et CI de base.
   - **Phase 2 :** Sécurité du code source (`pre-commit`, Gitleaks, TruffleHog, Bandit, Semgrep, SonarQube, Trivy, Grype, Dependency-Check, Dependabot).
   - **Phase 3 :** Sécurité des conteneurs, SBOM et IaC (Hadolint, Trivy, Syft, Cosign, Terraform, Ansible, Helm, Checkov, tfsec, KICS, CIS Benchmarks, Harbor).
   - **Phase 4 :** Déploiement staging, Kubernetes (`k3s`/`minikube`), GitOps (Argo CD), politiques d'admission (Kyverno / OPA Gatekeeper) et DAST (OWASP ZAP, Nuclei).
   - **Phase 5 :** Durcissement de la chaîne CI/CD (Vault, SOPS, OIDC, CODEOWNERS, OpenSSF Scorecard, Legitify, *pinning*).
   - **Phase 6 :** Supervision, centralisation et alertes (Prometheus, Grafana, DefectDojo, notifications Slack/Telegram).
   - *(Bonus : portabilité multi-orchestrateurs avec `.gitlab-ci.yml` et `Jenkinsfile`.)*

5. **Chapitre 4 : Tests, résultats et évaluation** *(s'appuyer sur [rapport_tests_comparatif.md](rapport_tests_comparatif.md))*
   - Résultats avant / après DevSecOps (vulnérabilités, temps de détection/correction, durée du pipeline).
   - Captures d'écran commentées (pipeline bloqué, rapports JSON/HTML, SBOM, Grafana).
   - Difficultés rencontrées (faux positifs, mode audit → bloquant, temps d'exécution) et solutions apportées.

6. **Conclusion et perspectives**
   - Bilan par rapport aux objectifs initiaux.
   - Limites actuelles (ex. SQLite, mode *dev* de Vault, tags à épingler par digest).
   - Perspectives (déploiement sur cluster k3s complet, Harbor en production, Vault HA, IAST).

---

## Partie 2 – Plan des slides de soutenance (12 à 14 diapositives, ~15 min)

| Slide | Titre | Contenu essentiel (court et visuel) |
| :---: | :--- | :--- |
| **1** | Page de garde | Titre, nom, encadrant, filière PFA-CIR 2026-2027 |
| **2** | Contexte & problématique | Pourquoi intégrer la sécurité dès le début (*Shift Left*) |
| **3** | Attaques *Supply Chain* | 3 exemples rapides (SolarWinds, Codecov, Log4Shell) |
| **4** | Objectifs du projet | 5 puces claires issues du cahier des charges |
| **5** | Architecture globale | Schéma du pipeline de bout en bout |
| **6** | Pile technologique | Tableau synthétique par étape (Code, Conteneur, IaC, DAST, Monitoring) |
| **7** | Phase 1 : App & Dockerfile | Flask + SQLite + multi-stage + non-root + CI simple |
| **8** | Phase 2 : Code source | Secrets, SAST vs SCA, mode *audit* → *bloquant* |
| **9** | Phase 3 : Conteneur, SBOM & IaC | Hadolint, Trivy, Syft (CycloneDX/SPDX), Cosign, Terraform/Ansible/Helm |
| **10** | Phase 4 : K8s, GitOps & DAST | Argo CD, Kyverno/OPA, OWASP ZAP & Nuclei |
| **11** | Phase 5 : Sécuriser la CI/CD | Vault, SOPS, OIDC, CODEOWNERS, Scorecard, Legitify |
| **12** | **Démonstration en direct** | Commit vulnérable → bloqué par Bandit → corrigé → vert ([demo_scenario.md](demo_scenario.md)) |
| **13** | Résultats & métriques | Tableau avant / après + capture Prometheus / Grafana |
| **14** | Conclusion & perspectives | Bilan, ce qui fonctionne, évolutions futures + Questions |

---

## Conseils rapides pour le jour J
- Rester concret : montrer **un pipeline qui bloque vraiment** vaut mieux que 10 minutes de théorie.
- Toujours avoir des **captures d'écran de secours** au cas où le Wi-Fi de la salle coupe pendant la démo.
- Savoir expliquer en 1 phrase la différence entre **SAST**, **SCA**, **DAST**, **SBOM** et **IaC**.
