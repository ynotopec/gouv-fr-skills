---

name: review-code
description: PR review, technical debt, evidence, verdict
version: 1.2.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, quality, code-review, ia, dette-technique, lint, tests, standards]
    related_skills: [fr-gov-configure-linting, fr-gov-project-conventions, fr-gov-set-up-project-layout]
---

# Gouv-fr — Qualité de code et revue

## Quand utiliser

- Revoir une PR ou du code existant, mesurer la dette, guider une correction.
- Produire un verdict argumenté plutôt qu'une liste d'impressions.
- Ne pas utiliser pour corriger un bug dont la cause est inconnue : commencer par `investigate-bug`.

## Choisir le mode

| Demande | Référence à charger |
|---|---|
| Revoir une PR, un diff ou du code | [revue.md](references/revue.md) : recevabilité, fond, statut, verdict |
| Mesurer ou réduire la dette | [rituel.md](references/rituel.md) : métriques et comparaisons reproductibles |
| Produire du code sans convention existante | [standards.md](references/standards.md) : repères de style et tests |

Charger uniquement les références utiles au mode choisi. La revue ne déclenche
pas automatiquement une passe de dette ou une réécriture stylistique.

## Checklist

- [ ] Respecter les consignes et la stack du dépôt ; proportionner les contrôles au risque
- [ ] Distinguer conforme, écart confirmé, non évalué et sans objet, avec preuves précises ; une absence d'accès ne prouve ni défaut ni conformité
- [ ] Rendre le compte rendu dans la langue de l'utilisateur ; ne pas bloquer une contribution sur une préférence de style ou un seuil de longueur seul
- [ ] Conserver le balayage critique même si la contribution n'est pas révisable ; ne pas accepter avec un contrôle indispensable non évalué

## Checklist conditionnelle

- [ ] Inspection seule : rester en lecture seule (aucun téléchargement, installation, journal, correction ou commit) ; diriger les caches hors du dépôt si possible ; relever l'état initial/final
- [ ] Correction ou PR demandée : changements limités à ce périmètre ; préserver les modifications préexistantes ; ne pas redemander un accord déjà donné ; créer un journal seulement si demandé ou prévu par le dépôt
- [ ] Livraison (uniquement si demandée) : branche dédiée ; PR révisable avec intention, propriétaire humain, preuves de comportement et limites de vérification ; conventions du dépôt ou [pr-template.md](references/pr-template.md) ; tracer l'assistance IA sans jamais inventer un identifiant de modèle non exposé ; ne pas auto-fusionner

## Renvois

- Revue exhaustive : [checklist.md](references/checklist.md)
- Suivi demandé ou existant : [hygiene-log-format.md](references/hygiene-log-format.md)
- Valider une évolution du skill : [evaluation-scenarios.md](references/evaluation-scenarios.md)
- Origine historique et maintenance autonome : [UPSTREAM.md](UPSTREAM.md)
