---

name: ship-a-dev-task
description: Proportional workflow, implementation, checks, delivery
version: 0.1.3
license: MIT
platforms: [linux, macos, windows]
author: etalab-ia
metadata:
  hermes:
    tags: [gouv-fr, workflow, plan-mode, task-management, self-improvement, bug-fixing, review-code]
    related_skills: [fr-gov-set-up-project-layout, fr-gov-secure-coding-rules]
---

# Gouv-fr — Workflow de développement

## Quand utiliser

- Organiser une tâche de développement, une correction ou une PR.
- Choisir un processus proportionné à l'enjeu plutôt que le rituel complet.
- Ne pas utiliser pour la revue elle-même : voir `review-code`.

## Checklist

- [ ] Lire les consignes du dépôt et la demande avant de choisir les étapes
- [ ] Correction locale et réversible : inspecter, corriger, vérifier et livrer directement, en respectant le style et les outils existants
- [ ] Changement transversal ou décision d'architecture : formuler un plan court et le suivre ; utiliser le suivi de tâches déjà présent ; créer `tasks/todo.md` seulement si demandé ou utile à une reprise durable
- [ ] Ne pas redemander une validation pour une action déjà autorisée ; demander une précision uniquement si une information indispensable manque
- [ ] Demande d'audit seule : rester en lecture seule — constats, preuves, limites
- [ ] Demande de correction ou de PR : changer dans ce périmètre uniquement
- [ ] Reproduire un bug lorsque possible, corriger sa cause et vérifier le comportement
- [ ] Choisir les tests selon le risque ; éviter les tests qui recopient l'implémentation ou une suite étrangère à la stack
- [ ] Conserver une leçon seulement si elle est réutilisable et si un journal est demandé ou prévu par le dépôt ; éviter un fichier après chaque petite correction
- [ ] Livrer : préserver les modifications préexistantes, travailler sur une branche dédiée
- [ ] Vérifier le changement avec les outils du projet ; mettre à jour la documentation si le comportement change
- [ ] Respecter les conventions de commit et de PR du dépôt ; résumer le résultat, les vérifications et les limites ; ne pas auto-fusionner
