---

name: fr-gov-build-collab-suite-ui
description: LaSuite, Cunningham, React sharing and navigation
version: 0.1.1
license: MIT
platforms: [linux, macos, windows]
author: etalab-ia
metadata:
  hermes:
    tags: [lasuite, react, ui-kit, cunningham, frontend, etat, gouv-fr, design-system]
    related_skills: [fr-gov-build-react-design-system, fr-gov-set-up-design-system, fr-gov-build-vue-frontend, fr-gov-check-web-compliance]
---
# Gouv-fr — LaSuite UI Kit (@gouvfr-lasuite)

> Source : [`etalab-ia/skills`](https://github.com/etalab-ia/skills) (`lasuite-ui-kit`), adapté localement.

Bibliothèque React de composants partagés entre les applications LaSuite : `@gouvfr-lasuite/ui-kit` (layout, recherche, menus, partage) et `@gouvfr-lasuite/cunningham-react` (Button, Input, Select, Modal, DataGrid).

## Quand utiliser

- Construire une interface React pour une application LaSuite (Docs, Drive, People, Webinaire, Messagerie).
- Utiliser ui-kit et cunningham-react : layout, navigation, recherche, partage, invitations.
- Ne pas utiliser pour le DSFR seul : voir `fr-gov-build-react-design-system`.

## Checklist

- [ ] Installer les packages : `npm install @gouvfr-lasuite/ui-kit @gouvfr-lasuite/cunningham-react @gouvfr-lasuite/cunningham-tokens @fontsource/material-icons` (peer : `react >= 19`)
- [ ] Toujours envelopper l'app dans `CunninghamProvider` importé depuis `@gouvfr-lasuite/ui-kit` (pas depuis cunningham-react : il ajoute les traductions LaSuite FR/EN)
- [ ] Importer les composants LaSuite depuis `@gouvfr-lasuite/ui-kit` et les composants de base depuis `@gouvfr-lasuite/cunningham-react`
- [ ] Styliser via les CSS custom properties Cunningham (`var(--c--theme--colors--primary-600)`, `--c--theme--spacings--*`, `--c--theme--font--sizes--*`), jamais de couleurs en dur
- [ ] Icônes : `<Icon name="arrow_drop_down" />` — noms Material Icons en snake_case ; `type` (`IconType.FILLED` défaut ou `OUTLINED`), `size` (`IconSize.X_SMALL`…`X_LARGE` ou pixels)
- [ ] Responsive via `useResponsive()` : `isMobile`, `isTablet`, `isDesktop` (breakpoints 768px / 1024px)
- [ ] Structure de page complète via `MainLayout` (`leftPanelContent`, `rightPanelContent`, `rightHeaderContent`, `enableResize`) ; `Hero` + `HomeGutter` pour les pages d'accueil ; `ProConnectButton` pour la connexion
- [ ] Recherche via `QuickSearch` + `QuickSearchGroup` + `QuickSearchItemTemplate` (données typées `QuickSearchData`)
- [ ] Menus : `DropdownMenu` et `ContextMenu` partagent le même type `MenuItem` — le définir une fois ; `ContextMenu` exige `ContextMenuProvider` à la racine ; options destructives en `variant: "danger"` avec séparateurs `{ type: "separator" }`
- [ ] Partage/invitations : `InvitationUserSelectorList` (rôles, sélection) et `AccessRoleDropdown` (rôles disponibles, permissions via `canUpdate`/`canDelete`)
- [ ] Setup complet (cunning.ts, thèmes, tokens, Vite / Next.js App Router et Pages Router) : [references/setup.md](references/setup.md)

## Renvois

- [Composants ui-kit](references/components.md) — API complète : Layout, Navigation, Recherche, Utilisateurs, Affichage, Modales, Auth, Partage.
- [Composants Cunningham](references/cunningham.md) — API complète : Button, Input, Select, Modal, DataGrid, etc.
- [Setup](references/setup.md) — installation, configuration du provider, thèmes, design tokens, setup par framework.