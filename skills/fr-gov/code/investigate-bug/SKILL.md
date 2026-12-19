---

name: investigate-bug
description: Root cause hypotheses, reproduction, fallback plan
version: 1.0.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, bug, debug, investigation, hypotheses]
    related_skills: [ship-a-dev-task, review-code]
---

# Gouv-fr — Investigation de bug

Avant d'écrire **une seule ligne de code**, produire symptôme, hypothèses et plan B.

## Quand utiliser

- Un bug est signalé : régression, comportement inattendu, test rouge, incident.
- Avant de modifier du code « pour corriger » sans cause établie.

## Checklist

- [ ] Symptôme observé : une phrase factuelle, sans interprétation (ce que l'utilisateur a vu, ce que disent les logs)
- [ ] Si le symptôme est ambigu ou second-hand : demander un repro avant d'aller plus loin
- [ ] 2-3 hypothèses de cause racine, numérotées, classées par probabilité décroissante, chacune avec : **mécanisme** (pourquoi ça produirait ce symptôme), **signal de confirmation** (log, query, ligne de code à observer), **probabilité a priori** (élevée / moyenne / faible) et pourquoi
- [ ] Hypothèse choisie pour l'instruction + justification (coût d'instruction × probabilité)
- [ ] Plan B : si l'hypothèse #1 est invalidée, laquelle suivre et comment basculer sans repartir de zéro
- [ ] Vérifier la documentation du projet (ou `tasks/lessons.md`) : ce bug appartient-il à une classe déjà cataloguée ? Si oui, appliquer le pattern documenté avant d'inventer

## Anti-patterns

- Shotgun debugging (tester des fix sans hypothèse)
- Sauter à la solution sans formuler le mécanisme
- Marquer le job `failed` agressivement (cf. mémoire pipeline antipatterns)
- Ack RabbitMQ avant la fin du traitement long

---

**Symptôme à investiguer** : $ARGUMENTS

> Si la ligne ci-dessus montre encore un nom de variable, ton agent ne substitue pas les
> arguments : prends-les dans la demande de l'utilisateur.
