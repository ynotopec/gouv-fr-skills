---

name: fr-gov-choose-tech-stack
description: Approved frameworks, Prisma, toolchain versions
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, stack, framework, vue, nestjs, fastify, fastapi, prisma, eslint, typescript]
    related_skills: [fr-gov-set-up-project-layout, fr-gov-set-up-pnpm-monorepo, fr-gov-containerize-app-for-k8s]
---

# Gouv-fr — Stack technique

Stack unifiée recommandée par la Fabrique Numérique : interopérabilité, maintenance à long terme, standards du numérique public.

## Quand utiliser

- Lancer un nouveau projet Fabrique Numérique ; choisir une librairie ou un framework ; onboarding.
- Ne pas utiliser pour : lint (`fr-gov-configure-linting`), monorepo (`fr-gov-set-up-pnpm-monorepo`), API (`fr-gov-rest-api-conventions`), outillage (`fr-gov-install-dev-tools`).

## Checklist

- [ ] Prérequis : pnpm 10.x (`corepack enable pnpm`), proto (gestionnaire de versions), uv ≥ 0.4 (Python)
- [ ] Lancement : Vue 3/DSFR `pnpm create vue-dsfr` ; FastAPI `uv init` ; NestJS `pnpm create nest-app` ; Fastify `pnpm create fastify-app`
- [ ] Front : Vue 3 ou Nuxt 3 + `@gouvminint/vue-dsfr`, VueRouter, Pinia, Vite, UnoCSS ; tests Vitest + Vue Testing Library + Jest DOM, e2e Playwright, UI Storybook ; dates via date-fns
- [ ] Node : Fastify (JSON Schema via TypeBox) ou NestJS (DTO validés via `ValidationPipe`) ; Prisma pour la persistance, pas la validation HTTP ; pino / nestjs-pino. OpenAPI : `fr-gov-scaffold-backend-api`
- [ ] Back Python : FastAPI ; ORM SQLAlchemy ou Tortoise ; validation Pydantic v2 ; uv (`pyproject.toml` + `uv.lock`)
- [ ] TypeScript strict : `enum`, `namespace`, `any` proscits ; `as const` pour les littéraux immuables ; Zod pour la validation runtime ; `interface` pour les contrats, `type` pour les unions
- [ ] Versions épinglées : Node 24.x LTS via `.prototools` + `engines`, pnpm 10.x, Python 3.12+, TypeScript dernier stable — pnpm uniquement, jamais `npm`
- [ ] Monorepo : pnpm workspaces `apps/` + `packages/`, Turborepo, configs partagées (`eslint-config`, `tsconfig`, types) dans `packages/`
- [ ] Prisma : modèles `PascalCase` singulier, champs `camelCase` mappés en `snake_case` via `@map`, tables pluriel via `@@map` ; créer en développement avec `prisma migrate dev`, appliquer les migrations versionnées en CI/production avec `prisma migrate deploy` ; jamais de `dev` en production ; singleton PrismaClient ; seeding via `prisma/seed.ts`
- [ ] Prisma 7+ : générateur `prisma-client` (pas `prisma-client-js`, déprécié), chemin `output` explicite, TypeScript généré dans le projet — valide : `npx prisma validate`
- [ ] Dates : stocker et comparer en UTC, conversion locale uniquement à l'affichage, ISO 8601 avec millisecondes, validation côté client ET serveur
- [ ] ESLint `@antfu/eslint-config` remplace Prettier ; flat config depuis ESLint v9 (pas de `.eslintrc`) ; désactiver `no-irregular-whitespace` pour les espaces insécables français — détail : `fr-gov-configure-linting`
- [ ] TypeScript : `npx tsc --noEmit` sans erreur en mode strict
