#!/usr/bin/env python3
"""Budowanie strony REH-Abi: minifikuje CSS/JS (esbuild przez npx) i wstawia je
inline do index.html oraz polityka-prywatnosci.html.

Po edycji assets/css/styles.css lub assets/js/script.js uruchom:  python3 build.py
Skrypt jest idempotentny — można go uruchamiać wielokrotnie.
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).parent
CSS_SRC = "assets/css/styles.css"
JS_SRC = "assets/js/script.js"
PAGES = ["index.html", "polityka-prywatnosci.html"]


def minify(path: str) -> str:
    out = subprocess.run(
        ["npx", "--yes", "esbuild", str(ROOT / path), "--minify"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    return out


css_min = minify(CSS_SRC)
# Ścieżki fontów: względem pliku CSS (../fonts/) -> względem dokumentu HTML
css_min = css_min.replace('url("../fonts/', 'url("assets/fonts/')
css_min = css_min.replace("url(../fonts/", "url(assets/fonts/")
js_min = minify(JS_SRC)

style_tag = f'<style data-source="{CSS_SRC}">{css_min}</style>'
script_tag = f'<script data-source="{JS_SRC}">{js_min}</script>'

for page in PAGES:
    p = ROOT / page
    html = p.read_text(encoding="utf-8")

    html, n1 = re.subn(
        rf'<link rel="stylesheet" href="{re.escape(CSS_SRC)}">'
        rf'|<style data-source="{re.escape(CSS_SRC)}">.*?</style>',
        style_tag.replace("\\", "\\\\"), html, count=1, flags=re.S,
    )
    html, n2 = re.subn(
        rf'<script src="{re.escape(JS_SRC)}" defer></script>'
        rf'|<script data-source="{re.escape(JS_SRC)}">.*?</script>',
        script_tag.replace("\\", "\\\\"), html, count=1, flags=re.S,
    )
    p.write_text(html, encoding="utf-8")
    print(f"{page}: css={'OK' if n1 else 'BRAK'} js={'OK' if n2 else 'BRAK'} "
          f"(css {len(css_min)//1024} KB, js {len(js_min)} B)")
