#!/usr/bin/env bash
# Exécuter depuis le projet cible, sans en modifier le contenu.
set -euo pipefail
here=$(cd -- "$(dirname -- "$0")" && pwd)
status=0
bash "$here/validate-branch.sh" "$@" || status=1
bash "$here/check-folders.sh" . || status=1
exit "$status"
