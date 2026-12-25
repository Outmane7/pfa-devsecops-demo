# Phase 5 – Sécurisation de la chaîne CI/CD elle-même

La chaîne CI/CD est une cible privilégiée : si un attaquant la contrôle, il peut voler tous les secrets ou publier du code piégé.

---

## 1. Gestion moderne des secrets

- **HashiCorp Vault** : [docker-compose.vault.yml](../security/vault/docker-compose.vault.yml) fournit un serveur Vault local (mode *dev*, uniquement pour la démo) permettant de comprendre le stockage centralisé, la **rotation** et les **secrets dynamiques**.
- **SOPS** : [.sops.yaml](../.sops.yaml) montre comment chiffrer un fichier YAML de secrets avant de le commiter dans Git (ex. avec `age`).
- **OIDC (sans clés statiques)** : au lieu de stocker un mot de passe cloud dans GitHub Secrets, la CI demande un **jeton temporaire OIDC** valide quelques minutes :
  ```yaml
  permissions:
    id-token: write
  # Exemple : cosign sign (Phase 3) ou connexion Cloud AWS/Azure/GCP sans clé fixe
  ```

---

## 2. Durcissement du dépôt Git et des runners

**Checklist à activer dans GitHub (Settings → Branches → Branch protection rules sur `main`) :**
- [ ] Interdire le `push` direct sur `main` (passer par Pull Request).
- [ ] Exiger au moins **1 revue de code** (avec [.github/CODEOWNERS](../.github/CODEOWNERS)).
- [ ] Exiger que les **checks CI** passent avant le merge.
- [ ] Exiger des **commits signés** (GPG ou SSH).
- [ ] Bloquer le `force push` et la suppression de la branche.

**Runners CI sécurisés :**
- Utiliser des runners **éphémères** (détruits après chaque job, comme `ubuntu-latest`).
- Appliquer le **moindre privilège** (`permissions: contents: read` en haut des workflows).
- Ajouter `persist-credentials: false` dans `actions/checkout` quand le job n'a pas besoin de pousser vers Git.

**Verrouillage des versions (*Pinning*) :**
- Dans nos workflows, les tags comme `@v4` sont lisibles pour apprendre.
- En production (niveau avancé), on **épingle par digest/SHA complet** pour empêcher qu'un tag compromis change le code exécuté :
  ```yaml
  uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2
  ```
  Même principe pour les images Docker : `python:3.12-slim@sha256:...`.

---

## 3. OWASP Top 10 CI/CD Security (résumé simple)

1. **CICD-SEC-1** : Contrôle de flux insuffisant → *protégé par branch protection + CODEOWNERS*.
2. **CICD-SEC-2** : Gestion d'identité inadéquate → *moindre privilège + OIDC*.
3. **CICD-SEC-3** : Dépendance compromise → *Trivy, Grype, Dependabot, SBOM*.
4. **CICD-SEC-4** : Exécution de code empoisonné (PPE) → *revue obligatoire avant exécution sur secrets*.
5. **CICD-SEC-5** : Contrôle d'accès PBAC insuffisant → *permissions minimales*.
6. **CICD-SEC-6** : Hygiène des secrets insuffisante → *Gitleaks, TruffleHog, Vault, SOPS*.
7. **CICD-SEC-7** : Configuration système non sécurisée → *Docker Bench, kube-bench, Legitify*.
8. **CICD-SEC-8** : Utilisation non contrôlée de services tiers → *OpenSSF Scorecard, pinning SHA*.
9. **CICD-SEC-9** : Intégrité des artefacts non vérifiée → *Cosign / Sigstore + SBOM*.
10. **CICD-SEC-10** : Journalisation et visibilité insuffisantes → *artifacts, Prometheus, Grafana, DefectDojo*.

---

## 4. Audits automatisés de la chaîne

Le workflow [phase5-cicd-hardening.yml](../.github/workflows/phase5-cicd-hardening.yml) exécute chaque semaine et à chaque push :
- **OpenSSF Scorecard** : note de sécurité globale du dépôt.
- **Legitify** : audit des paramètres GitHub et des workflows CI/CD.
