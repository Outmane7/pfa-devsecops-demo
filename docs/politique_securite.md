# Politique de sécurité du pipeline (Livrable 5 du PDF)

Cette politique définit **quand le pipeline bloque**, **quand il alerte**, et **comment on gère les exceptions**.

---

## 1. Seuils (Quality Gates)

| Contrôle | Outil | Sévérité / Condition | Mode | Action |
| :--- | :--- | :--- | :--- | :--- |
| Secrets | Gitleaks | Tout secret détecté | **Bloquant** | Arrêt immédiat + rotation du secret |
| Secrets (complément) | TruffleHog | Secret vérifié | Audit → Bloquant | Alerte puis blocage après validation |
| SAST | Bandit | `MEDIUM` / `HIGH` | **Bloquant** | Arrêt du pipeline |
| SAST (complément) | Semgrep / SonarQube | OWASP Top 10 | Audit → Bloquant | Alerte puis revue |
| SCA / Licences | Trivy | `CRITICAL` / `HIGH` (avec correctif) | **Bloquant** | Arrêt du pipeline |
| SCA (complément) | Grype / Dependency-Check | `HIGH` / CVSS >= 7 | Audit | Rapport archivé |
| Dockerfile | Hadolint | Erreur (`error`) | **Bloquant** | Arrêt avant build |
| Image Docker | Trivy | `CRITICAL` / `HIGH` (avec correctif) | **Bloquant** | Image refusée |
| IaC | Checkov / tfsec / KICS | Misconfiguration `HIGH` | Audit → Bloquant | Correction avant prod |
| DAST | OWASP ZAP / Nuclei | `HIGH` / `CRITICAL` | Audit → Bloquant | Correction avant prod |

---

## 2. Délais de correction cibles (SLA)

- **Secret exposé :** immédiat (< 2 heures) — révoquer et régénérer la clé, puis nettoyer l'historique Git si nécessaire.
- **Vulnérabilité `CRITICAL` :** 48 heures.
- **Vulnérabilité `HIGH` :** 7 jours.
- **Vulnérabilité `MEDIUM` :** 30 jours.
- **Vulnérabilité `LOW` :** lors de la prochaine maintenance.

---

## 3. Gestion des faux positifs et exceptions

1. **Ne jamais désactiver un scanner entier** pour passer un build.
2. Documenter chaque exception dans le fichier prévu :
   - `.trivyignore` (pour Trivy : CVE + justification + date d'expiration),
   - `.gitleaks.toml` (section `[allowlist]`),
   - `# nosec` commenté sur la ligne précise (pour Bandit).
3. Toute exception doit être **validée par un relecteur** (`CODEOWNERS`) et **réexaminée sous 30 à 90 jours**.
