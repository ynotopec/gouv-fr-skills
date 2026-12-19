---

name: fr-gov-scaffold-backend-api
description: Fastify, NestJS, FastAPI, logging, error handling
version: 0.2.2
license: MIT
author: ynotopec
platforms: [linux, macos]
metadata:
  hermes:
    tags: [gouv-fr, backend, fastify, nestjs, fastapi, api, tests]
    related_skills: [fr-gov-rest-api-conventions, fr-gov-choose-tech-stack, fr-gov-secure-coding-rules]
---

# Gouv-fr — Backend (Fastify, NestJS, FastAPI)

Node.js/TypeScript: **Fastify** or **NestJS**. Python: **FastAPI**.

## Quand utiliser

- Créer une API ou un service backend : échafaudage, structure, journalisation, gestion d'erreurs, documentation OpenAPI, tests.
- Reprendre un backend existant pour l'aligner sur les conventions Fabrique Numérique.
- Ne pas utiliser pour l'interface : `fr-gov-build-vue-frontend` ou `fr-gov-build-react-design-system`.

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] Tous : codes HTTP corrects (201 pour une création POST, pas 200) ; messages d'erreur en français ou clés de dictionnaire ; temps de réponse loggé sur chaque requête ; logs JSON structurés en stdout pour la collecte conteneur
- [ ] OpenAPI : enregistrer `@fastify/swagger` avant les routes, ou créer et exposer le document avec `SwaggerModule` (NestJS) ; FastAPI génère `/openapi.json`. Vérifier les routes et schémas exposés.

## Checklist conditionnelle

### Nouveau projet uniquement

- [ ] Échafauder via les scripts du skill (testés en CI) : `bash "$SKILL_DIR/scripts/scaffold-nestjs.sh" <nom>` (nestjs-pino, @nestjs/swagger, ESLint NestJS, décorateurs tsconfig), `bash "$SKILL_DIR/scripts/scaffold-fastify.sh" <nom>` (plugins, routes, schemas, error handler, logger, tests ; @fastify/swagger, @fastify/cors, @sinclair/typebox), `bash "$SKILL_DIR/scripts/scaffold-fastapi.sh" <nom>` (routers, schemas, services, models, utils ; ruff, pytest, lifespan)

### Selon le framework

- [ ] NestJS : modules et fichiers au pluriel (`CatsModule`, `CatsService`, `CatsController`)
- [ ] NestJS : logging via `nestjs-pino` (JSON automatique), pas le logger intégré ; `bufferLogs: true` dans `NestFactory.create()`, sinon logs perdus avant l'init de pino
- [ ] NestJS : le filtre global d'exceptions est enregistré dans `main.ts` (`app.useGlobalFilters(...)`), pas seulement défini ; `experimentalDecorators` + `emitDecoratorMetadata` dans `tsconfig.json`
- [ ] Fastify : validation JSON Schema obligatoire via `@sinclair/typebox` (inférence de types), pas optionnelle
- [ ] FastAPI : `async` pour les endpoints I/O, `def` (sync) pour le CPU-bound — sinon blocage de la event loop ; `lifespan` remplace `@app.on_event` (déprécié)

## Renvois

Gabarits détaillés, à ouvrir quand un projet doit être créé :

- [Fastify](references/fastify.md) — Node.js/TypeScript, plugins, routes, tests.
- [FastAPI](references/fastapi.md) — Python, Pydantic, async, tests.
