---

name: fr-gov-configure-cookie-consent
description: Tarte au Citron, third-party cookies, consent theme
version: 0.1.2
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [dsfr, cookie, tarteaucitron, rgpd, consent, management]
    related_skills: [fr-gov-set-up-design-system, fr-gov-check-web-compliance, fr-gov-secure-coding-rules]
---
# Gouv-fr — Cookies et RGPD (Tarte au Citron)

Thème DSFR pour le gestionnaire de consentement cookies Tarte au Citron.

## Quand utiliser

- Un site DSFR a besoin d'un gestionnaire de cookies conforme RGPD avec un design DSFR.
- Alternative au composant cookie natif du DSFR.
- Ne pas utiliser pour : applications sans cookies tiers, gestion de données personnelles autre que les cookies.

## Checklist

- [ ] Prérequis : tarteaucitron.js présent dans le projet ; DSFR installé et configuré (`fr-gov-set-up-design-system`)
- [ ] Copier les fichiers CSS du thème depuis le repo `dsfr-theme-tarteaucitron` dans le projet
- [ ] Charger le CSS du thème APRÈS le CSS de tarteaucitron — ordre impératif, sinon les styles ne sont pas écrasés
- [ ] Configurer les services de cookies — doc : [tarteaucitron.io/fr](https://tarteaucitron.io/fr/)
- [ ] Ne pas ajouter de classes d'icônes hors de la sous-police à 3 glyphes du thème sans vérifier leur rendu
- [ ] Vérifier : la barre de cookies affiche les couleurs/typographie DSFR, pas le style par défaut
- [ ] Vérifier : chaque service choisi (accepter/refuser) configure bien tarteaucitron
- [ ] Vérifier : le consentement s'enregistre et persiste entre les pages (cookie `tarteaucitron` présent)
- [ ] Composant cookie natif du DSFR encore en développement : prévoir une solution intermédiaire
