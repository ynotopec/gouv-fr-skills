---

name: fr-gov-set-up-design-system
description: DSFR install, CSS assets, HTML checks, NPM or CDN
version: 0.3.3
license: MIT
author: ynotopec
platforms: [linux, macos]
metadata:
  hermes:
    tags: [dsfr, design-system, etat, gouv-fr, ui, acces]
    related_skills: [fr-gov-add-design-system-icons, fr-gov-build-design-system-charts, fr-gov-build-design-system-emails, fr-gov-check-web-compliance, fr-gov-build-react-design-system]
---
# Gouv-fr — Intégration du DSFR

Le DSFR est le design system officiel de l'administration française : installation (NPM/CDN/clone) et vérification de conformité.

## Quand utiliser

- Construire une interface conforme au design system de l'État français.
- Installer ou configurer le DSFR (NPM, CDN ou clone) ; générer ou vérifier du HTML/CSS/JS conforme.
- Ne pas utiliser pour : emails (→ `fr-gov-build-design-system-emails`), graphiques (→ `fr-gov-build-design-system-charts`), pictogrammes en détail (→ `fr-gov-add-design-system-icons`), projets hors administration publique (usage réservé).

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] Usage réservé aux services de l'État (conditions d'utilisation du DSFR)
- [ ] Installer le paquet réel `npm install @gouvfr/dsfr` et servir son `dist/` complet plutôt que recoder le CSS à la main ; conserver `dist/fonts/` et `dist/icons/` (référencés par URLs relatives dans les feuilles de style, sinon 404)
- [ ] CGU ≥ v1.15.0 : le postinstall npm exige l'acceptation des CGU ; GitHub Releases ne distribue plus de zip — passer par NPM ou jsDelivr
- [ ] Lier dans `<head>` : `dist/dsfr.min.css` + `dist/utility/utility.min.css` ; charger avant `</body>` : `dist/dsfr.module.min.js` (`type="module"`) et `dist/dsfr.nomodule.min.js` (`nomodule`) — `dist/dsfr.min.js` N'EXISTE PAS (404)
- [ ] CDN sans npm : appliquer [references/cdn-integration.md](references/cdn-integration.md) (version exacte vérifiée 1.15.4) ; critère : aucun 404 ; servir la page via HTTP (`python3 -m http.server 8080`), jamais en `file://`
- [ ] depuis le clone : `git clone https://github.com/GouvernementFR/dsfr.git` puis `npm install && npm run build` — valide : `npm run build` termine sans erreur
- [ ] Thème : bascule automatique selon `prefers-color-scheme` ; forcer avec `data-fr-scheme="light"` ou `"dark"`
- [ ] Ne jamais inventer les classes (vérifiées contre le CSS 1.15.4) : bouton primaire = `fr-btn` seul (`fr-btn--primary` N'EXISTE PAS) ; skiplinks = `fr-skiplinks` + `fr-skiplinks__list` ; breadcrumb = `fr-breadcrumb__list`/`__link` (pas `__item`) ; tagline header = `fr-header__service-tagline` ; callout = `fr-callout` (+ `__title`, `__text`, modificateurs couleur palette DSFR), alertes info/success/error/warning = `fr-alert fr-alert--<type>` ; footer liens = `<ul class="fr-footer__content-list">` avec `<li>` sans classe et `<a class="fr-footer__content-link">`
- [ ] Pas de composant « hero » en 1.15.4 : `fr-hero*` N'EXISTENT PAS — bandeau titre = `<h1>` + `<p class="fr-text--lead">` + `<div class="fr-btns-group fr-btns-group--inline-md">`
- [ ] Le CSS officiel est la seule source de vérité : chaque classe `fr-*` du HTML comparée aux sélecteurs réels de `dsfr.min.css` + `utility.min.css` — valide : `python3 "$SKILL_DIR/scripts/verify_dsfr.py" <fichier>` (zéro classe inconnue, zéro asset manquant, code retour 0 ; sans classe `fr-*`, contrôle non évalué → retour 1, marquer sans objet dans le rapport)
- [ ] Navigateur indisponible (Chromium ou `libglib-2.0` manquant, sans sudo) : suivre [references/verify-no-browser.md](references/verify-no-browser.md)
- [ ] Le script ne vérifie que les classes CSS et assets locaux : il ne certifie ni la conformité DSFR globale, ni le RGAA, ni les URLs distantes ; avec navigateur dispo, comparer visuellement avec systeme-de-design.gouv.fr