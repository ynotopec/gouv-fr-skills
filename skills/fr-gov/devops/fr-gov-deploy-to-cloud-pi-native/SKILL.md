---

name: fr-gov-deploy-to-cloud-pi-native
description: DSO console, GitLab mirror, ArgoCD, Vault, Kyverno
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, deployment, cloud-pi-native, argocd, gitops, harbor, vault, kyverno, dso]
    related_skills: [fr-gov-create-helm-chart, fr-gov-containerize-app-for-k8s, fr-gov-set-up-cloud-pi-native-cicd]
---
# Gouv-fr — Déploiement Cloud Pi Native

Faire passer une application de son dépôt GitHub à un namespace CPiN, et diagnostiquer quand ça ne bouge pas.

## Quand utiliser

- Onboarder une application sur Cloud Pi Native : projet, dépôts, environnements.
- Diagnostiquer un déploiement bloqué (miroir, ArgoCD, Vault, Kyverno).
- Pour la CI seule → `fr-gov-set-up-cloud-pi-native-cicd` ; pour le chart → `fr-gov-create-helm-chart`.

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de `fr-gov-create-helm-chart` (celui qui contient `SKILL.md`).
- [ ] Application éligible : Linux, **stateless**, configuration par variables d'environnement (même image partout), **rootless**, filesystem en **lecture seule**, ports > 1024, logs sur stdout (JSON ou GELF), Dockerfile dans le dépôt — corriger d'abord ce qui manque ; la Service Team aide mais ne fait pas à la place (*Build it, You run it*)
- [ ] Modèle mental respecté : chaîne **primaire** (GitHub, CI, releases) contrôle et publie ; GitLab DSO (secondaire) reconstruit, analyse, signe et pousse dans Harbor ; ArgoCD déploie le dépôt d'infra ; le flux part toujours du GitLab interne ; la **console** est la source de vérité — ce qui est modifié ailleurs est écrasé
- [ ] Projet créé dans la console : un projet = une application, rattaché à une organisation ; **le nom ne peut plus changer** ; équipe et rôles ajoutés
- [ ] Dépôts passés uniquement par la console (un reprovisionnement supprime les dépôts `plugin-managed` inconnus ; `mirror` et `infra-apps` protégés) : dépôt *applicatif* (Dockerfile + `.gitlab-ci-dso.yml`) et/ou *infra* (chart Helm, Kustomize, manifests — crée l'application ArgoCD) ; un seul dépôt peut jouer les deux rôles
- [ ] Environnement = namespace ; type choisi (dev/staging/integration/prod → cluster et quotas) ; quotas CPU/RAM/GPU = **somme des `resources.limits`** de tous les pods ; la console crée namespace, `registry-pull-secret`, quotas et application ArgoCD
- [ ] Révision, chemin et fichiers values réglés **dans la console**, pas dans l'UI ArgoCD ; fichiers `values-<env>.yaml`, `<env>` = nom de l'environnement
- [ ] Boucle de livraison : tag d'image qui change à chaque commit/version → synchronisation vers le GitLab CPiN (`sync-cpin`, skill `fr-gov-write-digital-factory-workflows`) → pipeline DSO (analyse Sonar, build Kaniko, scan Trivy, push et signature dans Harbor ; modèle : [gitlab-ci-dso.yml](references/gitlab-ci-dso.yml)) → tag mis à jour dans le dépôt d'infra → ArgoCD applique (statut `Healthy` ; *REFRESH* = relire GitLab, *SYNC* = appliquer ; auto-sync désactivé ⇒ SYNC manuel)
- [ ] Image de référence dans **Harbor** (construite et signée par la DSO), pas sur ghcr.io ; registres acceptés par Kyverno : docker.io, harbor, registry.redhat.io, quay.io, bitnami, ghcr.io ; image tierce seulement d'un registre public reconnu, jamais poussée depuis un poste
- [ ] Secrets applicatifs via Vault/VSO (`VaultStaticSecret`, `vaultAuthRef: vault-auth`, mount `<organisation>-<projet>`) ou SOPS/age ; jamais en ConfigMap ni dans Git
- [ ] Plusieurs branches/dépôts sur un environnement : fonctionnalité **Déploiements** (beta, console ≥ 9.25.0) ; dès qu'un déploiement existe il écrase la config des dépôts d'infra et les autres environnements ne sont plus régénérés — tout reporter avant d'en créer un
- [ ] Observabilité : Loki/Grafana (logs 6 mois), Prometheus (métriques 1 an en prod), dashboards *as code* dans le dépôt `infra-observability` (branche `main`)
- [ ] Avant de livrer : `helm template … | uv run --with pyyaml "$SKILL_DIR/scripts/check-cpin-rules.py"` (skill `fr-gov-create-helm-chart`) — règles en **audit en dev/preprod, bloquantes en prod** ; somme des `limits` ≤ quota ; NetworkPolicy pour tout flux hors règles injectées (same-namespace, ingress, logging, monitoring)
- [ ] Bloqué ? Consulter [depannage.md](references/depannage.md) (symptôme → cause → action)
- [ ] Inconnues à demander à la Service Team : route vs Ingress, quotas chiffrés, adresses de proxy ; le nom du fichier de pipeline (`.gitlab-ci-dso.yaml` vs `.yml`) varie selon les docs CPiN — vérifier sur votre instance

## Renvois

- Documentation officielle : [cloud-pi-native.fr](https://cloud-pi-native.fr)
- Chart et vérification Kyverno : `fr-gov-create-helm-chart` ; CI/CD GitHub et `sync-cpin` : `fr-gov-write-digital-factory-workflows`