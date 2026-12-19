---

name: detect-stale-service-names
description: Rename regressions, manifests, old-to-new mapping
version: 1.1.2
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, rebranding, regression, detect-stale-service-names, nomenclature]
    related_skills: [init-repo, fr-gov-set-up-cloud-pi-native-cicd]
---

# Gouv-fr — Noms de services (anti-régression)

Après un renommage de services, détecter la régression des anciens noms dans le
code, les manifestes ou la documentation, à partir d'une table de correspondance
fournie par le projet.

## Quand utiliser

- Après un renommage : vérifier que les anciens noms ne réapparaissent pas dans le code, les manifestes ou la documentation.
- En anti-régression dans une CI, à partir d'une table de correspondance fournie.
- Ne pas utiliser comme audit général : voir `review-code`.

## Checklist

- [ ] Obtenir la table de correspondance du projet (`ancien: nouveau`, une entrée par ligne — ex. `reference_services_naming.yaml` ou une section d'ADR de renommage) ; sans elle, la demander : le scan n'aurait aucune référence
- [ ] Extraire les anciens noms : `awk -F': ' '!/^#/ && NF==2 {print $1}' <table> | sort -u > /tmp/anciens-noms.txt`
- [ ] Scanner k8s, code, docs, scripts : `rg -n --type-add 'k8s:*.{yaml,yml}' --type-add 'cfg:*.{env,ini,toml,json}' -t k8s -t cfg -t py -t js -t ts -t md -t sh -f /tmp/anciens-noms.txt .`
- [ ] Si seul le diff courant compte : `git diff --name-only origin/main...HEAD | xargs rg -f /tmp/anciens-noms.txt 2>/dev/null`
- [ ] Traiter comme faux positifs légitimes : anciennes ADRs / commits / changelog (historique), `docs/migration-*.md` (nomment l'ancien pour montrer la bascule), logs / dashboards archivés
- [ ] Annoter une occurrence légitime `<!-- legacy-name -->` ou la déplacer dans un fichier `*-legacy.md` pour l'exclure plus tard
- [ ] Lister chaque occurrence active : fichier + ligne + ancien nom
- [ ] Proposer la substitution (Edit ou sed) en confirmant chaque cas : un nom peut apparaître dans un commentaire historique légitime
- [ ] Re-scanner après remplacement : confirmer 0 occurrence active
