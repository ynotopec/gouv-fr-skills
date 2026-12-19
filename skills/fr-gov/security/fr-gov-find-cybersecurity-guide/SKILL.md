---

name: fr-gov-find-cybersecurity-guide
description: ANSSI publications, topic search, source citations
version: 0.1.1
license: MIT
platforms: [linux, macos, windows]
author: etalab-ia
metadata:
  hermes:
    tags: [anssi, fr-gov-secure-coding-rules, guides, catalogue, etat, gouv-fr, conformite, homologation]
    related_skills: [fr-gov-secure-coding-rules, harden-repo-before-pentest, fr-gov-fill-technical-architecture-doc, audit-repo-safety]
---
# Gouv-fr — Guides ANSSI (catalogue et consultation)

> Source : [`etalab-ia/skills`](https://github.com/etalab-ia/skills) (`anssi-guides`), adapté localement. Cette skill **localise et cite** les guides ANSSI ; elle ne pré-digère pas. Le référentiel de règles applicables au développement est `fr-gov-secure-coding-rules` (règles générales, **sans** les valeurs chiffrées ANSSI ; pour des valeurs réglementaires exactes, s'appuyer sur la skill upstream `securite-developpement` ou consulter le guide via le workflow ci-dessous).

## Quand utiliser

- Trouver le guide ANSSI qui couvre un sujet, puis le citer comme source.
- Sujets hors développement : réseau, pare-feu, Active Directory, Wi-Fi, virtualisation, gestion de crise, EBIOS, cryptographie post-quantique.
- Ne pas utiliser pour : les règles de développement chiffrées (valeurs ANSSI exactes) → skill upstream `securite-developpement`.

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] Interroger l'API canonique `https://messervices.cyber.gouv.fr/api/guides` ; retenir `.langue == "FR"` + les identifiants anglais sans équivalent français de [`scripts/included-english-guide-ids.json`](scripts/included-english-guide-ids.json) ; chercher mots-clés et synonymes du sujet dans `nom`, `description`, `thematique`, `collections`, `besoins` (ex. « SSO » → OpenID Connect) ; `collections`/`besoins` permettent de restreindre par public ou objectif (`ETRE_SENSIBILISE`, `REAGIR`, `SECURISER`, `SE_FORMER`)
- [ ] Utiliser [`references/catalogue.md`](references/catalogue.md) comme instantané hors ligne uniquement (date de scan en tête), jamais comme source plus fraîche que l'API ; le regénérer et le valider avec `bash "$SKILL_DIR/scripts/generate-catalogue.sh"`
- [ ] Question relevant du code → aiguiller vers `fr-gov-secure-coding-rules` (ou la skill upstream pour les valeurs exactes) ; ne pas refaire le travail de digestion règle par règle depuis les PDF
- [ ] Présenter les guides pertinents : titre exact (`nom`), `dateMiseAJour`, collections, besoins, thématique, URL de la fiche (`https://messervices.cyber.gouv.fr/guides/<id>`) ; si plusieurs, du plus récent au plus ancien, en signalant les recouvrements (ex. TLS 2020 et Transition post-quantique de TLS 1.3 2026)
- [ ] Consulter le contenu si demandé : vue d'ensemble → champ `description` de l'API (HTML à convertir en texte avant citation) ; question précise → URLs exactes de `documents[].url`, télécharger les PDF, `pdftotext -layout guide.pdf guide.txt`, aller à la liste récapitulative des recommandations (souvent en fin de document) ; ne jamais reconstruire une URL de document ni parser la page HTML de la fiche
- [ ] Toujours citer : nom du guide, version si connue, identifiant de recommandation (`R12`, `M5`…) quand le guide en a ; ne jamais attribuer à l'ANSSI une recommandation absente du texte consulté
- [ ] Signaler la fraîcheur : distinguer `dateMiseAJour` (métadonnée de la fiche) de la version imprimée dans le document et de sa référence ANSSI-PA/PG (à vérifier dans le PDF)
- [ ] Vigilance époques : certains sujets ont plusieurs guides d'époques très différentes (DDoS : 2015 et 2024 ; Active Directory : 2014, 2022, 2023-24) — toujours vérifier la date avant de citer ; une même page vitrine peut recouvrir plusieurs documents (« Mécanismes cryptographiques » : 2021 et 2026) ; les « Essentiels »/« Fondamentaux » sont des fiches de sensibilisation de 1-2 pages, pas des guides prescriptifs — le dire en les citant