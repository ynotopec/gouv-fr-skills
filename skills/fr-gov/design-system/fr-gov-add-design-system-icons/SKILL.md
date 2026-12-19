---

name: fr-gov-add-design-system-icons
description: DSFR pictograms, SVG artwork, official icon classes
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [dsfr, artwork, pictogram, icon, svg, illustration]
    related_skills: [fr-gov-set-up-design-system, fr-gov-check-web-compliance]
---
# Gouv-fr — Pictogrammes et icônes DSFR

Les assets visuels du DSFR (pictogrammes SVG, icônes, motifs décoratifs) sont inclus dans le paquet `@gouvfr/dsfr` — pas de dépôt séparé à installer.

## Quand utiliser

- Intégrer un pictogramme ou une icône officielle dans une application DSFR.
- Ajouter un motif décoratif ou une illustration institutionnelle.
- Ne pas utiliser pour : logo Marianne (classe `fr-logo`, gérée par `fr-gov-set-up-design-system`), création de pictogrammes hors charte.

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de `fr-gov-set-up-design-system` (celui qui contient `SKILL.md`).
- [ ] Installer le paquet officiel : `npm install @gouvfr/dsfr` (aucun dépôt séparé)
- [ ] Pictogrammes : référencer `dist/artwork/pictograms/<thème>/*.svg` ; thèmes réels : `accessibility`, `buildings`, `digital`, `document`, `environment`, `health`, `institutions`, `leisure`, `map`, `system` (pas `systeme`)
- [ ] Fonds décoratifs : `dist/artwork/background/ovoid.svg`, `light.svg`, `dark.svg`, `system.svg`
- [ ] Classes artwork uniquement dans la famille officielle : `fr-artwork`, `fr-artwork-decorative`, `fr-artwork-background`, `fr-artwork-major`, `fr-artwork-minor`, `fr-artwork-motif` (+ variantes couleur `--blue-ecume`, `--green-bourgeon`, …) — `fr-artwork-ministery`, `fr-artwork-brand`, `fr-artwork-theme-*` N'EXISTENT PAS
- [ ] Icônes : importer explicitement `dist/utility/icons/icons.min.css` (1044 classes `fr-icon-*`) — `dsfr.min.css` seul n'en définit aucune
- [ ] Nommage : `fr-icon-*` uniquement ; `fr-fi-*` ne survit que comme modificateurs `fr-fi--sm/md/lg` (`fr-fi-checkbox-line` n'existe pas → `fr-icon-checkbox-line`)
- [ ] Icônes sociales récentes (Bluesky, etc.) : vérifier la classe dans le CSS de la version épinglée avant usage
- [ ] Chaque classe `fr-*` utilisée existe dans le CSS officiel — valide : `python3 "$SKILL_DIR/scripts/verify_dsfr.py" page.html`
- [ ] Accessibilité : `alt` descriptif obligatoire sur les images signifiantes ; `alt=""` + `aria-hidden="true"` pour le purement décoratif
- [ ] Les images rendent (chemin `dist/artwork/...` correct, asset en HTTP 200)