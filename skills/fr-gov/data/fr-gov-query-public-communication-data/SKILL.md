---

name: fr-gov-query-public-communication-data
description: Press releases, ministers, public figures, JSONL schemas
version: 0.1.2
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [data, open-data, sig, json, communication, ref, schema]
    related_skills: [fr-gov-secure-coding-rules, fr-gov-check-web-compliance, fr-gov-query-open-data-api]
---
# Gouv-fr — Données de communication publique (SIG)

Dépôt de référence des schémas et jeux de données ouverts publiés par le Service d'Information du Gouvernement (SIG) sur data.gouv.fr et schema.data.gouv.fr.

## Quand utiliser

- Consommer les données du SIG : communiqués de presse, gouvernements, personnalités publiques, thématiques, missions essentielles.
- Structurer ou publier des données selon les schémas du SIG (les schémas font autorité sur schema.data.gouv.fr).
- Ne pas utiliser pour : données hors communication publique, schémas sans validation SIG.

## Checklist

- [ ] Cloner le dépôt de référence : `git clone https://github.com/GouvernementFR/referentiel-donnees-communication-publique.git`
- [ ] Consulter `CHANGELOG.md` du dépôt avant usage : les données évoluent régulièrement, ne jamais coder en dur une version
- [ ] Utiliser les fichiers documentés : `thematiques/thematiques.json`, `personnalites/personnalites.json`, `gouvernements-et-ministeres/gouvernements-et-ministeres.json` (chaque dataset = fichier de données + `README.md`)
- [ ] Parser `communiques-de-presse/communiques.jsonl` ligne par ligne (une ligne = un objet JSON), jamais le fichier entier comme un seul JSON — valide : `jq -e . communiques-de-presse/communiques.jsonl >/dev/null`
- [ ] Valider chaque fichier de données contre son `schema.json` — valide : `python3 -m jsonschema -i <données> <schema.json>` (ou `check-jsonschema` / `ajv`)
- [ ] Vérifier la cohérence JSONL : nombre de lignes == nombre d'objets parsés — valide : `wc -l < fichier.jsonl` comparé au compteur de parsing
- [ ] Croiser les schémas SIG avec schema.data.gouv.fr avant toute publication