---

name: fr-gov-audit-app-compliance
description: Application audit, applicable rules, evidence, gaps
version: 0.1.3
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, audit, conformance]
    related_skills: [fr-gov-secure-coding-rules, fr-gov-check-web-compliance, init-repo]
---
# Gouv-fr — Audit de conformité d'une application

Audit en lecture seule par défaut : ne corrige que si la correction est demandée.

## Quand utiliser

- Auditer la conformité d'une application ou d'une PR aux skills fr-gov.
- Vérifier qu'un livrable respecte les règles avant mise en production.
- Évaluer une évolution du skill : comparer sans skill, version précédente et version proposée ([evaluation-efficiency](references/evaluation-efficiency.md)) ; aucun gain revendiqué sans mesures comparables.

## Checklist

- [ ] Inspecter les déclencheurs d'exécution avant de lancer les outils du projet (`audit-repo-safety`) ; ne jamais exécuter un script inconnu pour le découvrir
- [ ] Lire les consignes du dépôt : stack, points d'entrée, déploiement réel, commandes de validation déclarées
- [ ] Définir le périmètre : diff/PR, état courant ou historique ; n'appliquer que les contrôles pertinents
- [ ] Rendre les constats avant toute remédiation ; poursuivre les contrôles indépendants même si l'un échoue ; n'arrêter qu'une exécution dangereuse
- [ ] Secrets : distinguer références, fixtures synthétiques et valeurs réelles ; ne jamais exclure une ligne sur la seule présence de `os.environ` ou `secretKeyRef` ; ne jamais reproduire la valeur d'un secret
- [ ] Historique : scanner seulement si demandé ou nécessaire pour une fuite passée ; ne pas imposer de trailers aux anciens commits
- [ ] SQL : suivre les entrées jusqu'aux requêtes et vérifier la paramétrisation ; une recherche textuelle est un indice, pas une preuve
- [ ] TLS et isolation : suivre la terminaison TLS et le runtime réellement utilisés (proxy, ingress, chart, manifests, Compose) ; ne pas imposer `k8s/app.yaml` ni un UID fixé
- [ ] RGAA / DSFR si interface concernée : `fr-gov-check-web-compliance` et `fr-gov-set-up-design-system` ; un contrôle CSS ne prouve pas la conformité globale
- [ ] Données personnelles : justification, minimisation, conservation, accès, suppression ; ne pas conclure sur le seul nom d'un champ ni la présence d'une route `DELETE`
- [ ] Git : appliquer les conventions du dépôt ; préserver les modifications préexistantes ; ne pas réécrire l'historique pour rendre un audit vert
- [ ] Sécurité OWASP : grille du skill `harden-repo-before-pentest` (`references/owasp-gates.md`), une preuve par porte ; un scanner muet ne prouve pas l'absence de faille
- [ ] Tests : commandes déclarées par le projet et adaptées au changement (pytest, Vitest, Go…) ; outil absent ou exécution bloquée → non évalué
- [ ] Chaque contrôle rendu **conforme**, **écart confirmé**, **non évalué** (preuve ou accès manquant) ou **sans objet** (raison explicite) ; citer fichier/ligne ou commande, impact et correction proposée
- [ ] Ne jamais transformer une absence d'accès en défaut confirmé ni en conformité ; prioriser les risques concrets ; distinguer les préférences de style
- [ ] Si correction demandée : branche dédiée, préserver l'existant, corriger les causes, lancer les tests ciblés puis les contrôles transversaux concernés ; livrer la PR et les limites de vérification ; ne pas modifier d'autres skills sans lien avec la demande

## Renvois

- Grille OWASP : skill `harden-repo-before-pentest`, `references/owasp-gates.md`
- Comparaison d'efficacité : [evaluation-efficiency](references/evaluation-efficiency.md)
