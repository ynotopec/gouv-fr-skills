---

name: fr-gov-check-web-compliance
description: RGAA criteria, sample, DSFR interface, RGPD checklist
version: 0.2.1
license: MIT
author: etalab-ia
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, compliance, rgaa, dsfr, rgpd, accessibility, etat, design-system, data-protection]
    related_skills: [fr-gov-set-up-design-system, fr-gov-set-up-project-layout, fr-gov-secure-coding-rules, fr-gov-configure-cookie-consent]
---
# Gouv-fr — Conformité web (RGAA, DSFR, RGPD)

Évaluer une application de l'État contre trois référentiels et produire des constats opposables.

## Quand utiliser

- Passer une application au crible avant livraison ou homologation.
- Cadrer les règles de conformité d'un nouveau projet.
- Répondre « est-ce qu'on est conformes ? » avec un taux et une liste de critères, pas une impression.
- Ne pas utiliser pour un audit officiel ou une déclaration d'accessibilité : échantillon, preuves et limites de portée relèvent de `fr-gov-audit-app-compliance`.

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de `fr-gov-set-up-design-system` (celui qui contient `SKILL.md`).
- [ ] Documenter l'échantillon : accueil, contact, mentions légales, page d'accessibilité, plan du site, aide, authentification (celles qui existent), une page par type de service, un document téléchargeable par type, toutes les pages d'un processus, des pages de présentation distincte, et au moins 10 % de pages tirées au hasard
- [ ] Valider un critère seulement s'il l'est sur toutes les pages de l'échantillon ; un seul élément en échec l'invalide ; un critère est applicable dès qu'il l'est sur une page
- [ ] Distinguer taux de conformité (critères validés / applicables) et taux moyen du service (moyenne des taux par page) ; les documenter séparément dans le rapport
- [ ] Marquer « non applicable » uniquement pour contenu absent, contenu exempté, ou dérogation charge disproportionnée assortie d'une alternative numérique accessible ; jamais confondre avec « non évalué »
- [ ] RGAA 4.1.2 : appliquer la liste complète des 105 critères, intitulés officiels non reformulés : [rgaa-checklist](references/rgaa-checklist.md) ; revérifier la version en vigueur avant un audit officiel (RGAA 5 annoncé fin 2026)
- [ ] Critères de la thématique Scripts : déclarer l'environnement de test (navigateur + technologies d'assistance) ; sans environnement déclaré, ces critères sont non évalués, jamais comptés conformes
- [ ] DSFR : composants et tokens officiels uniquement ; toute personnalisation justifiée ; vérifier les classes `fr-*` contre le CSS officiel — valide : `python3 "$SKILL_DIR/scripts/verify_dsfr.py" <page>.html` (skill `fr-gov-set-up-design-system`)
- [ ] RGPD : appliquer les 20 points avec articles : [rgpd-checklist](references/rgpd-checklist.md) ; traquer en priorité base légale absente, conservation non appliquée techniquement, absence de procédure de violation à 72 h, données réelles en environnement de test
- [ ] Dégrossir l'accessibilité avec des outils automatisés, jamais pour conclure : `npx pa11y <url> --standard WCAG2AA --reporter cli` et `npx @axe-core/cli <url> --exit` ; le reste est manuel (DOM, clavier, technologies d'assistance)
- [ ] Repérer les traceurs tiers déposés sans consentement — ex. : `grep -rniE "googletagmanager|gtag\(|hotjar|facebook\.net|matomo" src/ public/` ; bandeau cookies : `fr-gov-configure-cookie-consent`
- [ ] Livrer un rapport listant par critère RGAA : validé / non validé / non applicable / non évalué, taux calculé sur les applicables, échantillon documenté, date de l'évaluation

## Pièges

- Une liste de bonnes pratiques n'est pas une checklist : six puces génériques ne couvrent pas 105 critères ; annoncer « conforme RGAA » sur cette base est un faux positif.
- Un test automatisé vert ne dit rien des critères manuels (ordre de lecture, pertinence des alternatives, cohérence des intitulés, pièges au clavier).
- RGAA et RGPD ne se recouvrent pas : deux référentiels, deux jeux de preuves, deux dates.

## Renvois

- Liste exhaustive des 105 critères RGAA : [rgaa-checklist](references/rgaa-checklist.md)
- Checklist RGPD, 20 points : [rgpd-checklist](references/rgpd-checklist.md)
- Audit officiel, déclaration d'accessibilité : `fr-gov-audit-app-compliance`
- Installation et composants DSFR : `fr-gov-set-up-design-system` ; icônes : `fr-gov-add-design-system-icons`