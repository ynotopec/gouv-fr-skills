---

name: smoke-test-api
description: Resource listing, media download, async job, credentials
version: 1.2.2
license: MIT
author: ynotopec
platforms: [linux, macos]
metadata:
  hermes:
    tags: [gouv-fr, smoke-test, api, credentials, pipeline]
    related_skills: [fr-gov-set-up-cloud-pi-native-cicd, fr-gov-secure-coding-rules]
---
# Gouv-fr — Smoke-test d'une API

Patron de vérification d'une API en trois contrôles : **liste** des ressources, **média** associé, **job** asynchrone. Le contrat d'API (chemins, paramètre d'identifiant, types de média) est fourni par l'appelant : le skill ne dépend d'aucun projet particulier.

## Quand utiliser

- Vérifier une API déployée : lecture de la liste, d'un média et d'un job asynchrone, avec un credential injecté dans l'environnement.
- À lancer **uniquement sur demande explicite** : le skill émet des appels réseau vers un environnement réel et le test **crée un job** (pas une inspection en lecture seule).

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] Exécution uniquement sur demande explicite, sur l'environnement autorisé ; conscience que le job peut créer un traitement, écrire en stockage et consommer des ressources — respecter la politique de nettoyage du projet, aucune suppression sans autorisation
- [ ] Origine HTTPS résolue dans la configuration du dépôt applicatif et la demande ; si elle reste inconnue, la demander — ne pas déduire un domaine ou un environnement depuis une mémoire non fournie
- [ ] Ressource de test autorisée + échantillon synthétique du format attendu : valide, non vide, ≤ 10 Mio ; ne jamais renommer un fichier d'un format en un autre (un WebM renommé en M4A n'est pas un M4A)
- [ ] Credentials : utiliser ceux déjà injectés dans l'environnement du processus — `SMOKE_TOKEN` en priorité, sinon `INTERNAL_API_TOKEN` (le script forge en mémoire un jeton valable une heure et le réutilise pour les trois appels)
- [ ] Credentials stricts : ne jamais afficher l'environnement, jamais `set -x`, jamais recopier un token dans la commande, la conversation, un journal ou un fichier ; pas de token en argument de processus, aucun credential écrit sur disque — lecture, signature et en-têtes restent dans le processus Python ; aucune génération manuelle requise
- [ ] Si aucun credential n'est injecté : le script s'arrête **avant tout appel réseau** — faire configurer l'injection par le mécanisme de secrets de l'environnement, sans demander à l'utilisateur de coller la valeur dans la conversation
- [ ] Exécution : `python3 "$SKILL_DIR/scripts/run_smoke.py" --base <https-origin> --item-id <id-ressource-de-test> --audio-file <echantillon>` — bibliothèque standard uniquement, aucune installation ; les valeurs sont des exemples à remplacer, jamais exécutées telles quelles
- [ ] Contrat d'API adapté aux options essentielles de `run_smoke.py` : `--list-path`, `--item-path`, `--job-path` (chemins), `--id-param`, `--media-type`, `--job-field`, `--operation` (défaut `upload`, à adapter au contrat du service), `--audio-suffix` / `--audio-content-type` ; détail complet : `python3 "$SKILL_DIR/scripts/run_smoke.py" --help`
- [ ] Chemins valides : chaque chemin commence par un unique `/`, sans origine externe, fragment, antislash ou caractère de contrôle ; paramètres de query autorisés ; tous les endpoints validés avant lecture des credentials ou appel réseau et restent sur l'origine HTTPS de `--base`
- [ ] Critères de succès : liste → HTTP 200 et tableau JSON non vide ; média → HTTP 200 et Content-Type conforme à `--media-type` ; job → multipart, HTTP 202 et champ `--job-field` présent
- [ ] Verdict : code 0 = trois contrôles passent ; code 1 = échec ou contrôle non évalué (liste vide interrompt la suite) — rapporter statut et informations manquantes, sans secret ni corps brut ; le script n'affiche que les statuts, ne suit aucune redirection, maintient la vérification TLS
- [ ] Limite assumée : ce test ne mesure pas la qualité du traitement et ne valide pas un déploiement à lui seul ; vérifier le contrat d'authentification du projet avant la première exécution réelle
- [ ] Test du skill après modification : `python3 -m unittest discover -s tests -v` (credentials synthétiques, transport simulé)

---

**Env cible** : $ARGUMENTS

Si l'agent ne substitue pas les arguments, les prendre dans la demande.