---

name: fr-gov-build-design-system-charts
description: DSFR Chart, statistical web components, accessible data
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [dsfr, chart, data, visualization, vue, graph, graphique]
    related_skills: [fr-gov-set-up-design-system, fr-gov-check-web-compliance]
---
# Gouv-fr — Graphiques DSFR

DSFR Chart (`@gouvfr/dsfr-chart`) : web-components de visualisation conformes au DSFR (thème clair/sombre automatique).

## Quand utiliser

- Intégrer des graphiques (courbes, barres, secteurs, radar…) dans une application DSFR.
- Représenter des données statistiques publiques dans un tableau de bord accessible.
- Ne pas utiliser pour : visualisations hors DSFR ou graphiques interactifs complexes sur mesure (→ D3.js directement).

## Checklist

- [ ] Prérequis : Node.js ≥ 18.16.1, `package.json`, projet DSFR configuré (`dsfr.min.css`, `icons.min.css`, API JS) — sans le CSS DSFR, les couleurs sont cassées
- [ ] Installer : `npm install @gouvfr/dsfr-chart`
- [ ] Importer le bundle `Charts` ou un dossier par type (`LineChart/`, `BarChart/`…) pour ne charger que le nécessaire
- [ ] CDN sans npm : le bundle « fourre-tout » `Charts/` du README N'EXISTE PAS dans le paquet npm ; utiliser `https://cdn.jsdelivr.net/npm/@gouvfr/dsfr-chart@<version>/dist/DSFRChart/DSFRChart.js` + `DSFRChart.css` (autonome, enregistre les custom elements)
- [ ] Tags utilisés valides contre le catalogue officiel : `<line-chart>`, `<bar-chart>`, `<pie-chart>`, `<radar-chart>`, `<scatter-chart>`, `<gauge-chart>`, `<map-chart>`, `<bar-line-chart>`, `<table-chart>`, `<data-box>` — ne pas lister « de mémoire » de types (pas de heatmap ni box-plot)
- [ ] `<data-box>` : props obligatoires `id`, `name`, `source`, `date` présentes
- [ ] Formats de données respectés : `line-chart` multi-séries exige `x` répété par série ; `pie-chart` attend `x='[["groupe1","groupe2"]]'` et `y='[[v1,v2]]'` (listes de listes) ; `bar-chart` empilé : `y` = une liste de valeurs par série — vérifier les props dans la [doc officielle](https://gouvernementfr.github.io/dsfr-chart/), ne pas deviner
- [ ] Attributs `x`/`y`/`name` = chaînes JSON : délimiteur simple en HTML, échapper les `&` ; vérifier la cohérence des totaux vs source par reprogrammation (regex + `json.loads`), pas à l'œil
- [ ] Rendu sans erreur console, données affichées conformes aux datasets, bascule clair/sombre OK, responsive au redimensionnement
