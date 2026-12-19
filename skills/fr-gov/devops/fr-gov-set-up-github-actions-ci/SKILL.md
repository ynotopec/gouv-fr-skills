---

name: fr-gov-set-up-github-actions-ci
description: Basic lint-test-build pipeline, CI strategy
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, ci, github-actions, pnpm, workflow]
    related_skills: [fr-gov-write-digital-factory-workflows, fr-gov-set-up-cloud-pi-native-cicd, fr-gov-configure-linting]
---
# Gouv-fr — CI GitHub Actions (base)

Principes et gabarit de base. Pour assembler les workflows réutilisables de fabnum-cicd (build, scans, release-please, chart Helm, synchro Cloud Pi Native), utiliser `fr-gov-write-digital-factory-workflows`.

## Quand utiliser

- Poser une CI GitHub Actions de base : lint, tests, build.
- Choisir entre pipeline maison et workflows réutilisables fabnum-cicd.
- Pour fabnum-cicd (scans, release, chart, synchro CPiN) → `fr-gov-write-digital-factory-workflows`.

## Checklist

- [ ] Chaîne CI : Lint (ESLint/Ruff) → Tests unitaires/intégration (Vitest/pytest) → Build → Tests E2E (Playwright) → Qualité de code (SonarQube)
- [ ] Chaîne CD : Scan CVE Trivy → Release avec changelog → Déploiement (lint Helm inclus)
- [ ] Privilégier les workflows réutilisables de [`dnum-mi/fabnum-cicd`](https://github.com/dnum-mi/fabnum-cicd) à un pipeline sur mesure (cohérence, scans de sécurité) ; référence `uses: dnum-mi/fabnum-cicd/.github/workflows/<nom>.yml@v0` — jamais `@main` (règle du repo) ; `@v0` flottant : figer sur `@v0.20` ou un SHA si besoin de stabilité
- [ ] `pnpm install --frozen-lockfile` en CI (évite les changements de dépendances inattendus) + cache du store pnpm pour accélérer
- [ ] Node `24` (LTS) sur tous les jobs
- [ ] Actions tierces pinnées (`@v6` maximum ici, SHA de préférence) ; jamais `@latest`, `@main`, `@master`
- [ ] Trivy scanne l'image **après** le build : l'image doit exister avant le scan
- [ ] Docker build + push puis scan Trivy ; lint Helm avant déploiement
- [ ] Gabarit minimal : jobs `lint` et `test` parallèles, `build` en `needs: [lint, test]` ; étapes : checkout, `pnpm/action-setup`, `actions/setup-node` avec `cache: pnpm`, install `--frozen-lockfile`, commande du job