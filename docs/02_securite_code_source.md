# Phase 2 – Sécurité du code source (Guide simple)

Cette phase ajoute des contrôles automatiques **avant** même de construire l'image Docker.

---

## 1. Différences essentielles (à savoir expliquer en soutenance)

- **SAST** (*Static Application Security Testing*) : lit **notre code source** sans le lancer pour trouver des erreurs de programmation dangereuses (ex. injection SQL, mot de passe en dur, fonction risquée).  
  → Outils : **Bandit**, **Semgrep**, **SonarQube Community**.
- **SCA** (*Software Composition Analysis*) : vérifie **les bibliothèques externes** qu'on installe (`Flask`, `gunicorn`, etc.) pour voir si elles ont des failles connues ou des licences incompatibles.  
  → Outils : **Trivy**, **Grype**, **OWASP Dependency-Check**, **Dependabot**, **ScanCode**.
- **Scan de secrets** : repère les clés API, tokens et mots de passe via :
  - des **patterns** (ex. une clé AWS commence souvent par `AKIA...`),
  - l'**entropie** (une chaîne très aléatoire ressemble à un secret).  
  → Outils : **pre-commit**, **Gitleaks**, **TruffleHog**.

---

## 2. Comprendre CVE, NVD, CVSS et EPSS

- **CVE** : nom officiel d'une faille (ex. `CVE-2024-12345`).
- **NVD** : base publique mondiale qui documente les CVE.
- **CVSS** : note de gravité entre `0` et `10` (`>= 7` = High, `>= 9` = Critical).
- **EPSS** : probabilité (0% à 100%) que la faille soit réellement exploitée par des attaquants.

---

## 3. Mode *audit* vs mode *bloquant*

Comme conseillé dans le sujet :
- On commence en **mode audit** (`continue-on-error: true` ou `fail-build: false`) pour voir les alertes sans casser tout le travail.
- On passe en **mode bloquant** sur les failles **CRITICAL / HIGH** une fois les faux positifs triés :
  - **Gitleaks** : bloquant immédiatement (un secret ne doit jamais entrer dans Git).
  - **Bandit** : bloquant sur `MEDIUM` et `HIGH` (`-ll`).
  - **Trivy** : bloquant sur `CRITICAL` et `HIGH` avec `exit-code: "1"`.

---

## 4. Gérer les faux positifs et exceptions

- **Gitleaks** : utiliser [.gitleaks.toml](../.gitleaks.toml) (section `[allowlist]`).
- **Trivy** : lister la CVE dans [.trivyignore](../.trivyignore) **avec une justification et une date de révision**.
- **Bandit** : ajouter `# nosec` sur une ligne précise uniquement si c'est justifié et relu.

---

## 5. Outils locaux / optionnels de la Phase 2

### Activer `pre-commit` sur ton PC
```powershell
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

### Lancer SonarQube Community en local (optionnel)
```powershell
docker run -d --name sonarqube -p 9000:9000 sonarqube:community
```
Puis ouvrir `http://localhost:9000`, créer un token et l'ajouter dans les secrets GitHub (`SONAR_TOKEN`, `SONAR_HOST_URL`). Le fichier [sonar-project.properties](../sonar-project.properties) est déjà prêt.

### Scan de licences avec ScanCode (optionnel en local)
```powershell
pip install scancode-toolkit
scancode --license --json-pp reports/scancode.json app/
```
*(En CI, Trivy vérifie déjà les licences via `--scanners vuln,license`.)*
