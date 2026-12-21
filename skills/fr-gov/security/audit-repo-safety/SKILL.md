---

name: audit-repo-safety
description: Unknown repository, auto-execution, secret leak history
version: 1.0.2
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, audit, fr-gov-secure-coding-rules, secrets, gitleaks, ouverture-repo]
    related_skills: [init-repo, fr-gov-secure-coding-rules, harden-repo-before-pentest]
---
# Gouv-fr — Audit de sûreté (ouverture de dépôt)

Avant d'ouvrir/reprendre une base de code : **« est-ce sûr d'ouvrir et de bosser sur ce repo, et l'hygiène anti-fuite est-elle en place ? »** Trois contrôles, puis verdict et plan de remédiation exécutable en mode plan.

## Quand utiliser

- Avant de cloner, ouvrir ou travailler dans une base de code inconnue.
- Vérifier l'ouverture sûre, l'anti-leak en place et l'absence de fuite déjà présente (working tree, historique, messages de commit).
- Lecture seule : rapport et plan. Pour durcir avant un pen-test : `harden-repo-before-pentest`.

## Modes d'exécution (lire les arguments AVANT toute action)

- **`--check` (DÉFAUT)** : lecture seule stricte — aucun fichier écrit, aucune commande modifiant l'état (pas d'install, pas de hook posé, pas de commit). Uniquement des commandes en lecture (`git log`, `git config --get`, `cat`, `grep`, `gitleaks detect`). Ne jamais lancer un script du repo (build, install, `make`, `npm install`) pour « voir » — c'est le risque évalué. Findings + rapport, puis plan de remédiation en mode plan (`ExitPlanMode` ; sinon présenter et attendre validation).
- **`--setup`** : applique uniquement les garde-fous anti-leak **sûrs et réversibles** (config gitleaks/pre-commit, `.gitignore`, hook local), step-by-step avec explications. **Jamais de réécriture d'historique, jamais de rotation de secret, aucun `git push` automatique** — ce sont des décisions humaines préparées et documentées.
- Le reste des arguments = chemin du repo ; sinon courant.

## Checklist

- [ ] Contrôle 1 — Ouverture sûre : hooks actifs (`.git/hooks/*` non-`.sample`, `git config --get core.hooksPath`), config git piégée (`git config --local --list` : alias avec `!`, `core.fsmonitor`, `core.sshCommand`, `filter.*.clean/smudge`, `core.pager`), `.gitattributes` avec filtres `filter=`/`diff=`
- [ ] Contrôle 1 — Auto-exécutions : `.vscode/tasks.json` (`runOn: "folderOpen"`) et `settings.json`, `.devcontainer/` (`postCreateCommand`, `postStartCommand`, `onCreateCommand`, `initializeCommand`), lifecycle npm/pnpm/yarn (`preinstall`/`install`/`postinstall`/`prepare`), `setup.py`, `conftest.py`, `Makefile` par défaut, `.envrc`, Justfile/Taskfile, workflows self-hosted, `.gitmodules` vers des dépôts inattendus, binaires opaques committés — verdict `OUVERTURE SÛRE : OUI/NON` ; si NON : Restricted Mode, neutraliser `core.hooksPath`, lire les scripts avant tout install
- [ ] Contrôle 2 — Anti-leak en place : scanner dispo (`gitleaks`/`trufflehog`), `.gitleaks.toml`, hook secrets (`.pre-commit-config.yaml` avec gitleaks/detect-secrets, ou hook local `.git/hooks/pre-commit`/`pre-push`), `.gitignore` couvrant `.env*`, `*.pem`, `*.key`, `*.p12`, `id_rsa*`, kubeconfig, `*.tfstate`, dumps, `private/`, `.vscode/*.local` — verdict `ANTI-LEAK EN PLACE : OUI/NON`
- [ ] Contrôle 3 — Secrets : `gitleaks detect --no-banner` (historique) et `gitleaks detect --no-git` (working tree), `trufflehog git file://. --only-verified` si présent ; sinon grep heuristique sur working tree + `git log --all -p` (`api[_-]?key`, `secret`, `password`, `token`, `BEGIN .* PRIVATE KEY`, `Bearer `, `AKIA`, `sk-`, `xox[baprs]-`, `ghp_`, `glpat-`, JWT `eyJ`) ; fichiers sensibles ajoutés puis supprimés : `git log --all --diff-filter=A --name-only`
- [ ] Contrôle 3 — Messages/heads de commit : `git log --all --format='%H%n%an %ae%n%s%n%b'` et `git shortlog -sne --all` — secrets dans les messages, IP privées, hostnames internes, noms réels/PII, IDs sensibles, emails qui leakent une identité non voulue
- [ ] Contrôle 3 — Poussé ou non : `git remote -v`, `git log --oneline origin/<branche>..HEAD` ; un secret déjà poussé = exposé → rotation obligatoire puis scrub — verdict `AUCUNE FUITE : OUI/NON`
- [ ] Zéro secret dans le rapport : ne jamais recopier la valeur — noter emplacement (`fichier:ligne`/`commit`), type, recommander rotation + scrub ; rapport sensible dans `private/` (gitignoré) ; sévérité par finding (Critique/Élevé/Moyen/Faible) avec impact concret
- [ ] Verdict global `SAFE-TO-OPEN : OUI/NON` (NON dès qu'un bloquant Critique/Élevé) ; plan de remédiation ordonné Critique → Faible, séparant ✅ actions sûres auto-applicables en `--setup` de 🔐 actions à décision humaine (rotation, `git filter-repo`, `git push --force` : préparées, jamais exécutées)
- [ ] Liste explicite de ce qui n'a PAS été fait et pourquoi (tout ce qui touche l'historique ou les secrets en prod) ; si `SAFE-TO-OPEN : NON` : ne rien exécuter tant que le plan n'est pas validé

---

**Cible / options demandées** : $ARGUMENTS

> Si la ligne ci-dessus montre encore un nom de variable, ton agent ne substitue pas les
> arguments : prends-les dans la demande de l'utilisateur.
