---

name: fr-gov-set-up-pnpm-monorepo
description: Workspaces, Turborepo, shared packages, build cache
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, monorepo, pnpm, turbo, workspace, shared, build-cache]
    related_skills: [fr-gov-choose-tech-stack, fr-gov-set-up-project-layout]
---

# Gouv-fr — Monorepo pnpm & Turborepo

Architecture monorepo avec pnpm workspaces et Turborepo pour les projets Fabrique Numérique.

## Quand utiliser

- Projet avec client + serveur + bibliothèques partagées ; partager du code TypeScript entre front et back ; centraliser lint, tests et build.
- Ne pas utiliser pour : choix de framework (`fr-gov-choose-tech-stack`), arborescence d'un projet simple (`fr-gov-set-up-project-layout`).

## Checklist

- [ ] Prérequis : pnpm 10.x, Node.js 24.x LTS épinglé dans `.prototools`, `git init`
- [ ] Structure : `apps/` (applications) + `packages/` (code partagé) ; `pnpm-workspace.yaml` à la racine liste `apps/**` et `packages/**`
- [ ] Packages partagés scopés (`@scope/name`) et `"private": true` ; références inter-workspaces : `workspace:^` pour les dépendances de prod, `workspace:*` pour dev
- [ ] Lockfile unique `pnpm-lock.yaml` à la racine ; `pnpm install` à la racine uniquement, jamais par sous-package
- [ ] Turborepo : `turbo.json` avec `dependsOn: ["^build"]` pour build/lint (les dépendances internes d'abord), `outputs` précis (`dist/**` minimum) — des `outputs` mal définis cassent le cache ; `dev` en `cache: false` + `persistent: true`
- [ ] CI : `--filter` pour ne lancer que les packages affectés par la PR (ex. `pnpm turbo lint --filter=[HEAD~1]`, `--filter=apps/server...` pour inclure les dépendances)
- [ ] `.turbo` et `.pnpm-store` dans `.gitignore` (cache local, jamais commité)
- [ ] Validation : `pnpm install` sans erreur, `pnpm turbo build` dans le bon ordre, `pnpm turbo test`, code partagé accessible via `@monorepo/shared`

## Renvois

- Monorepo template : [laruiss/template-monorepo](https://github.com/laruiss/template-monorepo)
- Helm template : [this-is-tobi/helm-charts/template](https://github.com/this-is-tobi/helm-charts/tree/main/template)
