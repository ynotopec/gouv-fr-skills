---

name: fr-gov-rest-api-conventions
description: OpenAPI, HTTP status codes, pagination, error responses
version: 0.1.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, api, rest, openapi, swagger, http, routes, logging]
    related_skills: [fr-gov-set-up-project-layout, fr-gov-choose-tech-stack, fr-gov-query-open-data-api]
---

# Gouv-fr — API RESTful

Conventions pour la conception d'APIs RESTful, la documentation OpenAPI et les tests d'API.

## Quand utiliser

- Concevoir une nouvelle API REST ; documenter avec OpenAPI/Swagger ; tester des endpoints avec des fichiers `.rest` ; standardiser les réponses d'erreur.
- Ne pas utiliser pour : échafaudage backend (`fr-gov-scaffold-backend-api`), choix de framework (`fr-gov-choose-tech-stack`).

## Checklist

- [ ] Routes uniquement au pluriel, jamais de verbes, noms seuls : `GET /cats`, `GET /cats/:id`, `POST /cats` (201), `PUT/PATCH/DELETE /cats/:id` — interdit : `/session/create`, `/users/get/1`, `/user/1`
- [ ] Codes HTTP : `200` succès, `201` créé (POST uniquement), `400` requête invalide, `401` non authentifié, `403` non autorisé, `404` non trouvé, `409` conflit, `429` trop de requêtes, `500` erreur serveur
- [ ] OpenAPI : Fastify `@fastify/swagger` + `@fastify/swagger-ui`, NestJS `@nestjs/swagger`, FastAPI auto-généré (`/docs`, `/redoc`) — la doc suit le code, pas l'inverse
- [ ] Logs : sortie standard (stdout), JSON structuré (pino pour Node, `logging` pour Python), temps de réponse loggé par requête, actions importantes loggées (connexion, création) ; niveaux `verbose`/`debug` (dev), `log` (info), `warn`, `error`
- [ ] Réponses d'erreur en français compréhensibles par l'utilisateur (ou clés de dictionnaire traduites côté client) ; gestion centralisée (filter/exception handler)
- [ ] Fichiers `.rest` (extension REST Client) pour tester les API ; token d'auth récupéré via `{{login.response.body.token}}` ; jamais de vrais credentials commités (utiliser `<token>` en placeholder)
- [ ] Validation : `curl` de `/docs` affiche la documentation OpenAPI ; routes au pluriel sans verbes ; chaque endpoint logge son temps de réponse ; réponses d'erreur structurées et en français
