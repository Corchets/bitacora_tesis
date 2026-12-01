#!/usr/bin/env python3
"""Exporta docs/tesis/INFORME.md a PDF (A4) y a Word.

Uso, desde la raíz del repositorio:

    python3 docs/tesis/exportar.py               # versión limpia, sin marcas de edición
    python3 docs/tesis/exportar.py --con-marcas  # deja las marcas, para revisar en equipo; copia el PDF a docs/tesis/

Necesita pandoc y typst (`brew install pandoc typst`). Si está `mmdc` (mermaid-cli),
dibuja las figuras Mermaid; si no, deja un aviso en su lugar.
Escribe en artifacts/, que Git ignora. Con --con-marcas copia además el PDF a docs/tesis/INFORME-con-marcas.pdf,
que sí va en Git: es la versión que lee el equipo.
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

# Tablas alineadas a la izquierda y que pueden partirse entre páginas; cada capítulo, en página nueva.
ESTILO_PDF = """
#show figure: set block(breakable: true)
#show table.cell: set align(left)
#show table.cell: set par(justify: false)
#show table.cell: set text(size: 9.5pt)
#show outline: set text(size: 10.5pt)
#show outline: it => { pagebreak(weak: true); it }
#show heading.where(level: 1): it => { pagebreak(weak: true); it }
#show figure.where(kind: "figura"): it => align(left, it.body)
#show figure.where(kind: "tabla"): it => align(left, it.body)
"""

# Encabezado y pie de página del formato UNSTA, en todas las páginas menos la carátula. Encabezado: el nombre
# abreviado del proyecto a la izquierda y el logo de la UNSTA a la derecha. Pie: «Proyecto Final Integrador», el año y
# el número de página.
NOMBRE_ABREVIADO = "Detección local e incremental de vishing"
ENCABEZADO_PDF = """
#set page(
  header: context {
    if counter(page).get().first() > 1 {
      set text(size: 9pt, fill: luma(90))
      grid(columns: (1fr, auto), align: (left + horizon, right + horizon),
        [NOMBRE], image("LOGO", height: 0.9cm))
      v(-0.2cm)
      line(length: 100%, stroke: 0.4pt + luma(170))
    }
  },
  footer: context {
    if counter(page).get().first() > 1 {
      set text(size: 9pt, fill: luma(90))
      line(length: 100%, stroke: 0.4pt + luma(170))
      v(-0.1cm)
      grid(columns: (1fr, 1fr, 1fr), align: (left, center, right),
        [Proyecto Final Integrador], [2026], counter(page).display())
    }
  },
)
"""

# El índice general va después del resumen y del abstract, junto con los de figuras y tablas.
INDICE_PDF = "```{=typst}\n#outline(title: [Índice general], depth: 2)\n```\n\n"
INDICE_WORD = """```{=openxml}
<w:p><w:pPr><w:pStyle w:val="TOCHeading"/></w:pPr><w:r><w:t>Índice general</w:t></w:r></w:p>
<w:p><w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r><w:r><w:instrText xml:space="preserve">TOC \\o "1-2" \\h \\z \\u</w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>Actualizá el índice (clic derecho, Actualizar campo).</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>
```

"""
MARCA_INDICES = "## Índice de figuras"

AZUL_UNSTA = "#1f4e9c"


def caratula_pdf(texto: str) -> str:
    """Reemplaza el bloque YAML del comienzo por una carátula diseñada en typst, solo para el PDF.

    Los datos salen del YAML de INFORME.md: el título, las líneas del subtítulo y los autores. El Word sigue usando la
    carátula de pandoc."""
    m = re.match(r"---\n(.*?)\n---\n", texto, flags=re.S)
    if not m:
        return texto
    yaml = m.group(1)
    titulo = re.search(r"^title: (.+)$", yaml, flags=re.M).group(1).strip()
    autores = re.findall(r"^  - (.+)$", yaml, flags=re.M)
    lineas = [l.strip().rstrip("\\").strip() for l in re.search(r"^subtitle: \|\n(.*?)(?=^\S)", yaml,
                                                                    flags=re.M | re.S).group(1).splitlines()]
    lineas = [l for l in lineas if l and not l.startswith("![")]
    institucion = [l for l in lineas if not re.match(r"(Proyecto Final Integrador|Tutor|\d{4}$)", l)]
    tutor = next((l.split("·", 1)[1].strip() for l in lineas if l.startswith("Tutor")), "")
    anio = next((l for l in lineas if re.fullmatch(r"\d{4}", l)), "")
    esc = lambda s: re.sub(r"([#*_$@<>\\\[\]`])", r"\\\1", s)
    inst = " \\\n".join(esc(l) for l in institucion)
    nombres = ", ".join(f"[{esc(a)}]" for a in autores)
    caratula = f"""```{{=typst}}
#page(margin: (x: 2.5cm, y: 2.2cm), header: none, footer: none)[
  #set align(center)
  #set par(justify: false)
  #image("{AQUI / 'logo-unsta.png'}", width: 6.2cm)
  #v(0.5cm)
  #text(size: 11pt, fill: luma(60))[{inst}]
  #v(1fr)
  #line(length: 35%, stroke: 1.2pt + rgb("{AZUL_UNSTA}"))
  #v(0.5cm)
  #text(size: 10pt, tracking: 0.25em, weight: "bold", fill: rgb("{AZUL_UNSTA}"))[PROYECTO FINAL INTEGRADOR]
  #v(0.7cm)
  #block(width: 80%)[#text(size: 22pt, weight: "bold", hyphenate: false)[{esc(titulo)}]]
  #v(0.7cm)
  #line(length: 35%, stroke: 1.2pt + rgb("{AZUL_UNSTA}"))
  #v(1fr)
  #text(size: 9pt, tracking: 0.15em, fill: luma(90))[AUTORES]
  #v(0.25cm)
  #grid(columns: (auto, auto), column-gutter: 1.6cm, row-gutter: 0.35cm, align: center,
    ..({nombres},).map(n => text(size: 12pt, n)))
  #v(0.9cm)
  #text(size: 9pt, tracking: 0.15em, fill: luma(90))[TUTOR]
  #v(0.25cm)
  #text(size: 12pt)[{esc(tutor)}]
  #v(1fr)
  #text(size: 11pt, fill: luma(60))[{esc(anio)}]
]
```

"""
    return caratula + texto[m.end():]

SALTO_PAGINA_WORD = '<w:p><w:r><w:br w:type="page"/></w:r></w:p>'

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


def rotulos_pegados(texto: str) -> str:
    """En el PDF, el rótulo APA (número y título) queda pegado a la figura o tabla que sigue: sin esto, typst puede
    dejarlo solo al pie de una página."""
    def escapar(s: str) -> str:
        return re.sub(r"([#*_$@<>\\\[\]`])", r"\\\1", s)

    def reemplazo(m: re.Match) -> str:
        # El rótulo va dentro de una figura invisible, solo para que el índice de figuras o de tablas lo encuentre
        # con su página, igual que el índice general encuentra los títulos.
        numero, titulo = escapar(m.group(2)), escapar(" ".join(m.group(3).split()))
        tipo = "figura" if m.group(1) == "Figura" else "tabla"
        return (f"```{{=typst}}\n#figure(kind: \"{tipo}\", supplement: none, numbering: none, "
                f"caption: [{m.group(1)} {numero}. {titulo}])[#block(sticky: true, breakable: false)"
                f"[*{m.group(1)} {numero}* \\\n#emph[{titulo}]]]\n```\n")

    return re.sub(r"^\*\*(Figura|Tabla) (\d+\.\d+)\*\*\n\n\*([^*]+?)\*\n", reemplazo, texto, flags=re.M)


def indices_pdf(texto: str) -> str:
    """En el PDF, los índices de figuras y de tablas los arma typst, con puntos y página, igual que el índice general.
    En INFORME.md y en el Word quedan como listas de enlaces."""
    for titulo, tipo in (("Índice de figuras", "figura"), ("Índice de tablas", "tabla")):
        texto, n = re.subn(rf"^## {titulo} \{{[^}}]*\}}\n\n(?:- .*\n)+",
                           f"```{{=typst}}\n#outline(title: [{titulo}], target: figure.where(kind: \"{tipo}\"))\n```\n",
                           texto, flags=re.M)
        if n != 1:
            sys.exit(f"No encuentro la lista «{titulo}» en el informe.")
    return texto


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
    texto = re.sub(r"(?<!!)\[([^\]]+)\]\((?!https?://|#)[^)]+\)", r"\1", texto)
    # Cada capítulo ya empieza en página nueva: la línea horizontal que lo antecede en el .md quedaba sola en una página.
    texto = re.sub(r"\n---\n+(?=# )", "\n\n", texto)

    SALIDA.mkdir(exist_ok=True)
    nombre = "INFORME-con-marcas" if args.con_marcas else "INFORME"
    with tempfile.TemporaryDirectory() as tmp:
        texto = dibujar_mermaid(texto, Path(tmp))
        fuente = Path(tmp) / "informe.md"
        if texto.count(MARCA_INDICES) != 1:
            sys.exit(f"No encuentro «{MARCA_INDICES}» en el informe: ahí va el índice general.")
        fuente.write_text(
            caratula_pdf(indices_pdf(rotulos_pegados(texto.replace(MARCA_INDICES, INDICE_PDF + MARCA_INDICES)))),
            encoding="utf-8")
        fuente_word = Path(tmp) / "informe-word.md"
        fuente_word.write_text(texto.replace(MARCA_INDICES, INDICE_WORD + MARCA_INDICES), encoding="utf-8")
        comun = [
            "pandoc", str(fuente), "--from", "markdown+gfm_auto_identifiers",
            "--resource-path", str(AQUI), "--metadata", "lang=es-AR",
        ]
        pdf, docx = SALIDA / f"{nombre}.pdf", SALIDA / f"{nombre}.docx"
        estilo = Path(tmp) / "estilo.typ"
        encabezado = ENCABEZADO_PDF.replace("NOMBRE", NOMBRE_ABREVIADO).replace("LOGO", str(AQUI / "logo-unsta.png"))
        estilo.write_text(ESTILO_PDF + encabezado, encoding="utf-8")
        subprocess.run(
            comun + ["--pdf-engine=typst", "--pdf-engine-opt=--root=/", "-V", "papersize=a4", "-V", "fontsize=11pt",
                     "-V", "margin.x=2.5cm", "-V", "margin.y=2.5cm", "-H", str(estilo), "-o", str(pdf)],
            check=True,
        )
        salto = Path(tmp) / "salto.xml"
        salto.write_text(SALTO_PAGINA_WORD, encoding="utf-8")
        comun[1] = str(fuente_word)
        subprocess.run(comun + ["-B", str(salto), "-o", str(docx)], check=True)
    if args.con_marcas:
        shutil.copyfile(pdf, AQUI / pdf.name)
        print(f"Copiado a {(AQUI / pdf.name).relative_to(RAIZ)}: subilo en el mismo PR que el cambio del informe.")
    print(f"Listo: {pdf.relative_to(RAIZ)} y {docx.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
