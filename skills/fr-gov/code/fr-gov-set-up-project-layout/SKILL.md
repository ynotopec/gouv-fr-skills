---

name: fr-gov-set-up-project-layout
description: Project layout, agent integration, environment variables
version: 0.3.1
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, project, structure, layout, open-code, opencode, mcp, environment]
    related_skills: [fr-gov-secure-coding-rules, fr-gov-check-web-compliance, ship-a-dev-task, init-repo]
---

# Gouv-fr — Structure de projet

Layout de dépôt, intégration d'un agent de code et variables d'environnement.
Skill autonome : il ne dépend d'aucun CLI interne ni d'une plateforme
d'exécution particulière. Les exemples nomment OpenCode (le plus répandu dans
la Fabrique), mais chaque agent a son équivalent (`config.yaml` pour Hermes,
`.claude/` pour Claude Code, `.agents/skills` pour le Starter Kit) : remplacer
le nom du fichier de configuration, pas la structure.

## Quand utiliser

- Poser le layout d'un dépôt et son intégration à un agent de code.
- Documenter les variables d'environnement attendues par le projet.
- Ne pas utiliser pour initialiser le dépôt lui-même : voir `init-repo`.

## Checklist

- [ ] Fichiers racine : `AGENTS.md` (règles projet + architecture), `BACKLOG.md` (tickets, epics → tasks), `TESTS.md` (scénarios de validation), `FEEDBACK.md` (retours utilisateurs)
- [ ] `src/` structuré : `components/` (DSFR), `pages/`, `services/` (API calls, services métier), `styles/`
- [ ] Permissions de l'agent déclarées explicitement dans sa config projet ; ne jamais élargir `write` par défaut
- [ ] Connecteurs MCP opt-in seulement : `data-gouv`, `context7`, `playwright`, `chrome-devtools`
- [ ] Si l'agent accepte une liste explicite de skills par projet (`skills.txt`, réglage `skills`) : n'y mettre que les skills nécessaires
- [ ] Toute zone générée automatiquement dans `AGENTS.md` délimitée par des marqueurs explicites, pour être réécrite sans casser le reste
- [ ] Variables d'environnement : `AGENT_PROVIDER_URL` (endpoint du modèle), `AGENT_MODEL` (identifiant), `AGENT_SKILLS_FILE` (défaut `.agents/skills.txt`), `AGENT_CONFIG` (selon l'agent)
- [ ] Jamais de valeur de secret dans ces variables : utiliser le mécanisme de secrets de l'environnement (voir `fr-gov-secure-coding-rules`)

## Renvois

- DSFR : skill `fr-gov-set-up-design-system`
- Docs agents : `opencode.ai/docs/fr`, `hermes-agent.nousresearch.com/docs` ; Skills of the State : `github.com/etalab-ia/skills`
