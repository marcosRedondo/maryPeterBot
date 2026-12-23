"""Comprueba que los enlaces relativos de los archivos Markdown existen."""
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ENLACE = re.compile(r"\[[^\]]*\]\(([^)\s]+)")

archivos = subprocess.run(
    ["git", "ls-files", "-z", "*.md"], capture_output=True, text=True, check=True
).stdout.split("\0")

rotos = []
for archivo in filter(None, archivos):
    for destino in ENLACE.findall(Path(archivo).read_text(encoding="utf-8")):
        if re.match(r"[a-z][a-z0-9+.-]*:|#", destino, re.I):
            continue  # enlaces externos o a secciones del mismo archivo
        ruta = unquote(destino.split("#")[0])
        if not (Path(archivo).parent / ruta).exists():
            rotos.append(f"{archivo}: {destino}")

print("\n".join(rotos) or "Sin enlaces rotos.")
sys.exit(1 if rotos else 0)
