---

name: fr-gov-fill-technical-architecture-doc
description: DAT ministériel, repository evidence, Markdown template
version: 1.0.2
license: MIT
author: ynotopec
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [gouv-fr, homologation, dat, aipd, modele, conformite]
    related_skills: [fr-gov-render-technical-architecture-docx, fr-gov-secure-coding-rules]
---
# Gouv-fr — Homologation (DAT)

La skill embarque le modèle et le prompt de référence dans `dat/` ; les versions du contenu vivent dans `CHANGELOG.md`.

## Quand utiliser

- Préparer un DAT à partir du code et des manifestes du dépôt courant.
- Rassembler les éléments d'homologation avant le rendu du livrable.
- Ne couvre que le DAT : AIPD et dossier complet non pris en charge ; pour le rendu Word, enchaîner sur `fr-gov-render-technical-architecture-docx`.

## Checklist

- [ ] Identifier le type de document depuis les arguments (défaut : DAT) ; si le type n'a pas encore de répertoire dans la skill, le signaler et s'arrêter
- [ ] Lire `CHANGELOG.md` pour connaître la version courante du modèle/prompt et la mentionner dans le document produit
- [ ] Lire le prompt embarqué `dat/PROMPT_coding_assistant_DAT.md` et le suivre intégralement : il fait foi, ne pas le paraphraser ni l'abréger
- [ ] Cible = repo courant (le service à homologuer) ; détecter son nom
- [ ] Sortie `.docx` construite SUR le modèle `dat/MODELE_DAT.docx`, sinon Markdown fidèle à la structure du modèle
- [ ] Écrire la sortie dans `private/` à la racine du repo cible (créer le dossier si besoin, ex. `private/DAT_«service»_v0.1.docx`) ; jamais committée ; `homologation-output/` est déprécié
- [ ] AVANT d'écrire : garantir que le `.gitignore` du repo cible ignore `private/` ; si l'entrée manque, l'ajouter sous `# Sorties locales sensibles (audit, homologation) — ne pas committer`
- [ ] Lecture seule sur le service : aucune branche, aucun push, aucune modification de fichier source
- [ ] Ne jamais inventer : donnée manquante → `[À CONFIRMER]` ; choix de conception ou responsabilité socle/plateforme → `N/A — …` (pas `[À CONFIRMER]`)
- [ ] Aucune valeur réelle dans le document : pas d'IP/port d'écoute réel/hôte/clé/bucket ; désigner par nom de composant ; matrice des flux = port standard du protocole (443/5432/4318…)
- [ ] LLM01 (injection de prompt) APPLICABLE dès que le service transmet du contenu non maîtrisé à un LLM, même sans modèle hébergé (cf. `harden-repo-before-pentest`)
- [ ] Tracer les sources (`# source: helm/values.yaml`) en annexe « Provenance » supprimable

## Renvois

- Prompt de référence : [PROMPT_coding_assistant_DAT.md](dat/PROMPT_coding_assistant_DAT.md) ; modèle Word : `dat/MODELE_DAT.docx`
- Versions du modèle/prompt : `CHANGELOG.md` (format `vMAJEUR.MINEUR`) ; à chaque changement : éditer `dat/…` puis ajouter une entrée

---

**Type de doc + service demandés** : $ARGUMENTS

> Si la ligne ci-dessus montre encore un nom de variable, ton agent ne substitue pas les
> arguments : prends-les dans la demande de l'utilisateur.
