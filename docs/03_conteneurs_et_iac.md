# Phase 3 – Sécurité des conteneurs, SBOM, signature et IaC

Cette phase sécurise **ce qui est empaqueté et déployé** : le `Dockerfile`, l'image Docker, ses composants (SBOM), sa signature et le code d'infrastructure (Terraform, Ansible, Helm).

---

## 1. Bonnes pratiques conteneur appliquées

- **Image de base légère** : `python:3.12-slim` (moins de paquets = moins de failles). On peut aussi mentionner les images **Alpine** et **distroless** (encore plus minimales, sans shell).
- **Multi-stage build** : sépare l'installation (`builder`) de l'image finale.
- **Utilisateur non-root** : `appuser` dans le `Dockerfile` + `runAsNonRoot: true` dans Helm.
- **Lint Dockerfile** : vérifié automatiquement par **Hadolint**.
- **Scan de l'image** : **Trivy** (bloquant `CRITICAL/HIGH`) + **Grype** (audit).

---

## 2. SBOM & signature d'image (SLSA)

- **SBOM** (*Software Bill of Materials*) : inventaire exact de tous les paquets contenus dans l'image.  
  → Généré par **Syft** en deux formats standards : **CycloneDX** (`sbom-cyclonedx.json`) et **SPDX** (`sbom-spdx.json`).
- **Signature avec Cosign (Sigstore)** : garantit que l'image n'a pas été modifiée entre le build et le déploiement.
  - En CI (GitHub Actions), `cosign sign` utilise l'authentification **OIDC keyless** (aucune clé privée à stocker !).
  - Pour tester en local (découverte) :
    ```powershell
    cosign generate-key-pair
    cosign sign --key cosign.key <mon-image>
    cosign verify --key cosign.pub <mon-image>
    ```
  - Cette étape contribue à la **provenance logicielle (SLSA)**.

---

## 3. Infrastructure as Code (IaC) & erreurs fréquentes

Dans `iac/`, nous avons 3 exemples simples :
- `iac/terraform/main.tf` : réseau, volume et conteneur Docker durci.
- `iac/ansible/playbook.yml` : vérification et lancement via Docker Compose.
- `iac/helm/devsecops-app/` : chart Kubernetes avec `readOnlyRootFilesystem`, `drop: ["ALL"]` et `probes`.

**Mauvaises configurations IaC évitées** (vérifiées par **Checkov**, **tfsec**, **KICS**) :
- ports exposés sur `0.0.0.0` sans besoin (on limite à `127.0.0.1` dans Terraform),
- conteneurs `privileged: true`,
- utilisateur `root`,
- droits / capabilities excessifs.

---

## 4. Benchmarks de sécurité (CIS)

Commandes simples à exécuter sur un hôte Linux / cluster Kubernetes pour auditer la configuration :

### CIS Docker Benchmark (`docker-bench-security`)
```bash
docker run --rm --net host --pid host --userns host --cap-add audit_control \
  -v /var/run/docker.sock:/var/run/docker.sock:ro \
  docker/docker-bench-security
```

### CIS Kubernetes Benchmark (`kube-bench`)
```bash
kubectl apply -f https://raw.githubusercontent.com/aquasecurity/kube-bench/main/job.yaml
kubectl logs job/kube-bench
```

---

## 5. Registre privé sécurisé : Harbor

**Harbor** est un registre d'images Docker d'entreprise qui intègre **Trivy** et la vérification des signatures **Cosign**.

Principe simple de mise en place :
1. Installer Harbor sur une VM Linux via le package officiel (*offline/online installer*).
2. Créer un projet privé `devsecops-demo`.
3. Activer dans *Policy* :
   - **Scan on push** (scan automatique Trivy à chaque `docker push`).
   - **Prevent vulnerable images from running** (bloquer `CRITICAL`).
   - **Cosign content trust** (n'accepter que les images signées).
4. En CI, remplacer `ghcr.io` par l'URL de Harbor et ajouter les secrets `HARBOR_USER` / `HARBOR_PASSWORD`.
