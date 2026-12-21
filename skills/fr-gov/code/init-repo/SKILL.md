---

name: init-repo
description: New repository, gitignore, local secret blocking
version: 1.0.1
license: MIT
author: ynotopec
platforms: [linux, macos]
metadata:
  hermes:
    tags: [gouv-fr, git, repo, gitignore, gitleaks, initialisation]
    related_skills: [audit-repo-safety, fr-gov-secure-coding-rules, ship-a-dev-task]
---

# Gouv-fr — Initialisation de dépôt

Met en place, sur un répertoire **vide ou quasi vide**, les fondations qu'on
regrette toujours de ne pas avoir posées avant le premier commit : git, un
`.gitignore` durci, un `private/` gitignoré, une arborescence lisible, et un
**garde anti-secret local qui BLOQUE le commit** (pas seulement un
avertissement). Pendant de la skill `audit-repo-safety` (qui *vérifie* un repo
existant) : ici on *crée* les bonnes conditions dès le départ.

## Quand utiliser

- Au tout début d'un nouveau dépôt, avant d'écrire du code ou de committer.
- Reprendre un répertoire vide qui doit devenir un projet propre.

## Checklist

- [ ] Ne jamais écraser un fichier existant (`.gitignore`, `README.md`, `.pre-commit-config.yaml`) : **fusionner** les lignes manquantes
- [ ] Refuser d'opérer si des secrets non protégés (`.env`, clés) existent déjà dans le working tree : les couvrir par le `.gitignore` avant tout
- [ ] Détecter le type de projet (`package.json`, `pyproject.toml`, `go.mod`…) pour adapter les ignores ; sinon « générique »
- [ ] `git init` si `.git` absent ; brancher sur `main`
- [ ] `.gitignore` durci couvrant au minimum : `private/` ; `.env`, `.env.*` (sauf `!.env.example`) ; `*.secret`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `id_rsa*`, `id_ed25519*`, `*.kubeconfig`, `kubeconfig*`, `*.tfstate*`, `secrets/`, `*.bak-*` ; OS/éditeurs (`.DS_Store`, `.idea/`, `.vscode/*.local`, `*.swp`) ; et selon le type : `node_modules/`, `.next/`, `dist/`, `build/`, `__pycache__/`, `.venv/`, `coverage/`, `*.tsbuildinfo`, `.turbo/`
- [ ] Créer `private/` avec `private/.gitkeep` ou un court `README.md` (« sorties sensibles, hors git ») — valide : `git check-ignore private/`
- [ ] Structure par défaut (seulement les dossiers pertinents du type) : `README.md` avec une section « Structure du dépôt » (une ligne par dossier de 1er niveau), `src/`, `tests/`, `docs/`, `private/`
- [ ] Anti-leak LOCAL bloquant : `.pre-commit-config.yaml` avec `repo: https://github.com/gitleaks/gitleaks`, `rev: v8.30.1`, hook `id: gitleaks` ; installer avec `pre-commit install` (si absent : `pipx install pre-commit` ou `brew install pre-commit`)
- [ ] Utiliser le binaire / hook pre-commit, pas l'action GitHub : `gitleaks/gitleaks-action@v2` exige une licence payante pour les organisations ; le hook est gratuit, local et bloquant (code ≠ 0 dès qu'un secret est détecté → commit refusé)
- [ ] Le hook bloque réellement — valide : `pre-commit run gitleaks --all-files` doit passer (vert) sur un repo propre
- [ ] Premier commit sain : `git status` ne stage **aucun** secret ni `private/…` ; committer `chore: init repo (gitignore + private/ + anti-leak gitleaks)` — valide : `git check-ignore private/ .env`
- [ ] Rapport : lister ce qui a été créé/fusionné, confirmer que `private/` est ignoré et que le hook gitleaks bloque, lister les fichiers sensibles préexistants désormais couverts

---

**Cible / type** : $ARGUMENTS

> Si la ligne ci-dessus montre encore un nom de variable, ton agent ne substitue pas les
> arguments : prends-les dans la demande de l'utilisateur.
