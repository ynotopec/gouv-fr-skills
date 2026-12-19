---

name: fr-gov-write-digital-factory-workflows
description: fabnum-cicd YAML, scans, release-please, Helm publishing
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, ci, cd, github-actions, fabnum-cicd, release-please, trivy, gitleaks]
    related_skills: [fr-gov-set-up-github-actions-ci, fr-gov-set-up-cloud-pi-native-cicd, fr-gov-create-helm-chart]
---
# Gouv-fr — CI/CD avec fabnum-cicd

Assembler les workflows réutilisables de [`dnum-mi/fabnum-cicd`](https://github.com/dnum-mi/fabnum-cicd) en un `ci.yml` (pull request) et un `cd.yml` (release + livraison vers Cloud Pi Native). Les gabarits de `references/` sont des instantanés : résoudre une release exacte ou un SHA, remplacer `<TAG_EXACT>` et vérifier les contrats à cette révision avant usage (`fr-gov-set-up-cloud-pi-native-cicd`).

## Quand utiliser

- Écrire ou réviser un `ci.yml` / `cd.yml` adossé aux workflows de `dnum-mi/fabnum-cicd`.
- Ajouter scans Trivy/Gitleaks, release-please, bump de chart ou synchro CPiN.
- Pour une CI minimale sans fabnum-cicd → `fr-gov-set-up-github-actions-ci` ; pour brancher l'ensemble sur CPiN → `fr-gov-set-up-cloud-pi-native-cicd`.

## Checklist

- [ ] Questions tranchées avant d'écrire : une seule image ou plusieurs (monorepo : `path-filter` + matrice `services` + paire build/attest par composant) ; chart Helm et où (dépôt : `update-helm-chart` `RUN_MODE: local` + `release-helm-local` ; dépôt dédié : `release-helm` ; autre dépôt : `dispatch-helm-chart`) ; branches `dev` (rc) et `main` (stable) (`ENABLE_PRERELEASE: true` + `sync-prerelease-branch` en dernier job) ; déploiement CPiN (`sync-cpin` **après** le bump du chart) ; PR obligatoire pour tout push (ruleset → GitHub App obligatoire pour le bump)
- [ ] Partir de [ci.yml](references/ci.yml) et [cd.yml](references/cd.yml), remplacer les `<APP>` et chemins ; retirer les jobs sans objet mais **garder `all-jobs-passed` à jour** : tout job ajouté ou retiré se répercute dans son `needs`
- [ ] Tous les appels au **même tag de release exact** (`vX.Y.Z`) ou SHA vérifié — jamais de tag flottant (`@v0`, `@v0.20`, `@main`)
- [ ] `permissions:` par job, au minimum ; l'appelant accorde l'union de ce que le workflow appelé déclare
- [ ] Jamais `secrets: inherit` : chaque secret passé nommément
- [ ] Credential : `GITHUB_TOKEN` d'abord ; **GitHub App** (`APP_CLIENT_ID` = Client ID `Iv23li…`, pas l'App ID ; `APP_PRIVATE_KEY` = `.pem` complet, les deux ensemble) dès qu'une PR de release doit déclencher la CI, pour l'automerge, le dispatch inter-dépôts ou un ruleset ; PAT en dernier recours ; un seul des deux secrets App fait échouer le job
- [ ] Image en minuscules : `ghcr.io/${GITHUB_REPOSITORY,,}` calculé une fois dans `expose-vars` ; booléens issus d'`env`/outputs comparés avec `== 'true'`
- [ ] Concurrence : `cancel-in-progress: true` en CI, `false` en CD ; actions tierces pinnées par SHA avec commentaire de version ; jamais `@main`/`@master`/`@latest`
- [ ] Secrets et variables créés : `APP_CLIENT_ID`, `APP_PRIVATE_KEY` (ensemble) ; `GITLAB_TRIGGER_TOKEN` (→ `GIT_MIRROR_TOKEN`) ; `SONAR_TOKEN`, `SONAR_PROJECT_KEY` ; pour `sync-cpin` aussi `GITLAB_URL`, `GITLAB_MIRROR_ID`, `GITLAB_PROJECT_NAME` en **variables** (`vars.` — un secret ne peut pas être passé dans `with:`) ; valeurs issues de la console CPiN (secrets du projet)
- [ ] Pièges matrice : matrice vide (`fromJSON('[]')`) = erreur, garder avec `if: … != '[]'` ; pas de matrice pour `attest-docker` (outputs d'un job matricé s'effondrent) ; `scan-trivy` : `CATEGORY` distinct par leg, `TIMEOUT` pour grosses images, `FAIL_ON_ERROR` `false` par défaut (informatif) ; `IMAGE_TARGET` obligatoire si le dernier stage du Dockerfile est `test`
- [ ] `sync-prerelease-branch` : `needs` = exactement les jobs qui committent sur `main` (`release`, `bump-chart`), sinon `release-app` échoue sur `dev` (« is missing N commit(s) »)
- [ ] `sync-cpin` après le bump du chart (avant : GitLab voit l'ancien état) ; `CACHE_MODE: min` si couches lourdes (budget 10 Go) ; `clean-images` ne reçoit que des PR fermées
- [ ] Vérifier : `actionlint`, puis une PR de test ; contrôler que la CI se lance sur la PR de release

## Renvois

- Catalogue et permissions par workflow : [workflows.md](references/workflows.md) ; sources : `dnum-mi/fabnum-cicd/docs/workflows/`
- Chart et contraintes CPiN : `fr-gov-create-helm-chart`, `fr-gov-deploy-to-cloud-pi-native`