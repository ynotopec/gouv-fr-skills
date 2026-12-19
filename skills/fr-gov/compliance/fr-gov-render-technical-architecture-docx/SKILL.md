---

name: fr-gov-render-technical-architecture-docx
description: DAT ministériel, ministerial Word template, typography
version: 1.0.2
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, homologation, dat, docx, modele, rendu]
    related_skills: [fr-gov-fill-technical-architecture-doc, fr-gov-build-design-system-emails]
---
# Gouv-fr — Homologation (DAT) — rendu .docx

Transforme un contenu d'homologation Markdown en `.docx` ministériel sur le modèle officiel `MODELE_DAT.docx` (skill sœur `fr-gov-fill-technical-architecture-doc`, qui produit le contenu). ne fait que le rendu, ne réécrit pas le contenu.

## Quand utiliser

- Après `fr-gov-fill-technical-architecture-doc` (ou tout contenu Markdown respectant la structure du modèle), pour produire le livrable Word du dossier d'homologation.
- Générique : réutilisable par tous les agents et tous les services.

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] `python-docx` installé (`pip install python-docx`) ; si absent de l'environnement courant, l'installer dans un venv jetable
- [ ] Modèle : défaut `../fr-gov-fill-technical-architecture-doc/dat/MODELE_DAT.docx` ; surchargeable via `--model`
- [ ] Entrée : Markdown fidèle à la structure du modèle — `## ` → Heading 1, `### ` → Heading 2, `#### ` → Heading 3 ; le titre `#` et le bloc de méta sont ignorés, sauf la table « Suivi des mises à jour » (4 colonnes : Version, Date, Auteurs, Commentaire) qui peuple la page de garde
- [ ] Rédiger pour la lisibilité : paragraphes séparés par une ligne vide, énumérations en listes `-`, emphase en italique plutôt qu'en gras
- [ ] Sortie dans `private/` à la racine du repo cible (créer le dossier si besoin) et garantir qu'il est ignoré dans `.gitignore` sous `# Sorties locales sensibles (audit, homologation) — ne pas committer` ; `homologation-output/` est déprécié
- [ ] Exécuter le rendu : `python "$SKILL_DIR/render_docx.py" --input private/DAT_«service»_v0.1.md --output private/DAT_«service»_v0.1.docx --service "<nom>" --version "v0.1" --date "<date>"`
- [ ] Typographie française (Imprimerie nationale) appliquée à toute la prose, idempotent et 100 % locale ; on ne convertit qu'une espace déjà présente, jamais ajoutée ; code inline, blocs de code, source mermaid, URLs et e-mails exclus ; en conflit FR/EN le français gagne ; `U+202F` affiché en « tofu » → basculer `THIN_NBSP_FALLBACK = True`
- [ ] Vérifier visuellement la pagination une fois le document ouvert dans Word/LibreOffice
- [ ] Encadrés bleus « ◆ » de référence socle non réinjectés : le Markdown doit déjà porter le texte de socle

## Checklist conditionnelle

- [ ] Diagrammes ```` ```mermaid ```` : rendu 100 % local (`mermaid-cli` + Chrome local, `PUPPETEER_EXECUTABLE_PATH`) — jamais de service externe (`mermaid.ink` banni : un DAT ne doit pas exfiltrer son architecture) ; outillage absent ou `--no-mermaid` → repli sans perte en chasse fixe ; en environnement sandboxé, rediriger le cache npm via `--npm-cache <dossier>`
- [ ] Si le moteur est modifié : `python -m unittest discover -s "$SKILL_DIR/tests"`.

## Checklist optionnelle

- [ ] Modèle personnalisé : `--model <chemin>`.
- [ ] Logo de garde : `assets/logo_minint_2020.png` vendorisé dans la skill, jamais téléchargé au rendu ; absent → rendu sans logo ; options `--logo <chemin>`, `--no-logo`
- [ ] TOC : se met à jour à l'ouverture dans Word ; dans LibreOffice Outils ▸ Actualiser ▸ Tout (ou F9) ; `--toc-bake` peu fiable en headless — ne pas compter dessus

## Renvois

- Contenu et garde-fous (ne jamais inventer, aucune valeur réelle, `[À CONFIRMER]` / `N/A`) : `fr-gov-fill-technical-architecture-doc` ; modèle local : `../fr-gov-fill-technical-architecture-doc/dat/`
- Versions du rendu : `CHANGELOG.md` (format `vMAJEUR.MINEUR`)
