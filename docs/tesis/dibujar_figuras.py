#!/usr/bin/env python3
"""Dibuja las figuras del informe: cada docs/tesis/figura-*.html pasa a un PNG con el mismo nombre.

Uso, desde la raíz del repositorio:

    python3 docs/tesis/dibujar_figuras.py            # todas
    python3 docs/tesis/dibujar_figuras.py 4-1 7-1    # solo esas

Necesita Google Chrome. Todas las figuras comparten el estilo de figuras.css; el ancho es fijo (1200 px) y el alto
se mide en una primera pasada, para que el PNG no tenga blanco de sobra. Se exporta al doble de resolución.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ANCHO = 1200
CHROME_MAC = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
MEDIR = "<script>addEventListener('load',()=>document.title='alto='+Math.ceil(document.body.getBoundingClientRect().height))</script>"


def chrome() -> str:
    for c in (CHROME_MAC, shutil.which("google-chrome"), shutil.which("chromium")):
        if c and Path(c).exists():
            return c
    sys.exit("Falta Google Chrome")


def dibujar(html: Path) -> Path:
    exe = chrome()
    comunes = [exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--virtual-time-budget=2000"]
    # 1) medir el alto: una copia con un script que lo escribe en el título
    medir = html.with_name(f".medir-{html.name}")
    medir.write_text(html.read_text(encoding="utf-8").replace("</body>", MEDIR + "</body>"), encoding="utf-8")
    try:
        dom = subprocess.run(comunes + [f"--window-size={ANCHO},4000", "--dump-dom", medir.as_uri()],
                             capture_output=True, text=True, check=True).stdout
    finally:
        medir.unlink()
    alto = int(re.search(r"alto=(\d+)", dom).group(1))
    # 2) captura con el alto exacto
    png = html.with_suffix(".png")
    subprocess.run(comunes + [f"--window-size={ANCHO},{alto}", "--force-device-scale-factor=2",
                              f"--screenshot={png}", html.as_uri()], capture_output=True, check=True)
    return png


def main() -> None:
    pedidas = sys.argv[1:]
    figuras = sorted(AQUI.glob("figura-*.html"))
    if pedidas:
        figuras = [f for f in figuras if any(f.stem == f"figura-{p}" for p in pedidas)]
    for f in figuras:
        print(dibujar(f).relative_to(AQUI.parents[1]))


if __name__ == "__main__":
    main()
