---

name: fr-gov-create-helm-chart
description: CPiN values, Kyverno rules, MIOM labels, Vault secrets
version: 0.2.1
license: MIT
author: ynotopec
platforms: [linux, macos]
metadata:
  hermes:
    tags: [gouv-fr, helm, kubernetes, openshift, kyverno, vault, cloud-pi-native]
    related_skills: [fr-gov-deploy-to-cloud-pi-native, fr-gov-containerize-app-for-k8s, fr-gov-set-up-cloud-pi-native-cicd]
---
# Gouv-fr — Chart Helm (Cloud Pi Native)

Chart qui passe les contraintes OpenShift et les politiques Kyverno de CPiN : squelette → surcharge CPiN → vérification.

## Quand utiliser

- Créer ou adapter un chart Helm destiné à Cloud Pi Native.
- Passer les contraintes OpenShift et les politiques Kyverno (securityContext, UID, labels MIOM, secrets Vault).
- Ne pas utiliser pour le déploiement GitOps lui-même : `fr-gov-deploy-to-cloud-pi-native`.

## Checklist

- [ ] Depuis le projet cible, définir `SKILL_DIR` comme le chemin absolu du dossier de ce skill (celui qui contient `SKILL.md`).
- [ ] Copier le `template/` de `this-is-tobi/helm-charts` (squelette à copier et renommer, pas une dépendance ; les charts publiés par tobi peuvent être déclarés en `dependencies`)
- [ ] Renommage complet : `chartname` et `servicename` partout, y compris `NOTES.txt`, `values.schema.json`, `test-values*.yaml`, `README.md` et le dossier `templates/servicename/` — sinon `nil pointer evaluating interface {}.deploymentType`
- [ ] Composant supplémentaire : copier le dossier de templates **et** le bloc de values, puis ajouter `include "helper.component.validate"` dans `templates/validation.yaml` ; `enabled: false` du parent ne désactive pas les sous-charts (ils ont leur propre `enabled`)
- [ ] `runAsUser`, `runAsGroup`, `fsGroup` (pod et conteneur) à `null` — `{}` ou l'omission ne suffisent pas (les défauts sont fusionnés) ; garder `runAsNonRoot`, `drop: [ALL]`, `readOnlyRootFilesystem` ; ajouter `seccompProfile: {type: RuntimeDefault}`
- [ ] Image : registre Harbor du projet, tag versionné ou digest (`digest` prime sur `tag`), jamais `latest` ; image groupe-root (`chown -R <uid>:0` dans le Dockerfile) car l'UID est aléatoire
- [ ] `commonLabels` : `app`, `env`, `tier` (exigés par Kyverno) + MIOM `criticality`, `component`
- [ ] `imagePullSecrets: [{name: registry-pull-secret}]` (créé par la console) ; Service en `ClusterIP`, pas de NodePort — ne pas utiliser `service.nodePort` du template
- [ ] `requests` et `limits` CPU+mémoire sur tous les conteneurs ; la somme des `limits` compte pour le quota du namespace, dépendances comprises ; QoS Guaranteed conseillé
- [ ] Au moins une probe par conteneur, sur le chemin réel (les défauts du template pointent `/`)
- [ ] FS en lecture seule : `emptyDir` pour `/tmp` et autres chemins inscriptibles ; override d'une liste (`volumes`, `imagePullSecrets`) = remplacement : réécrire les entrées à garder
- [ ] Secrets jamais dans `values.yaml` ni en ConfigMap : `VaultStaticSecret` via `extraObjects` ([vault-secret.yaml](references/vault-secret.yaml), `vaultAuthRef: vault-auth`)
- [ ] Dépendances (postgres, redis, CNPG) : `alias` + `condition: <alias>.enabled` ; `HELM_REPOS`/`chart-repos` pour celles en HTTP ; registres publics autorisés : docker.io, registry.redhat.io, quay.io, ghcr.io ; hostname Harbor exact à déclarer dans `CPIN_ALLOWED_REGISTRIES` (liste séparée par des virgules)
- [ ] Un fichier par environnement : `values-<env>.yaml` (la console remplace `<env>` par le nom de l'environnement)
- [ ] `helm lint .` passe avant toute autre modification ; README régénéré (helm-docs) : `lint-helm` échoue si le README diffère du rendu
- [ ] Vérification : `helm template <release> . -f values-cpin.yaml -f values-<env>.yaml | uv run --with pyyaml "$SKILL_DIR/scripts/check-cpin-rules.py"` — sortie 0. Règles en **audit en dev/preprod, bloquantes en prod** : rendu propre ici sans garantie absolue
- [ ] Auto-tests du vérificateur : `python3 -m unittest discover -s tests` (credentials synthétiques)
- [ ] `version` (chart) ≠ `appVersion` : ne pas bumper à la main — `update-helm-chart` (`RUN_MODE: local`) le fait au release ; publication OCI via `release-helm-local` ; tag qui bouge à chaque livraison (tag inchangé = aucun diff ArgoCD = pas de redéploiement)
- [ ] Noms de ressources courts, suffixe par type (`-svc`, `-dep`, `-sts`, `-cm`, `-cj`, `-pvc`), environnement en préfixe — trop longs, ils bloquent le déploiement sur OpenShift

## Renvois

- Valeurs CPiN testées : [values-cpin.yaml](references/values-cpin.yaml)
- Bump et publication du chart : `fr-gov-write-digital-factory-workflows` ; environnements, ArgoCD, quotas : `fr-gov-deploy-to-cloud-pi-native`