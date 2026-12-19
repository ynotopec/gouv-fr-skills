#!/usr/bin/env python3
"""Chaque skill doit exposer « ## Quand utiliser » et « ## Checklist », avec des items `- [ ]`.

Sans argument : vérifie tous les skills. Avec arguments : vérifie les fichiers passés.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TITLES = ("Quand utiliser", "Checklist", "Checklist conditionnelle", "Checklist optionnelle")


def prose(src):
    """Ignore le frontmatter et les blocs délimités, y compris les exemples imbriqués."""
    lines = src.splitlines()
    if lines and lines[0] == "---" and "---" in lines[1:]:
        lines = lines[lines.index("---", 1) + 1:]
    fence = None
    for line in lines:
        if fence:
            if fence.fullmatch(line):
                fence = None
        elif match := re.match(r"^ {0,3}(`{3,}|~{3,})", line):
            marker = match[1]
            fence = re.compile(r" {0,3}" + marker[0] + "{%d,}" % len(marker) + r"\s*")
        else:
            yield line


def relative(path: Path, root: Path) -> str:
    try:
        return str(path.resolve().relative_to(root))
    except ValueError:
        return str(path)


def file_errors(path: Path, root: Path):
    src = path.read_text(encoding='utf-8')
    rel = relative(path, root)
    errs = []
    sections = {}
    current = None
    for line in prose(src):
        if match := re.match(r"^ {0,3}(#{1,2})\s+(.+)", line):
            current = None
            title = match[2].strip()
            if match[1] == "##" and title in TITLES:
                if title in sections:
                    errs.append(f"{rel}: section répétée : {title}")
                current = title
                sections[title] = False
            elif title.lower().startswith("checklist"):
                errs.append(f"{rel}: titre de checklist non conforme : {title}")
        elif current and current != TITLES[0] and re.match(r"^- \[ \] +\S", line):
            sections[current] = True
    for title in TITLES[:2]:
        if title not in sections:
            errs.append(f"{rel}: section absente : {title}")
    for title in TITLES[1:]:
        if title in sections and not sections[title]:
            errs.append(f"{rel}: aucun item dans {title}")
    if list(sections) != [title for title in TITLES if title in sections]:
        errs.append(f"{rel}: ordre attendu : {', '.join(TITLES)}")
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