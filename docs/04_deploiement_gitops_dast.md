# Phase 4 – Déploiement continu sécurisé, GitOps, Politiques et DAST

Cette phase déploie l'application en **préproduction (staging)** et teste son comportement **en cours d'exécution**.

---

## 1. Stratégies de déploiement (notions clés)

- **RollingUpdate** *(utilisé dans `k8s/deployment.yaml`)* : remplace les anciens conteneurs un par un sans coupure.
- **Blue/Green** : on fait tourner 2 environnements (`Blue` = version actuelle, `Green` = nouvelle version). Si `Green` est valide, on bascule le trafic ; sinon on revient immédiatement sur `Blue`.
- **Canary** : on envoie d'abord une petite partie du trafic (ex. 10 %) vers la nouvelle version, puis 100 % si tout va bien.
- **Rollback automatique** : retour à la version précédente si les vérifications de santé (`/health`) ou les tests échouent.
  ```bash
  kubectl rollout undo deployment/devsecops-app -n devsecops-staging
  ```

---

## 2. Kubernetes (`k3s` / `minikube`) et GitOps (`Argo CD` / `Flux`)

- **Manifestes Kubernetes simples** dans [k8s/](../k8s/) :
  - `namespace.yaml` : active les **Pod Security Standards** (`restricted`).
  - `deployment.yaml` : `runAsNonRoot`, `readOnlyRootFilesystem`, `drop: ["ALL"]`, `seccompProfile`, `probes` `/health`.
  - `service.yaml` : expose l'application en interne (`ClusterIP`).
- **Tester avec minikube ou k3s** :
  ```bash
  kubectl apply -f k8s/namespace.yaml
  kubectl apply -f k8s/deployment.yaml -f k8s/service.yaml
  kubectl get pods -n devsecops-staging
  ```
- **GitOps avec Argo CD** : [argocd-app.yaml](../k8s/argocd-app.yaml) synchronise automatiquement le cluster avec la branche `main` du dépôt Git (`selfHeal: true`).  
  *(Alternative citée dans le PDF : **Flux**, qui suit le même principe déclaratif basé sur Git.)*

---

## 3. Politiques d'admission Kubernetes (Policy as Code)

Avant d'accepter un Pod dans le cluster, Kubernetes vérifie nos règles dans [policies/](../policies/) :
- **Kyverno** ([kyverno-require-nonroot.yaml](../policies/kyverno-require-nonroot.yaml)) : écrit en YAML simple, bloque les conteneurs `root` et l'escalade de privilèges.
- **OPA Gatekeeper** ([opa-gatekeeper-nonroot.yaml](../policies/opa-gatekeeper-nonroot.yaml)) : écrit en langage **Rego**, interdit `allowPrivilegeEscalation != false`.

---

## 4. Tests DAST (Dynamic Application Security Testing)

Contrairement au SAST qui lit le code, le **DAST** envoie de vraies requêtes HTTP à l'application lancée pour détecter :
- injections (SQL, commandes),
- failles XSS,
- problèmes d'authentification,
- en-têtes HTTP de sécurité manquants (`CSP`, `X-Frame-Options`, `X-Content-Type-Options`, etc.).

Dans le pipeline [phase4-deploy-dast.yml](../.github/workflows/phase4-deploy-dast.yml) :
1. L'application démarre via `docker compose up -d --build`.
2. **OWASP ZAP** lance un *baseline scan* et génère `zap-report.html` + `zap-report.json`.
3. **Nuclei** complète le test avec des templates de vulnérabilités connus (`nuclei-report.json`).
4. Les conteneurs sont arrêtés proprement et les rapports sont sauvegardés.
