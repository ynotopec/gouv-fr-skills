---

name: fr-gov-project-conventions
description: Naming, TypeScript strict, branches, commit conventions
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos]
metadata:
  hermes:
    tags: [gouv-fr, conventions, nommage, architecture, typescript, fr-gov-rest-api-conventions]
    related_skills: [fr-gov-set-up-project-layout, fr-gov-configure-linting, fr-gov-choose-tech-stack]
---
# Gouv-fr — Conventions de développement

Règles transverses des projets Fabrique Numérique. Language-agnostic sauf mention.

## Quand utiliser

- Démarrer un projet : fixer nommage, arborescence, TypeScript.
- Trancher une question de convention en revue.
- Ne pas utiliser pour : outillage (`fr-gov-install-dev-tools`), lint (`fr-gov-configure-linting`), API (`fr-gov-rest-api-conventions`), revue (`review-code`).

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] Depuis la racine du projet : `bash "$SKILL_DIR/scripts/check-project.sh"` (branche et nommage). Branche `<type>/<kebab-desc>#<ticket>` : `feat`, `fix`, `hotfix`, `tech`, `docs`, `refactor`
- [ ] Commits en Conventional Commits (français accepté)
- [ ] Fichiers et dossiers en `kebab-case` sauf noms imposés par les outils ; composants Vue en `PascalCase`, deux mots minimum sauf `App.vue`
- [ ] Noms explicites : booléens `is/hasXxx`, dates `xxxDate`/`xxxAt`, constantes `SCREAMING_SNAKE_CASE` ; anglais sauf terme métier clarifié (`demarche`, `affaire`)
- [ ] TypeScript en mode `strict` ; `enum` et `namespace` bannis (émettent du JS runtime)
- [ ] Fonctions ≤ 20 lignes et un seul objectif ; lignes ≤ 120 ; retour anticipé plutôt qu'imbrication profonde
- [ ] Erreurs jamais avalées : logger puis re-throw ; erreurs typées (`class X extends Error`)
- [ ] `async/await` plutôt que `.then()` ; constantes nommées, pas de nombres magiques
- [ ] Toute dépendance : version stable épinglée (jamais `@latest`/`@master`), maintenue (< 12 mois), Security.md présent, taille bundle vérifiée
- [ ] GitHub Actions : appliquer les règles de `fr-gov-set-up-github-actions-ci`
- [ ] Cible par défaut : Cloud Pi Native (K8s/OpenShift rootless dès le jour 1)
- [ ] Avant production : Docker multi-stage non-root avec healthchecks ; logs JSON structurés avec `request_id` ; endpoints `/health` et `/readiness` ; OpenAPI auto-généré ; plan de rollback documenté ; tests unitaires + intégration dès le jour 1 ; async pour I/O, file pour CPU-intensive
- [ ] Valider les entrées avant tout accès aux données ; CORS restreint ; auth JWT/OAuth2. Validation et migrations : voir `fr-gov-choose-tech-stack`
- [ ] Architecture modulaire, API découplée de la logique IA
- [ ] ESLint remplace Prettier (`@antfu/eslint-config` seul) ; Ruff remplace black, flake8, isort et pyupgrade
- [ ] Logs : messages en français pour les projets français, clés structurées en anglais

## Checklist optionnelle

- [ ] `README.md` : prérequis, quick start, table des scripts
- [ ] `CONTRIBUTING.md` si contributeurs externes
- [ ] Documentation utilisateur : guide pas à pas, fonctionnalités, FAQ, contact

## Renvois

- Routes, codes HTTP, réponses d'erreur, OpenAPI, fichiers `.rest` : `fr-gov-rest-api-conventions` (source unique)
- ESLint flat config, Ruff, EditorConfig : `fr-gov-configure-linting`
- Arborescence du dépôt : [arborescence](references/arborescence.md)
- TypeScript strict (tsconfig, types) : [typescript](references/typescript.md)
