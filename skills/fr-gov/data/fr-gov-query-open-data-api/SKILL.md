---

name: fr-gov-query-open-data-api
description: data.gouv.fr, Tabular CSV, datasets, usage metrics
version: 0.1.1
license: MIT
platforms: [linux, macos, windows]
author: etalab-ia
metadata:
  hermes:
    tags: [data-gouv, open-data, api, dataservices, tabular, metrics, etat, gouv-fr]
    related_skills: [fr-gov-query-public-communication-data, fr-gov-rest-api-conventions, fr-gov-set-up-project-layout]
---
# Gouv-fr — API data.gouv.fr (Main, Metrics, Tabular)

> Source : [`etalab-ia/skills`](https://github.com/etalab-ia/skills) (`fr-gov-query-open-data-api`), adapté au préfixe `gouv-fr-`.

Trois API : **Main** (catalogue), **Metrics** (statistiques d'usage), **Tabular** (filtrage de lignes CSV), plus les **dataservices** (APIs externes décrites sur la plateforme, ex-api.gouv.fr). Consommation d'abord : ne jamais inventer d'IDs — citer les slugs, UUIDs et URLs retournés par les réponses GET.

## Quand utiliser

- Interroger le catalogue, les datasets, les ressources et les organisations de data.gouv.fr.
- Télécharger un fichier, requêter des lignes CSV (Tabular), lire les métriques d'usage.
- Décrire un dataservice (API externe) : MCP `search_dataservices` ou `GET /dataservices/`, puis charger le détail (`machine_documentation_url`, `base_api_url`) avant d'appeler l'API amont.
- Ne pas utiliser pour : données SIG de la communication publique → `fr-gov-query-public-communication-data`.

## Checklist

- [ ] Ne jamais logger ni répercuter `X-API-KEY` ; écritures (POST/PUT/PATCH/DELETE) seulement sur intention explicite de l'utilisateur **et** clé configurée ; clé sous forme `<token>` dans les exemples
- [ ] Erreurs : 401/403 → distinguer clé absente vs permissions insuffisantes ; 404 → revérifier id vs slug puis recherche
- [ ] En cas de divergence avec ce fichier, faire autorité le Swagger live : `https://www.data.gouv.fr/api/1/swagger.json`, `https://metric-api.data.gouv.fr/api/doc`, `https://tabular-api.data.gouv.fr/api/doc`

## Checklist conditionnelle

### Catalogue et ressources

- [ ] Utiliser la production `https://www.data.gouv.fr/api/1/` ; la démo `https://demo.data.gouv.fr/api/1/` uniquement pour des tests — valide : `curl -sf 'https://www.data.gouv.fr/api/1/datasets/?page_size=1' | jq '.total'`
- [ ] Préférer les UUIDs des réponses GET aux slugs (les slugs changent) ; lien stable vers la dernière ressource : `GET /datasets/r/{id}/`
- [ ] Paginer en suivant `next_page` jusqu'à vide ; respecter `X-RateLimit-Remaining` (backoff si faible) ; réponse = `data`, `page`, `page_size`, `total`, `next_page`
- [ ] `GET /datasets/` masque par défaut archived/deleted/private : passer les paramètres explicitement quand il faut une vue complète

### Métriques

- [ ] Metrics : modèles **au pluriel** (`datasets`, `organizations`, `resources`, `site`) ; le singulier renvoie 404 — valide : `curl -sf 'https://metric-api.data.gouv.fr/api/datasets/data/?page_size=1' | jq '.data | length'`

### Données tabulaires

- [ ] Résoudre l'UUID de ressource avant Tabular : `curl -sf 'https://www.data.gouv.fr/api/1/datasets/{id}/' | jq -r '.resources[].id'` — ne jamais inventer `{rid}`
- [ ] Tabular dans l'ordre : `/api/resources/{rid}/` → `/profile/` (types, stats) → `/swagger/` (opérateurs autorisés) → `/data/` (`page_size` max **50**)
- [ ] Agrégations Tabular (`__groupby`, `__sum`, `__count`…) uniquement sur les ressources autorisées : vérifier `GET https://tabular-api.data.gouv.fr/api/aggregation-exceptions/` d'abord ; colonnes JSON : seulement `__isnull`/`__isnotnull`
- [ ] Filtres Tabular : `column__exact`, `__contains`, `__in`, `__less`, `__greater`, `__isnull`… ; tri : `column__sort=asc|desc` ; lecture par colonnes : `columns=col1,col2`

## Checklist optionnelle

- [ ] Conseil producteur (préparation/documentation juridique) : s'appuyer sur les guides officiels (guide qualité, guide juridique) — jamais de conseil juridique automatisé

## Renvois

- [Main API](references/main-api.md) — jeux de données, ressources, recherche, filtres, facettes et schémas.
- [Exemples rapides](references/exemples.md) — requêtes prêtes à copier (curl, python).
