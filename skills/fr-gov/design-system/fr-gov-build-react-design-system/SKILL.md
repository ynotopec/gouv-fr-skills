---

name: fr-gov-build-react-design-system
description: react-dsfr, Next.js App Router, theme flash prevention
version: 0.1.1
license: MIT
platforms: [linux, macos, windows]
author: etalab-ia
metadata:
  hermes:
    tags: [dsfr, react, design-system, frontend, nextjs, etat, gouv-fr, ui]
    related_skills: [fr-gov-set-up-design-system, fr-gov-build-vue-frontend, fr-gov-check-web-compliance, fr-gov-build-vue-design-system]
---
# Gouv-fr — React DSFR (@codegouvfr/react-dsfr)

Bibliothèque React du Design System de l'État. Setup Next.js App Router, routing, icônes, formulaires.

## Quand utiliser

- Construire une interface React conforme au DSFR avec `@codegouvfr/react-dsfr`.
- Poser le setup Next.js App Router (anti-flash de thème), le routing, les icônes et les formulaires.
- Ne pas utiliser pour Vue : → `fr-gov-build-vue-design-system` ; DSFR seul : → `fr-gov-set-up-design-system`.

## Checklist

- [ ] Importer chaque composant par son chemin dédié : `import { Button } from "@codegouvfr/react-dsfr/Button"`
- [ ] Setup Next.js App Router en 3 fichiers, pattern minimal incompressible (Next.js 14+, react-dsfr v1.30+) : `defaultColorScheme.ts` (constante partagée), wrapper `"use client"` (avec `RegisterLink` pour `next/link`), `layout.tsx` serveur — code complet : [references/setup.md](references/setup.md)
- [ ] Les 3 éléments critiques du layout, tous présents : `createGetHtmlAttributes()` (pose `data-fr-scheme`/`data-fr-theme`/`suppressHydrationWarning` sur `<html>` côté SSR) ; `getScriptToRunAsap()` dans `<head>` (script anti-flash de thème avant le premier paint — son omission cause un flash blanc, régression la plus courante) ; `StartDsfrOnHydration` (re-scan du DOM après hydratation, sinon `aria-controls` muets)
- [ ] CSP : `nonce: undefined` ne vaut qu'en dev ; passer un `nonce` par requête à `getScriptToRunAsap()` (cf. [references/setup.md](references/setup.md))
- [ ] Noms v1.30+ uniquement : `DsfrProviderBase`, `StartDsfrOnHydration`, `createGetHtmlAttributes`, `DsfrHeadBase` — les anciens noms (`DsfrProvider`, `StartDsfr`, `getHtmlAttributes`, `DsfrHead`) n'existent plus dans le package
- [ ] Pas besoin de `transpilePackages` dans `next.config.mjs` : les imports directs `.../getHtmlAttributes` et `.../scriptToRunAsap` évitent le tree-shake de `DsfrHead.js` ; variantes avec `DsfrHeadBase` + `transpilePackages` : [references/setup.md](references/setup.md)
- [ ] Enregistrer `Link` une seule fois au démarrage : liens internes via le routeur, URLs externes en `<a>`, `href="#"` + `onClick` convertis en `<button>` accessible
- [ ] Classes utilitaires via `fr.cx("fr-grid-row", "fr-mt-4w", …)` ; grille 12 colonnes (`fr-col-*`), breakpoints sm/md/lg/xl
- [ ] Icônes typées : familles `fr-icon-*` et `ri-*`, autocomplétion TypeScript
- [ ] Thème : `useColors()` lit la palette résolue clair/sombre — seulement si le setup du layout est complet
- [ ] API complète des composants (Header, Footer, Card, Input, Alert, Modal…) : [references/components.md](references/components.md)
- [ ] Formulaires : props `nativeInputProps`/`nativeSelectProps` pour les attributs natifs ; boutons via `ButtonsGroup` avec `priority`

## Renvois

- Setup par framework (Next.js Pages Router, Vite, CRA) et pièges avancés (`transpilePackages`, icônes dynamiques `iconId`, re-init DSFR, ESLint) : [references/setup.md](references/setup.md)
- Installation DSFR CSS générique : `fr-gov-set-up-design-system`
