---

name: fr-gov-configure-linting
description: ESLint flat config, Ruff, EditorConfig, typography
version: 0.1.2
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, lint, eslint, ruff, editorconfig, prettier, formatting]
    related_skills: [fr-gov-set-up-project-layout, review-code]
---

# Gouv-fr — Lint & formattage (ESLint, Ruff)

Conventions de lint et formattage pour les projets JavaScript/TypeScript et Python de la Fabrique Numérique.

## Quand utiliser

- Configurer le lint d'un projet neuf ou existant ; résoudre des problèmes de lint ; standardiser le formattage.
- Ne pas utiliser pour : choix de la stack (`fr-gov-choose-tech-stack`), conventions de code (`fr-gov-project-conventions`).

## Checklist

- [ ] JS/TS : ESLint ≥ 9 en flat config (`eslint.config.js`, `.eslintrc` déprécié) avec `@antfu/eslint-config` seul — ESLint remplace Prettier, ne pas installer les deux
- [ ] Règles à surcharger systématiquement : `style/comma-dangle: ['error', 'always-multiline']` ; `no-irregular-whitespace: 'off'` (et `vue/no-irregular-whitespace`) pour les espaces fines insécables du français
- [ ] Scripts : `"lint": "eslint ."`, `"format": "eslint . --fix"` ; VS Code : `source.fixAll.eslint: explicit` à la sauvegarde, `eslint.format.enable: true`, validate javascript/typescript/vue
- [ ] NestJS : `experimentalDecorators` + `emitDecoratorMetadata` dans `tsconfig.json` ; règles ajustées `@typescript-eslint/no-unused-vars: 'warn'`, `no-explicit-any: 'off'`
- [ ] Python : Ruff via `uv add --dev ruff` ; `pyproject.toml` : `line-length = 88`, `target-version = "py312"`, select `E,W,F,I,N,UP,B,C4,SIM`, ignore `E501` (géré par le formatter) ; dans un `ruff.toml` dédié, retirer le préfixe `tool.ruff`
- [ ] `.editorconfig` à la racine : espaces indent 2, LF, UTF-8, pas d'espace en fin de ligne, newline final ; exception `trim_trailing_whitespace = false` pour `*.md`
- [ ] Monorepo : config ESLint au niveau racine du workspace
- [ ] Validation : `pnpm lint` retourne 0 erreur, `pnpm format` n'écrit aucun changement, `uv run ruff check .` retourne 0 erreur (Python)
