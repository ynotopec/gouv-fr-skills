#!/usr/bin/env python3
"""Chaque skill doit exposer « ## Quand utiliser » et « ## Checklist », avec des items `- [ ]`.

Sans argument : vérifie tous les skills. Avec arguments : vérifie les fichiers passés.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUAND_UTILISER = re.compile(r'^## Quand utiliser\s*$', re.M)
CHECKLIST = re.compile(r'^## Checklist\s*$', re.M)
CHECKBOX = re.compile(r'^- \[ \] ', re.M)
CHECKLIST_TITRES = re.compile(r'^## Checklist.*$', re.M)
TITRES_VALIDES = ('## Checklist', '## Checklist optionnelle')


def relative(path: Path, root: Path) -> str:
    try:
        return str(path.resolve().relative_to(root))
    except ValueError:
        return str(path)


def file_errors(path: Path, root: Path):
    src = path.read_text(encoding='utf-8')
    rel = relative(path, root)
    errs = []
    if not QUAND_UTILISER.search(src):
        errs.append(f'{rel}: section "## Quand utiliser" absente')
    if not CHECKLIST.search(src):
        errs.append(f'{rel}: section "## Checklist" absente')
    for titre in CHECKLIST_TITRES.findall(src):
        if titre.strip() not in TITRES_VALIDES:
            errs.append(f'{rel}: titre de checklist non normal: {titre.strip()}')
    if not CHECKBOX.search(src):
        errs.append(f'{rel}: aucun item "- [ ]"')
    return errs


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv:
        paths = [Path(arg) for arg in argv]
    else:
        paths = sorted((ROOT / 'skills/fr-gov').glob('*/*/SKILL.md'))
        if not paths:
            raise SystemExit('Aucun skill découvert sous skills/fr-gov')
    errs = []
    for path in paths:
        errs.extend(file_errors(path, ROOT))
    if errs:
        raise SystemExit('\n'.join(errs))
    print(f'OK: {len(paths)} skills; sections "Quand utiliser", "Checklist" et items "- [ ]" présents')


if __name__ == '__main__':
    main()