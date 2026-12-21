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

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] Chaîne CI : Lint (ESLint/Ruff) → Tests unitaires/intégration (Vitest/pytest) → Build → Tests E2E (Playwright) → Qualité de code (SonarQube)
- [ ] Actions tierces et workflows externes : SHA complet vérifié, commenté avec la version. Exception pour les workflows `dnum-mi/fabnum-cicd` : une même release exacte `vX.Y.Z` ou un même SHA vérifié ; jamais de tag flottant.
- [ ] Avec PyYAML : `python3 "$SKILL_DIR/scripts/check-pins.py" .` contrôle les références des workflows (hors actions locales et images Docker) ; vérifier séparément la provenance du SHA.

## Checklist conditionnelle

- [ ] Fabrique numérique : préférer les workflows réutilisables de `fr-gov-write-digital-factory-workflows`.
- [ ] Projet pnpm : `pnpm install --frozen-lockfile` en CI (évite les changements de dépendances inattendus) + cache du store pnpm pour accélérer
- [ ] Projet Node : même version Node sur tous ses jobs.
- [ ] Si CD : Trivy → release et changelog → déploiement.
- [ ] Conteneur : build → scan Trivy → push ; lint Helm avant déploiement.

## Checklist optionnelle

- [ ] Gabarit minimal : jobs `lint` et `test` parallèles, `build` en `needs: [lint, test]` ; étapes : checkout, `pnpm/action-setup`, `actions/setup-node` avec `cache: pnpm`, install `--frozen-lockfile`, commande du job
