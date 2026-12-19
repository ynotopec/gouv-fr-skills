---

name: write-adr
description: Architecture decisions, alternatives, trade-offs
version: 1.0.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, write-adr, architecture, decision, documentation]
    related_skills: [fr-gov-set-up-project-layout, ship-a-dev-task]
---

# Gouv-fr — ADR (Architecture Decision Record)

## Quand utiliser

- Une décision d'architecture est prise et doit être tracée : choix de backend, de base de données, refonte, breaking change, arbitrage entre options.
- Un successeur doit comprendre *pourquoi* le code est ainsi, pas seulement comment.
- Ne pas utiliser pour un changelog ni une note de version : ici on consigne une décision et ses alternatives écartées.

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] Localiser le dossier ADR du repo : `find . -type d \( -iname "adr" -o -iname "adrs" \) -not -path "*/node_modules/*" -not -path "*/.git/*" 2>/dev/null | head -3` ; si aucun n'existe, créer `docs/adr/` à la racine
- [ ] Proposer le numéro suivant : `python3 "$SKILL_DIR/scripts/next-adr.py" docs/adr` (adapter le dossier). Vérifier les collisions avant écriture.
- [ ] Statut initial : `Proposed` si la décision est en cours de validation ; `Accepted` si déjà actée et appliquée
- [ ] Style sobre, factuel, FR par défaut (sauf repo en EN) ; pas de markdown lourd dans le corps (pas de tableaux décoratifs) ; une ADR ≠ un runbook — si ça devient un mode d'emploi, déporter dans `docs/runbooks/` ; lier la mémoire / les commits / les issues GitHub associés
- [ ] Rédiger selon le [modèle ADR](references/template.md).

---

**Sujet de l'ADR** : $ARGUMENTS

> Si la ligne ci-dessus montre encore un nom de variable, ton agent ne substitue pas les
> arguments : prends-les dans la demande de l'utilisateur.
