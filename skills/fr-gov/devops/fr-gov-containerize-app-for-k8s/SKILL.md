---

name: fr-gov-containerize-app-for-k8s
description: Rootless Docker, multi-stage builds, OpenShift UID
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos]
metadata:
  hermes:
    tags: [gouv-fr, deployment, docker, kubernetes, helm, rootless, securitycontext, cpin, cloud-pi-native]
    related_skills: [fr-gov-create-helm-chart, fr-gov-install-dev-tools, fr-gov-choose-tech-stack]
---
# Gouv-fr — Déploiement Docker & Kubernetes

Règles pour construire des images prêtes pour Cloud Pi Native (K8s/OpenShift) et développer en local.

## Quand utiliser

- Créer un Dockerfile pour un projet Fabrique Numérique.
- Déployer sur Kubernetes ou OpenShift.
- Pour le chart Helm → `fr-gov-create-helm-chart` ; pour la console, le miroir, le pipeline DSO et ArgoCD → `fr-gov-deploy-to-cloud-pi-native`.

## Checklist

- [ ] Image de base légère : `*-alpine`, `*-slim` ou `distroless` ; Dockerfile dans le dépôt ; images de base publiques ou reconstruites par la plateforme
- [ ] Build multi-stage : dépendances de build séparées de la production ; lock files copiés avant le code source (cache de layers)
- [ ] `USER` non-root et port d'écoute non privilégié (> 1024, ex. `8080`) ; jamais `root` en prod
- [ ] Groupe root pour les fichiers écrits : `chown -R <uid>:0` + `chmod -R g=u` (l'UID est attribué au démarrage sur OpenShift)
- [ ] Tag versionné — jamais `latest` (bloqué par Kyverno en prod) : version applicative, SHA court ou digest
- [ ] Aucun secret, `.env` ou outil de dev dans l'image ; secrets via variables d'environnement ou secrets gérés
- [ ] securityContext conteneur : `runAsNonRoot: true`, `readOnlyRootFilesystem: true` (chemins inscriptibles en `emptyDir`, vérifier `/tmp`), `allowPrivilegeEscalation: false`, `capabilities.drop: [ALL]`, `seccompProfile: {type: RuntimeDefault}`
- [ ] Ne pas figer `runAsUser`/`runAsGroup`/`fsGroup` sur OpenShift/CPiN (le SCC alloue l'UID par namespace et rejette un UID hors plage) ; autorisés sur Kind/k3d
- [ ] Images construites par la chaîne DSO, jamais poussées depuis un poste ; volumes de dev (`node_modules`, `.venv`) non montés en prod
- [ ] Build et démarrage : `docker build -t test . && docker run --rm test`
- [ ] Test en lecture seule : `docker run --read-only test`
- [ ] Scan des vulnérabilités : `trivy image test` — aucune CVE CRITICAL