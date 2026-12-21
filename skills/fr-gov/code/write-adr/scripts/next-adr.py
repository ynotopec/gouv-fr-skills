#!/usr/bin/env python3
"""Proposer le prochain numéro sans créer de fichier ni réserver le numéro."""
import re
import sys
from pathlib import Path

folder = Path(sys.argv[1] if len(sys.argv) == 2 else ".")
numbers = []
if len(sys.argv) != 2 or not folder.is_dir():
    sys.exit("Usage : next-adr.py <dossier ADR existant>")
for path in folder.iterdir():
    if path.suffix.lower() != ".md":
        continue
    if path.stem.lower() in {"readme", "index", "template"}:
        continue
    match = re.match(r"(?:ADR-)?([0-9]{4})(?![0-9])", path.stem, re.I)
    if not match:
        sys.exit("Nommage non standard : vérifier manuellement")
    numbers.append(int(match[1]))
if len(numbers) != len(set(numbers)) or 9999 in numbers:
    sys.exit("Doublon ou série épuisée : vérifier manuellement")
print(f"ADR-{max(numbers, default=0)+1:04d}")
