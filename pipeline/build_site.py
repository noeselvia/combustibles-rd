"""Arma la carpeta _site/ que publica GitHub Pages.

index.html se escribe sin <!doctype> ni <html> (así también se publica como Artifact de Claude),
así que aquí se le agrega el envoltorio para que el navegador no entre en modo quirks.
También se quita la etiqueta meta que solo usa el Artifact y se agregan el ícono
y la vista previa para compartir el enlace (Open Graph).

Uso: python3 pipeline/build_site.py
"""

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"

if SITE.exists():
    shutil.rmtree(SITE)
(SITE / "data").mkdir(parents=True)

URL = "https://noeselvia.github.io/combustibles-rd/"
DESC = "Precios oficiales de combustibles en República Dominicana: el letrero de la semana, a dónde va cada peso del galón, histórico desde 2010 y calculadora de gasto."
HEAD_EXTRA = f"""<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_DO">
<meta property="og:site_name" content="Combustibles RD">
<meta property="og:title" content="Combustibles RD">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Combustibles RD: precios oficiales del MICM cada semana">
<meta name="twitter:card" content="summary_large_image">"""

page = (ROOT / "index.html").read_text(encoding="utf-8")
lines = [l for l in page.splitlines() if 'name="claude:' not in l]
page = "\n".join(lines)
page = page.replace("</title>", "</title>\n" + HEAD_EXTRA, 1)
(SITE / "index.html").write_text(f'<!doctype html>\n<html lang="es">\n{page}\n</html>\n', encoding="utf-8")
shutil.copy(ROOT / "data" / "fuel.json", SITE / "data" / "fuel.json")
shutil.copytree(ROOT / "assets", SITE / "assets")
(SITE / ".nojekyll").touch()
print(f"Listo: {SITE}")
