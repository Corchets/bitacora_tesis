#!/usr/bin/env python3
"""Exporta docs/tesis/INFORME.md a PDF (A4) y a Word.

Uso, desde la raíz del repositorio:

    python3 docs/tesis/exportar.py               # versión limpia, sin marcas de edición
    python3 docs/tesis/exportar.py --con-marcas  # deja las marcas, para revisar en equipo

Necesita pandoc y typst (`brew install pandoc typst`). Si está `mmdc` (mermaid-cli),
dibuja las figuras Mermaid; si no, deja un aviso en su lugar.
Escribe en artifacts/, que Git ignora.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
SALIDA = RAIZ / "artifacts"

TITULO = "Detección incremental y explicable de vishing en conversaciones de voz en español"
AUTORES = ["Albarracín, Ignacio", "Antenucci, Mateo", "Grosso, Luciano", "Villalobo, Evaristo"]
SUBTITULO = (
    "Proyecto Final Integrador · Ingeniería en Informática · "
    "Universidad del Norte Santo Tomás de Aquino · Tutor: Ing. Ernesto Rico · 2026"
)

# Tablas alineadas a la izquierda y que pueden partirse entre páginas; cada capítulo, en página nueva.
ESTILO_PDF = """
#show figure: set block(breakable: true)
#show table.cell: set align(left)
#show table.cell: set par(justify: false)
#show table.cell: set text(size: 9.5pt)
#show heading.where(level: 1): it => { pagebreak(weak: true); it }
"""

MARCAS = ("> **Estado: propuesta sin discutir.**", "> **Corregir:**", "> **Falta fuente:**", "> **Nota de edición.**")


def quitar_marcas(texto: str) -> str:
    """Saca los bloques de cita que son marcas de edición, y las notas de las referencias."""
    salida, saltando = [], False
    for linea in texto.split("\n"):
        if linea.startswith(MARCAS):
            saltando = True
        elif saltando and not linea.startswith(">"):
            saltando = False
            if not linea.strip():
                continue
        if not saltando:
            salida.append(linea)
    texto = "\n".join(salida)
    cuerpo, sep, refs = texto.partition("\n# Referencias")
    refs = re.sub(r" \[[\d, ]+\]$", "", refs, flags=re.M)  # capítulos que citan cada entrada
    refs = re.sub(r"^† ", "", refs, flags=re.M)  # entradas con datos incompletos
    return cuerpo + sep + refs


def dibujar_mermaid(texto: str, carpeta: Path) -> str:
    mmdc = shutil.which("mmdc")
    n = 0

    def reemplazo(m: re.Match) -> str:
        nonlocal n
        n += 1
        if not mmdc:
            return "*(Figura sin dibujar: falta mermaid-cli.)*"
        fuente, imagen = carpeta / f"fig{n}.mmd", carpeta / f"fig{n}.png"
        fuente.write_text(m.group(1), encoding="utf-8")
        subprocess.run([mmdc, "-i", str(fuente), "-o", str(imagen), "-s", "3", "-b", "white"], check=True)
        return f"![]({imagen})"

    return re.sub(r"```mermaid\n(.*?)```", reemplazo, texto, flags=re.S)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--con-marcas", action="store_true", help="deja las marcas de edición")
    args = p.parse_args()

    for programa in ("pandoc", "typst"):
        if not shutil.which(programa):
            sys.exit(f"Falta {programa}: brew install pandoc typst")

    texto = (AQUI / "INFORME.md").read_text(encoding="utf-8")
    if not args.con_marcas:
        texto = quitar_marcas(texto)
    # Los enlaces a otros archivos del repositorio no sirven fuera de él: queda solo el texto.
    texto = re.sub(r"\[([^\]]+)\]\((?!https?://|#)[^)]+\)", r"\1", texto)

    SALIDA.mkdir(exist_ok=True)
    nombre = "INFORME-con-marcas" if args.con_marcas else "INFORME"
    with tempfile.TemporaryDirectory() as tmp:
        texto = dibujar_mermaid(texto, Path(tmp))
        fuente = Path(tmp) / "informe.md"
        fuente.write_text(texto, encoding="utf-8")
        comun = [
            "pandoc", str(fuente), "--from", "markdown-yaml_metadata_block", "--toc", "--toc-depth=2",
            "--metadata", f"title={TITULO}", "--metadata", f"subtitle={SUBTITULO}", "--metadata", "lang=es-AR",
            "--metadata", "toc-title=Índice",
        ]
        for autor in AUTORES:
            comun += ["--metadata", f"author={autor}"]
        pdf, docx = SALIDA / f"{nombre}.pdf", SALIDA / f"{nombre}.docx"
        estilo = Path(tmp) / "estilo.typ"
        estilo.write_text(ESTILO_PDF, encoding="utf-8")
        subprocess.run(
            comun + ["--pdf-engine=typst", "-V", "papersize=a4", "-V", "fontsize=11pt", "-V", "margin.x=2.5cm",
                     "-V", "margin.y=2.5cm", "-H", str(estilo), "-o", str(pdf)],
            check=True,
        )
        subprocess.run(comun + ["-o", str(docx)], check=True)
    print(f"Listo: {pdf.relative_to(RAIZ)} y {docx.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
