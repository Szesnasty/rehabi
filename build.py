#!/usr/bin/env python3
"""Budowanie strony REH-Abi: minifikuje CSS/JS (esbuild przez npx) i wstawia je
inline do index.html oraz polityka-prywatnosci.html.

Użycie:
  python3 build.py                # tylko inline CSS/JS (nie zmienia indeksowania)
  python3 build.py --staging      # + ustawia stronę na NOINDEX (wersja tymczasowa,
                                   #   np. github.io — Google jej nie zaindeksuje)
  python3 build.py --production    # + ustawia stronę na INDEX (docelowa domena reh-abi.pl)

WAŻNE: wersja tymczasowa na GitHub Pages ma być --staging (noindex), a dopiero
publikacja na własnej domenie reh-abi.pl → --production (index). Dzięki temu
Google nie zaindeksuje adresu github.io i nie osłabi docelowej domeny.

Skrypt jest idempotentny — można go uruchamiać wielokrotnie.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).parent
CSS_SRC = "assets/css/styles.css"
JS_SRC = "assets/js/script.js"
PAGES = ["index.html", "polityka-prywatnosci.html"]

# Tryb indeksowania (opcjonalny): --staging = noindex, --production = index
ROBOTS = {"--staging": "noindex, follow", "--production": "index, follow"}
robots_mode = next((a for a in sys.argv[1:] if a in ROBOTS), None)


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

    # Indeksowanie: tylko na stronie głównej. Polityka prywatności zawsze noindex.
    if robots_mode and page == "index.html":
        html = re.sub(
            r'<meta name="robots" content="[^"]*">',
            f'<meta name="robots" content="{ROBOTS[robots_mode]}">',
            html, count=1,
        )

    p.write_text(html, encoding="utf-8")
    print(f"{page}: css={'OK' if n1 else 'BRAK'} js={'OK' if n2 else 'BRAK'} "
          f"(css {len(css_min)//1024} KB, js {len(js_min)} B)")

robots_now = re.search(r'<meta name="robots" content="([^"]*)">',
                       (ROOT / "index.html").read_text(encoding="utf-8"))
print(f"\nindex.html → robots: {robots_now.group(1) if robots_now else '?'}"
      + (f"  (ustawiono: {robots_mode})" if robots_mode else "  (bez zmian)"))
