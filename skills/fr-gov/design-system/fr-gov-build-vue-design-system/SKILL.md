---

name: fr-gov-build-vue-design-system
description: VueDsfr components, SFC imports, Nuxt integration
version: 1.0.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [dsfr, vue, vuejs, vue-3, composants, etat, gouv-fr, ui]
    related_skills: [fr-gov-set-up-design-system, fr-gov-build-design-system-charts, fr-gov-build-design-system-emails, fr-gov-check-web-compliance, fr-gov-build-react-design-system, fr-gov-build-collab-suite-ui]
---
# Gouv-fr — VueDsfr — composants Vue 3 DSFR

VueDsfr (`@gouvminint/vue-dsfr`) : portage en **Vue 3** du DSFR. Plugin ou imports nommés.

## Quand utiliser

- Construire une application Vue 3 / Vue CLI / Nuxt 3 conforme DSFR (composants, formulaires, navigation).
- Ne pas utiliser pour : visualisation de données (→ `fr-gov-build-design-system-charts`), emails (→ `fr-gov-build-design-system-emails`), projets hors administration publique.

## Checklist

- [ ] Prérequis : `vue@^3.4.0`, npm/yarn/pnpm, `@gouvfr/dsfr` installé côté projet
- [ ] Installer `npm install @gouvminint/vue-dsfr` ; préférer le mode plugin (`app.use(VueDsfr)`) ; en mode « sans plugin », enregistrer chaque composant explicitement via `.component()`
- [ ] Importer les **5 couches CSS dans cet ordre** : `@gouvfr/dsfr/dist/core/core.main.min.css`, `component/component.main.min.css`, `utility/utility.main.min.css`, `scheme/scheme.min.css`, puis `@gouvminint/vue-dsfr/styles` en dernier — l'omettre casse le rendu (`vue-dsfr.css` ne contient que des règles scopées, pas le DSFR)
- [ ] Aligner la version de `@gouvfr/dsfr` sur la plage tilde exigée par la version de VueDsfr, jamais une plage plus large (sinon deux versions résolues = deux feuilles concurrentes) — valide : `npm view @gouvminint/vue-dsfr@<version> dependencies.@gouvfr/dsfr` puis `pnpm why @gouvfr/dsfr`
- [ ] Nuxt 3 : déclarer les CSS dans `nuxt.config.ts` et laisser `unplugin-vue-components` (resolver `vueDsfrComponentResolver`) gérer l'auto-import — ne pas mixer imports manuels et auto-import
- [ ] Composants préfixés `Dsfr` (sauf `VIcon`) : ne pas utiliser les classes `fr-*` en direct avec les composants — le composant gère les classes
- [ ] Icônes personnalisées : `customIconCollectionsCreator` du meta package ; collections dans `icons/` du projet
- [ ] Usage réservé à l'administration publique (conditions DSFR)
- [ ] Vérifier la version npm (`npm view @gouvminint/vue-dsfr version`) : la version exacte importe pour la compatibilité CSS
- [ ] Rendu vérifié : classes `fr-*` attendues dans le DOM, aucun style cassé, événements des composants de formulaire conformes (`@change`, `@update:modelValue`), thème `data-fr-scheme` appliqué
- [ ] Docs officielles : [docs.vue-ds.fr](https://docs.vue-ds.fr/) ; démo : [vue-ds.fr](https://vue-ds.fr/) ; source : [betagouv/vue-dsfr](https://github.com/betagouv/vue-dsfr)
