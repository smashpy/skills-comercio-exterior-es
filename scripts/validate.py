#!/usr/bin/env python3
"""Valida que cada skill tenga SKILL.md con 'name' y 'description' correctos."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent / "skills"
errors = []
dirs = sorted(p for p in root.iterdir() if p.is_dir())
if not dirs:
    errors.append("No hay skills en skills/")
for d in dirs:
    f = d / "SKILL.md"
    if not f.exists():
        errors.append(f"{d.name}: falta SKILL.md")
        continue
    m = re.match(r"^---\n(.*?)\n---\n", f.read_text(encoding="utf-8"), re.S)
    if not m:
        errors.append(f"{d.name}: falta el bloque de metadatos")
        continue
    meta = dict(
        line.split(":", 1) for line in m.group(1).splitlines() if ":" in line
    )
    name = meta.get("name", "").strip()
    desc = meta.get("description", "").strip()
    if name != d.name:
        errors.append(f"{d.name}: 'name' debe ser '{d.name}' (es '{name}')")
    if not desc:
        errors.append(f"{d.name}: falta 'description'")
    elif len(desc) > 1024:
        errors.append(f"{d.name}: 'description' supera 1024 caracteres")
if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(dirs)} skills válidos")
