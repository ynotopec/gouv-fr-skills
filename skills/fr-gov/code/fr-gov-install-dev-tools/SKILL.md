---

name: fr-gov-install-dev-tools
description: Git, Docker, pnpm, proto, uv, environment diagnostics
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos]
metadata:
  hermes:
    tags: [gouv-fr, dev-tools, git, docker, pnpm, proto, vscode, github-cli, uv, shell]
    related_skills: [fr-gov-choose-tech-stack, fr-gov-containerize-app-for-k8s, fr-gov-project-conventions]
---

# Gouv-fr — Outils de développement

Installation, configuration et diagnostic des outils de développement utilisés dans les projets Fabrique Numérique : Git, Docker, pnpm, proto, VS Code, GitHub CLI, uv.

## Quand utiliser

- Configurer ou dépanner son environnement de développement ; installer les outils requis ; automatiser la vérification de l'environnement ; gérer les workflows Git (branches, commits, PRs).
- Ne pas utiliser pour : nommage (`fr-gov-project-conventions`), workspaces (`fr-gov-set-up-pnpm-monorepo`).

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] Diagnostic : `bash "$SKILL_DIR/scripts/check-environment.sh"` (rapport en lecture seule) ou `--fix` (inclut les commandes d'installation) — vérifie tous les outils requis et optionnels
- [ ] proto : `.prototools` à la racine pour le switching automatique ; `proto install node@24`, `proto install python@3.12` ; les versions proto priment sur les installations système
- [ ] pnpm : `pnpm store path` pour la clé de cache CI (jamais de chemin codé en dur) ; workspaces : `fr-gov-set-up-pnpm-monorepo`
- [ ] uv (Python) : `uv init`, `uv add <pkg>`, `uv add --dev ruff pytest httpx`, `uv run pytest` ; fichiers `pyproject.toml` (metadata) + `uv.lock` (deps verrouillées)
- [ ] GitHub CLI : `gh auth login`, PRs via `gh pr create/list/checkout/review`
- [ ] Branches avec ticket : `feat/description#123`, pas `feat/description` ; branche par défaut `main`, jamais `master` ; kebab-case uniforme, pas de mélange avec camelCase
- [ ] Pour GitHub Actions, appliquer `fr-gov-set-up-github-actions-ci`.
- [ ] Docker : `usermod -aG docker` exige une reconnexion (le groupe ne s'applique pas aux sessions existantes) ; WSL2 lent → augmenter la mémoire dans `.wslconfig` ; développeurs Windows : WSL obligatoire, pas de dev natif Windows
- [ ] `.turbo/` jamais commité (cache local) ; `fonts-noto` installé pour le rendu Unicode dans les terminaux

## Renvois

- Nommage des fichiers, dossiers et variables : skill `fr-gov-project-conventions` (§ Naming) — non dupliqué ici.
- `.gitignore`, secrets, premier commit : skill `init-repo`.
- Installation détaillée par outil : [machine](references/installation-machine.md), [git](references/git.md), [docker](references/docker.md), [vscode](references/vscode.md).
