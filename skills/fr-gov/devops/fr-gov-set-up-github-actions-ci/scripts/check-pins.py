#!/usr/bin/env python3
"""Contrôle statique, sans exécuter les workflows ni contacter GitHub (PyYAML)."""
import re
import sys
from pathlib import Path

import yaml


def check(path, versions):
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(doc, dict) or not isinstance(doc.get("jobs"), dict) or not doc["jobs"]:
        raise ValueError("jobs absent ou invalide")
    for name, job in doc["jobs"].items():
        if not isinstance(job, dict) or not isinstance(job.get("steps", []), list):
            raise ValueError("job invalide")
        for index, node in enumerate([job, *job.get("steps", [])]):
            if not isinstance(node, dict):
                raise ValueError("étape invalide")
            if "uses" not in node:
                continue
            ref = str(node["uses"])
            if ref.startswith(("./", "docker://")):
                continue
            target, _, version = ref.rpartition("@")
            fabnum = index == 0 and target.lower().startswith("dnum-mi/fabnum-cicd/.github/workflows/")
            if fabnum:
                versions.add(version)
                if re.fullmatch(r"v[0-9]+[.][0-9]+[.][0-9]+", version):
                    continue
            if not target or not re.fullmatch(r"[0-9a-fA-F]{40}", version):
                yield f"{path}: {name} (0 = job, étape {index}) : référence non figée"


def main(root):
    directory = root / ".github/workflows"
    paths = sorted(p for p in directory.glob("*") if p.suffix in (".yaml", ".yml"))
    if not paths:
        sys.exit("Aucun workflow trouvé")
    versions = set()
    errors = []
    for path in paths:
        try:
            errors.extend(check(path, versions))
        except (OSError, ValueError, yaml.YAMLError):
            errors.append(f"{path}: workflow illisible ou invalide")
    if len(versions) > 1:
        errors.append("Révisions fabnum-cicd différentes")
    if errors:
        sys.exit("\n".join(errors))
    print(f"OK : références de {len(paths)} workflows (hors images Docker et actions locales)")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
