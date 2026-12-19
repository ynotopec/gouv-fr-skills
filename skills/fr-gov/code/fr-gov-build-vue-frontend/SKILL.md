---

name: fr-gov-build-vue-frontend
description: Nuxt scaffolding, composables, frontend tests
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, frontend, vue3, nuxt, dsfr, vuedsfr, composables, tests]
    related_skills: [fr-gov-set-up-design-system, fr-gov-build-vue-design-system, fr-gov-choose-tech-stack, fr-gov-build-react-design-system, fr-gov-build-collab-suite-ui]
---
# Gouv-fr — Frontend Vue 3 / Nuxt 3

Vue 3 + **VueDsfr** (`@gouvminint/vue-dsfr`) et Nuxt 3. Le DSFR est obligatoire pour les projets du Ministère de l'Intérieur.

## Quand utiliser

- Construire une interface Vue 3 ou Nuxt 3 conforme DSFR.
- Échafauder VueDsfr, poser les composables (toaster) et les tests front.
- Ne pas utiliser pour React : `fr-gov-build-react-design-system`.

## Checklist

- [ ] Échafauder avec `pnpm create vue-dsfr` (Vue 3 + TS, ou Nuxt 3 + TS si SEO/SSR, first paint, routing par fichiers, auto-imports)
- [ ] Déclarer `@gouvminint/vue-dsfr` et `@gouvfr/dsfr` en dépendances directes, ensemble ; la version de `@gouvfr/dsfr` suit la plage de vue-dsfr (ex. `~1.14.4` pour vue-dsfr 8.x) sans l'élargir — deux résolutions = deux feuilles de style concurrentes
- [ ] Vérifier la version installée : `pnpm list @gouvminint/vue-dsfr` — éviter les 3.x (vieux CSS DSFR embarqué)
- [ ] Importer `@gouvminint/vue-dsfr/styles` (CSS scopé requis) ; ordre d'import des 5 couches CSS : `fr-gov-build-vue-design-system` (§ CSS — Ordre d'import obligatoire)
- [ ] Composants préfixés `Dsfr*` (`DsfrInput`, `DsfrButton`) — le paquet est `@gouvminint/vue-dsfr`, jamais `@gouvfr/dsfr-vue`/`Fr*` ; vérifier `package.json` et `node_modules/@gouvminint/vue-dsfr` avant de coder
- [ ] Fichiers de composants Vue en 2 mots minimum (`LoginForm.vue`, sauf `App.vue`)
- [ ] Formulaires : pas de prop `native-validators` — état d'erreur via `isInvalid` + `hint`/`errorMessage`, validé par votre logique (VeeValidate, Zod)
- [ ] Layout, typo, couleurs : utilitaires et tokens DSFR (`fr-container`, `fr-grid-row`, `fr-h1`…`fr-h6`, `--bf-500`…) — jamais de CSS maison, `font-size` codé en dur ou hex (`#000091`)
- [ ] Tests : Vitest + Vue Testing Library + Jest DOM (compatible Vitest — ne pas installer Jest) ; Playwright pour l'e2e
- [ ] Toaster : instance par requête SSR ou par SPA, jamais au niveau module ; `clearTimeout` à chaque suppression (fuites mémoire) ; IDs via `getRandomId` de VueDsfr, pas de générateur maison ; notifications déclenchées par action, pas pendant le rendu serveur
- [ ] Playwright sur Onyxia (root sans sandbox) : `args: ['--no-sandbox']` dans `playwright.config.ts`, sinon Chromium ne démarre pas

## Checklist optionnelle

- [ ] Pinia (état), Vue Router, date-fns (dates), UnoCSS (styles), Storybook (UI)
