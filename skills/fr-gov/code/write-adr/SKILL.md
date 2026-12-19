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

- [ ] Localiser le dossier ADR du repo : `find . -type d \( -iname "adr" -o -iname "adrs" \) -not -path "*/node_modules/*" -not -path "*/.git/*" 2>/dev/null | head -3` ; si aucun n'existe, créer `docs/adr/` à la racine
- [ ] Lire les ADR existantes pour le prochain numéro : format `ADR-NNNN`, 4 chiffres zéro-paddés
- [ ] Statut initial : `Proposed` si la décision est en cours de validation ; `Accepted` si déjà actée et appliquée
- [ ] Style sobre, factuel, FR par défaut (sauf repo en EN) ; pas de markdown lourd dans le corps (pas de tableaux décoratifs) ; une ADR ≠ un runbook — si ça devient un mode d'emploi, déporter dans `docs/runbooks/` ; lier la mémoire / les commits / les issues GitHub associés
- [ ] Rédiger selon le template ci-dessous

## Template

```markdown
# ADR-NNNN — <titre court>

- **Statut** : Proposed | Accepted | Superseded by ADR-XXXX
- **Date** : YYYY-MM-DD
- **Décideurs** : <noms ou équipe>
- **Sujet** : 1 phrase

## Contexte
Le problème ou la situation qui rend une décision nécessaire : contraintes, dette, incident déclencheur. Pas de solution ici.

## Options considérées
### Option A — <nom> : description ; pros / cons (répéter pour B, C… si pertinent)

## Décision
**Option retenue : X** — justification en 3-5 lignes : pourquoi celle-ci, ce qu'on accepte de payer en contrepartie.

## Conséquences
- **Positives** / **Négatives**
- **À surveiller** : signaux qui invalideraient la décision

## Suivi
- [ ] Implémentation : <PR ou issue> ; doc utilisateur mise à jour ; communication équipes concernées
```

---

**Sujet de l'ADR** : $ARGUMENTS

> Si la ligne ci-dessus montre encore un nom de variable, ton agent ne substitue pas les
> arguments : prends-les dans la demande de l'utilisateur.
