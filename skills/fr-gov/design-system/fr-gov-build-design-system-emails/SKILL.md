---

name: fr-gov-build-design-system-emails
description: DSFR Mail, HTML templates, Outlook, responsive layout
version: 0.1.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [dsfr, email, template, gouv-fr, mail, accessible]
    related_skills: [fr-gov-set-up-design-system, fr-gov-configure-cookie-consent, fr-gov-check-web-compliance]
---
# Gouv-fr — Templates email DSFR

Template d'email officiel conforme au DSFR pour les communications des services gouvernementaux.

## Quand utiliser

- Créer un email institutionnel officiel d'un service de l'État (responsive, mode sombre, compatible Outlook).
- Intégrer un email dans une application web (Drupal, Laravel, etc.).
- Ne pas utiliser pour : newsletters marketing grand public, emails hors administration publique.

## Checklist

- [ ] Obtenir le template : `git clone https://github.com/GouvernementFR/dsfr-mail.git` ; partir de `template-generique.html` (sections modulaires : en-tête Marianne, titre, contenu, texte/image, mise en avant, cartes, contact, pied de page)
- [ ] Usage réservé : ne pas employer ce template hors des sites de l'État
- [ ] Structure en tableaux HTML obligatoires (compatibilité maximale) ; styles inline privilégiés (Outlook : styles MSO, VML pour les images)
- [ ] Personnaliser logo Marianne, nom du service et remplacer les images placeholder par les visuels officiels
- [ ] Images hébergées publiquement (URLs publiques, jamais locales) — sinon elles ne chargent pas dans les clients
- [ ] Mode sombre : utiliser les classes `.darkmode`, `.darkmode-1` à `.darkmode-6`, `.darkmode-button-*` du template
- [ ] Le template est une adaptation CSS : il n'inclut PAS le code DSFR lui-même
- [ ] Tester sur les clients cibles : Outlook, Gmail/Apple Mail
- [ ] Valider avec [Mail-Tester](https://www.mail-tester.com/) : lien de désabonnement RGPD présent et fonctionnel, contraste ≥ 4.5:1 (normal) / 3:1 (grands textes)
