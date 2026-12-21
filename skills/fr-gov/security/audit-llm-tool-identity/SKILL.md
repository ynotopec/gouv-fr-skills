---

name: audit-llm-tool-identity
description: SSO subject propagation, per-user vault, session isolation
version: 1.0.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, audit, openwebui, sso, keycloak, mcp, llm]
    related_skills: [audit-repo-safety, redteam-llm-prompt-injection, fr-gov-secure-coding-rules]
---
# Gouv-fr — Audit d'identité des outils LLM (SSO et sessions)

Audit ou conception d'outils per-user derrière une passerelle LLM (OpenWebUI via MCP, tool server OpenAPI, LibreChat, proxy maison). Une seule question : l'identité de l'utilisateur arrive-t-elle de façon fiable (le `sub` Keycloak, pas un e-mail auto-déclaré) jusqu'au tool ET jusqu'au coffre-fort de credentials, sans mélange de sessions entre comptes ?

## Quand utiliser

- Auditer ou concevoir des outils per-user derrière OpenWebUI ou une autre passerelle LLM/MCP.
- Vérifier que l'identité SSO (`sub` Keycloak) arrive de façon fiable jusqu'au tool et au coffre-fort, sans mélange de sessions.
- Ne pas utiliser pour : durcissement repo (`harden-repo-before-pentest`), red-team LLM (`redteam-llm-prompt-injection`).

## Modes d'exécution (lire les arguments AVANT toute action)

- **`--audit` (DÉFAUT)** : lecture seule stricte. Inspection du code + config déployée (manifests k8s, config persistée OWUI, env), tableau de findings (✅/⚠️/❌ + preuve : `fichier:ligne`, valeur de config, log), verdict, puis plan de remédiation via le mode plan. Rien n'est modifié sans validation.
- **`--design`** : rendre l'architecture de référence, un squelette et une checklist go-live, sans rien déployer.
- Le reste des arguments = chemin du repo / nom du déploiement à examiner ; sinon courant.

## Checklist

Règle d'or : continuité du `sub` Keycloak de bout en bout (passerelle → tool/service d'auth → coffre). L'e-mail n'est qu'un fallback. L'identité forwardée doit être **prouvée** (JWT signé validé contre le secret partagé ou le JWKS, ou surface derrière proxy OIDC), jamais déclarée (`?user=`, champ de formulaire, header non vérifié). Une seule identité partagée : les 3 maillons sur le même realm, calés sur le même `sub`. On ne forward l'identité qu'aux services internes de confiance, jamais aux tool servers tiers.

- [ ] La passerelle transmet l'identité au tool : headers custom par connexion (recommandé, ex. `X-OpenWebUI-User-Email: {{USER_EMAIL}}`, `{{USER_ID}}`) ou JWT signé (`FORWARD_USER_INFO_HEADER_JWT` + secret) validé par le tool
- [ ] Le flag global `ENABLE_FORWARD_USER_INFO_HEADERS=true` évité ou justifié : il injecte `X-OpenWebUI-User-*` vers **tous** les tool servers, y compris externes (fuite d'identité)
- [ ] Le tool ne lit jamais un header de confiance non injecté (symptôme classique : « pas connecté », `None` affiché)
- [ ] Les surfaces d'auth (page de login, service d'auth public) sont derrière OIDC (oauth2-proxy, `nginx auth_request`) ou valident le JWT forwardé
- [ ] Le coffre est interrogé par `sub` : `GET /api/v1/vault/{slug}/user/{sub}` avec `X-Client-Id`/`X-Client-Secret` (clé = friendly_slug, pas le client_id) ; si pont `by-email`, l'e-mail vient d'une identité prouvée et coincide entre comptes coffre et passerelle — sinon planifier la bascule vers le lookup par `sub`
- [ ] Gestion explicite du coffre : non configuré (404 → lien de config), verrouillé (423), refusé (creds invalides) ; TOTP → code à usage unique live (jamais la graine) ; aucun secret utilisateur persisté côté tool
- [ ] Visibilité des tool servers via `config.access_grants` (PAS `access_control`) : `[]`/None = privé (admin seul) ; public = grant `read` sur `*`
- [ ] Config OWUI persistée en base vérifiée : la valeur en base prime sur la variable d'env `TOOL_SERVER_CONNECTIONS` ; connexion MCP avec `"type": "mcp"` (défaut `openapi` tente `/openapi.json`)
- [ ] Enrôlement du tool dans le coffre respectant le schéma de variables existant (lire avant d'écrire — d'autres utilisateurs ont peut-être déjà saisie leurs creds) ; auto-enroll souvent désactivé en prod (`MYVAULT_ENROLL_SECRET` vide → 503)
- [ ] Sessions clé par `sub`, purgées à l'expiration et au changement d'identité ; pas de session partagée / process-wide en mode multi-user ; stockage chiffré au repos, clé maître persistée
- [ ] Verdict : identité prouvée et continue jusqu'au coffre, sans mélange ; plan de remédiation ordonné : (a) forwarder une identité prouvée, (b) authentifier les surfaces d'auth, (c) lookup coffre par `sub`, (d) `access_grants`/visibilité, (e) hygiène de session
