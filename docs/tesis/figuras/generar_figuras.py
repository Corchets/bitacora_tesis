#!/usr/bin/env python3
"""Genera los gráficos del informe con un estilo común, a partir de las salidas de las corridas.

Uso, desde la raíz del repositorio:

    .venv/bin/python docs/tesis/figuras/generar_figuras.py            # todas
    .venv/bin/python docs/tesis/figuras/generar_figuras.py fig_8_2    # una sola

Necesita matplotlib (ver requirements.txt de esta carpeta). Escribe un PNG por figura en esta carpeta.

Reglas del estilo (ver el §1 del esqueleto del informe):

- cada figura es una función `fig_<capítulo>_<número>` que lee sus datos de la corrida que los produjo;
- PNG a 300 ppp, del ancho del texto en A4 (16 cm);
- el mismo estilo que los diagramas (docs/tesis/figuras.css): tipografía sin serifa, la misma paleta y toda la letra
  en 8 pt o más impresa;
- rótulos en español y coma decimal;
- sin título dentro de la imagen: el número, el título y la nota van en el texto del informe, en APA 7;
- se lee también en escala de grises: cada serie tiene además trama, marcador o trazo distinto, y la configuración
  adoptada va siempre con el naranja de acento (`ACENTO`), el mismo del detector en los diagramas.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter, MultipleLocator  # noqa: E402

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
SLM = RAIZ / "experiments" / "slm-directo"
CORRIDAS = SLM / "corridas"

ANCHO_CM = 16.0
# Paleta de docs/tesis/figuras.css: el relleno es el de las cajas, un poco más intenso para que una barra se vea, y
# el borde es el mismo. El naranja marca la configuración adoptada, como el detector en los diagramas.
ACENTO = "#c4782f"
ACENTO_RELLENO = "#f5d9b8"
AZUL = "#5f77a3"
AZUL_RELLENO = "#c9d6ee"
VERDE = "#5f9a6e"
GRIS_OSCURO = "#2b2b2b"
GRIS_TEXTO = "#4a4a4a"
GRIS_MEDIO = "#8c8c8c"
GRIS_CLARO = "#e3e3e3"
GRIS_BORDE = "#9a9a9a"


def estilo() -> None:
    """Estilo común de todos los gráficos del informe."""
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "Liberation Sans", "DejaVu Sans"],
        "font.size": 9,
        "axes.titlesize": 9,
        "axes.titleweight": "bold",
        "axes.labelsize": 9,
        "axes.labelcolor": GRIS_TEXTO,
        "legend.fontsize": 8.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "xtick.color": GRIS_TEXTO,
        "ytick.color": GRIS_TEXTO,
        "text.color": GRIS_OSCURO,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": GRIS_TEXTO,
        "axes.linewidth": 0.6,
        "axes.grid": True,
        "grid.color": "#ececec",
        "grid.linewidth": 0.5,
        "axes.axisbelow": True,
        "legend.frameon": False,
        "hatch.linewidth": 0.6,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.03,
        "figure.dpi": 100,
    })


def coma(valor: float, decimales: int = 1) -> str:
    """Número con coma decimal, sin ceros de más."""
    texto = f"{valor:.{decimales}f}".rstrip("0").rstrip(".") if decimales else f"{valor:.0f}"
    return texto.replace(".", ",")


def formato_coma(decimales: int = 1) -> FuncFormatter:
    return FuncFormatter(lambda x, _pos: coma(x, decimales))


def formato_porcentaje() -> FuncFormatter:
    return FuncFormatter(lambda x, _pos: f"{x:.0f} %")


def figura(alto_cm: float):
    return plt.figure(figsize=(ANCHO_CM / 2.54, alto_cm / 2.54))


def guardar(fig, nombre: str) -> Path:
    destino = AQUI / f"{nombre}.png"
    fig.savefig(destino)
    plt.close(fig)
    return destino


# ---------------------------------------------------------------------------------------------------------------
# Figura 8.1. Escalera de Qwen 3.5: estafas avisadas y falsas alarmas según el tamaño del modelo.
# Fuente: actualizaciones.csv de cada corrida, analizadas con resumen.py (la misma cuenta que su resumen.md).
# ---------------------------------------------------------------------------------------------------------------

ESCALERA_53 = [  # 53 conversaciones cortas, prompt original, GPU en Windows (2026-10-14)
    ("0,8", "2026-10-14_173532_demo-qwen3.5-0.8b"),
    ("2", "2026-10-14_172930_demo-qwen3.5-2b"),
    ("4", "2026-10-14_174602_demo-qwen3.5-4b"),
]
ESCALERA_CV2 = [  # 97 conversaciones del corpus ampliado, prompt original
    ("0,8", "2026-10-23_153722_linux-0.8b-v1v2-nb32"),
    ("2", "2026-10-21_201039_m1-2b-v1v2-nb32"),
    ("4", "2026-10-23_144554_linux-4b-v1v2-cv2-nb32"),
    ("9", "2026-10-23_115920_linux-9b-v1v2-cv2-nb32"),
]


def _metricas_corrida(carpeta: str, prompt: str = "tarea", prefijo: str | None = None) -> dict:
    sys.path.insert(0, str(SLM))
    import resumen  # noqa: PLC0415  (módulo de experiments/slm-directo)

    manifiesto, filas = resumen.leer_corrida(CORRIDAS / carpeta)
    analisis = resumen.analizar(manifiesto, filas)
    (config,) = [c for c in analisis if c.split("|")[2] == prompt]
    casos = analisis[config]
    if prefijo:
        casos = {k: v for k, v in casos.items() if k.startswith(prefijo)}
    return resumen.metricas(casos)


def _panel_escalera(ax, serie: list[tuple[str, str]], prefijo: str | None, titulo: str) -> None:
    ancho, separacion = 0.3, 0.22  # un poco de aire entre las barras para que no se pisen los rótulos
    for i, (tamano, carpeta) in enumerate(serie):
        m = _metricas_corrida(carpeta, prefijo=prefijo)
        estafas = 100 * m["vishing_con_aviso"] / m["vishing"]
        fa = 100 * m["falsas_alarmas"] / m["legitimas"]
        ax.bar(i - separacion, estafas, ancho, color=AZUL_RELLENO, edgecolor=AZUL, linewidth=0.8,
               label="Estafas avisadas" if i == 0 else None)
        ax.bar(i + separacion, fa, ancho, color=GRIS_CLARO, edgecolor=GRIS_BORDE, linewidth=0.8, hatch="////",
               label="Falsas alarmas" if i == 0 else None)
        ax.text(i - separacion, estafas + 1.5, f"{m['vishing_con_aviso']}/{m['vishing']}", ha="center", fontsize=8)
        ax.text(i + separacion, fa + 1.5, f"{m['falsas_alarmas']}/{m['legitimas']}", ha="center", fontsize=8)
    ax.set_xticks(range(len(serie)), [t for t, _ in serie])
    ax.set_ylim(0, 110)
    ax.yaxis.set_major_locator(MultipleLocator(25))
    ax.yaxis.set_major_formatter(formato_porcentaje())
    ax.grid(axis="x", visible=False)
    ax.set_title(titulo, loc="left")


def fig_8_1() -> Path:
    fig = figura(7.0)
    izq, der = fig.subplots(1, 2, sharey=True, gridspec_kw={"width_ratios": [3, 4]})
    _panel_escalera(izq, ESCALERA_53, None, "a) 53 conversaciones cortas")
    _panel_escalera(der, ESCALERA_CV2, "CV2-", "b) 97 conversaciones del corpus ampliado")
    izq.set_ylabel("Proporción de conversaciones")
    fig.supxlabel("Tamaño del modelo (miles de millones de parámetros)", fontsize=9, y=0.1)
    fig.legend(*izq.get_legend_handles_labels(), loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(w_pad=1.5, rect=(0, 0.09, 1, 1))
    return guardar(fig, "fig-8-1-escalera-qwen")


# ---------------------------------------------------------------------------------------------------------------
# Figura 8.2. Estafas avisadas, avisos a tiempo y falsas alarmas según el umbral de aviso.
# Fuente: curva.csv de la etapa en que se fijó el umbral (prompt de intención, salida cortada, 140 de desarrollo),
# consultando solo en las líneas de quien llama.
# ---------------------------------------------------------------------------------------------------------------

CURVA = CORRIDAS / "2026-11-09_pedido-critico-etapa-3" / "curva.csv"
SERIE_CURVA = "base: C de la etapa 2, cortado tras el riesgo"
UMBRAL_ADOPTADO = 0.3


def fig_8_2() -> Path:
    with CURVA.open(encoding="utf-8", newline="") as f:
        filas = [r for r in csv.DictReader(f) if r["serie"] == SERIE_CURVA and r["lectura"] == "OTRA"]
    filas.sort(key=lambda r: float(r["umbral"]))
    umbral = [float(r["umbral"]) for r in filas]
    estafas = [100 * int(r["estafas"]) / int(r["n_estafas"]) for r in filas]
    a_tiempo = [100 * (int(r["antes"]) + int(r["en"])) / int(r["n_con_pedido"]) for r in filas]
    fa = [100 * int(r["fa"]) / int(r["n_legitimas"]) for r in filas]

    fig = figura(6.5)
    ax = fig.subplots()
    ax.axvline(UMBRAL_ADOPTADO, color=ACENTO, linewidth=1.6, zorder=1)
    ax.text(UMBRAL_ADOPTADO + 0.015, 103, f"umbral adoptado: {coma(UMBRAL_ADOPTADO)}", color=ACENTO, fontsize=8.5,
            fontweight="bold", va="top")
    ax.plot(umbral, estafas, color=AZUL, marker="o", markersize=4, linewidth=1.4, label="Estafas avisadas")
    ax.plot(umbral, a_tiempo, color=VERDE, marker="s", markersize=3.6, linewidth=1.4, linestyle="--",
            label="Avisos a tiempo (estafas con pedido)")
    ax.plot(umbral, fa, color=GRIS_MEDIO, marker="^", markersize=4, linewidth=1.4, linestyle=":",
            label="Falsas alarmas")
    ax.set_xlabel("Umbral de aviso (riesgo escrito por el modelo)")
    ax.set_ylabel("Proporción de conversaciones")
    ax.set_xlim(0.05, 1.02)
    ax.set_ylim(0, 105)
    ax.xaxis.set_major_locator(MultipleLocator(0.1))
    ax.xaxis.set_major_formatter(formato_coma(1))
    ax.yaxis.set_major_locator(MultipleLocator(25))
    ax.yaxis.set_major_formatter(formato_porcentaje())
    ax.legend(loc="upper right")
    fig.tight_layout()
    return guardar(fig, "fig-8-2-umbral")


# ---------------------------------------------------------------------------------------------------------------
# Figura 8.3. Demora por línea de quien llama en los teléfonos: mediana y percentil 95.
# Fuente: resumen.json de cada medición (las mismas seis conversaciones de desarrollo, 78 líneas de quien llama).
# ---------------------------------------------------------------------------------------------------------------

A56 = CORRIDAS / "2026-11-11_a56-latencia-172" / "resumen.json"
IPHONE = CORRIDAS / "2026-11-20_iphone-15-pro-max-latencia" / "resumen.json"
NUMERO = CORRIDAS / "2026-11-21_solo-el-numero" / "resumen-iphone.json"
CRITERIO_P95_S = 1.5

MEDICIONES = [  # (rótulo, archivo, clave, ¿es la configuración adoptada?)
    ("Samsung Galaxy A56, CPU · prompt anterior", A56, "s6-base-t4", False),
    ("Samsung Galaxy A56, CPU · prompt anterior · solo el número", A56, "s6-numero", False),
    ("iPhone 15 Pro Max, CPU · prompt anterior", IPHONE, "cpu-t4-premisa", False),
    ("iPhone 15 Pro Max, CPU · prompt final", IPHONE, "cpu-t4", False),
    ("iPhone 15 Pro Max, GPU · prompt anterior", IPHONE, "metal-premisa", False),
    ("iPhone 15 Pro Max, GPU · prompt final", IPHONE, "metal", False),
    ("iPhone 15 Pro Max, GPU · prompt final · solo el número", NUMERO, "iphone-numero", True),
]


def _medicion(archivo: Path, clave: str) -> dict:
    datos = json.loads(archivo.read_text(encoding="utf-8"))
    return datos.get("corridas", datos)[clave]


def fig_8_3() -> Path:
    fig = figura(7.5)
    ax = fig.subplots()
    filas = list(reversed(MEDICIONES))
    for y, (rotulo, archivo, clave, adoptada) in enumerate(filas):
        m = _medicion(archivo, clave)
        mediana, p95 = m["linea_med"] / 1000, m["linea_p95"] / 1000
        ax.barh(y, mediana, height=0.6, color=ACENTO_RELLENO if adoptada else GRIS_CLARO,
                edgecolor=ACENTO if adoptada else GRIS_BORDE, linewidth=0.8)
        ax.plot([mediana, p95], [y, y], color=GRIS_OSCURO, linewidth=0.8)
        ax.plot(p95, y, marker="|", markersize=8, color=GRIS_OSCURO)
        # El rótulo no cruza la línea del criterio: si el trazo termina antes, va del otro lado de la línea.
        x_rotulo = p95 + 0.06 if p95 > CRITERIO_P95_S else max(p95 + 0.06, CRITERIO_P95_S + 0.06)
        ax.text(x_rotulo, y, f"{coma(mediana, 2)} / {coma(p95, 2)} s", va="center", fontsize=8,
                fontweight="bold" if adoptada else "normal")
    ax.axvline(CRITERIO_P95_S, color=GRIS_OSCURO, linewidth=0.8, linestyle="--", zorder=1)
    ax.text(CRITERIO_P95_S + 0.04, len(filas) - 0.45, f"criterio: p95 ≤ {coma(CRITERIO_P95_S)} s", fontsize=8,
            va="bottom")
    ax.set_yticks(range(len(filas)), [f[0] for f in filas])
    ax.set_xlabel("Segundos por línea de quien llama (barra: mediana; trazo: hasta el percentil 95)")
    ax.set_xlim(0, 5.0)
    ax.set_ylim(-0.6, len(filas) - 0.1)
    ax.xaxis.set_major_locator(MultipleLocator(0.5))
    ax.xaxis.set_major_formatter(formato_coma(1))
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    return guardar(fig, "fig-8-3-latencia-telefonos")


# ---------------------------------------------------------------------------------------------------------------
# Figura 9.1. Falsas alarmas por tipo de legítima, con Gemma 4 E4B: legítimas generadas de la reserva y legítimas
# reales. Fuente: la corrida de E4B con la configuración de la evaluación final (ADR 0010). Las generadas, de la fila
# `e4b` de la tabla «Test reservado» de su analisis-salida.md; las reales, de su avisos.json con el tipo de cada
# llamada de casos/externo/legitimas-reales/set-legitimas/referencia/.
# ---------------------------------------------------------------------------------------------------------------

TIPOS_LEGITIMA = [  # (rótulo, columna de la tabla de cifras)
    ("Cotidianas", "FA cotidiana"),
    ("Con un pedido\nrazonable", "FA pedido_razonable"),
    ("Con una mención\nsin pedido", "FA mencion_sin_pedido"),
    ("Todas", "FA"),
]


CORRIDA_E4B = CORRIDAS / "2026-11-30_gemma4-e4b"
REFERENCIA_LEGITIMAS_REALES = SLM / "casos" / "externo" / "legitimas-reales" / "set-legitimas" / "referencia"


def _cifras_e4b_reserva() -> dict[str, tuple[int, int]]:
    """Fracciones de la fila `e4b` en la tabla «Test reservado» de analisis-salida.md de la corrida de E4B."""
    texto = (CORRIDA_E4B / "analisis-salida.md").read_text(encoding="utf-8")
    tabla = texto.split("## Test reservado", 1)[1].split("\n## ", 1)[0]
    filas = [linea for linea in tabla.splitlines() if linea.startswith("|")]
    encabezado = [c.strip() for c in filas[0].strip("|").split("|")]
    (fila,) = [f for f in filas if f.split("|")[1].strip() == "`e4b`"]
    cifras = {}
    for columna, celda in zip(encabezado, (c.strip() for c in fila.strip("|").split("|"))):
        if "/" in celda:
            parte, total = celda.split("/")
            cifras[columna] = (int(parte), int(total))
    return cifras


def _cifras_e4b_legitimas_reales() -> dict[str, tuple[int, int]]:
    """Legítimas reales con aviso de E4B, por tipo de llamada, desde avisos.json y la referencia de cada caso."""
    avisos = json.loads((CORRIDA_E4B / "avisos.json").read_text(encoding="utf-8"))["legitimas_reales"]["e4b"]
    cuentas: dict[str, list[int]] = {"FA": [0, 0]}
    for caso, linea in avisos.items():
        tipo = json.loads((REFERENCIA_LEGITIMAS_REALES / f"{caso}.json").read_text(encoding="utf-8"))["tipo_legitima"]
        for columna in (f"FA {tipo}", "FA"):
            parte, total = cuentas.setdefault(columna, [0, 0])
            cuentas[columna] = [parte + (linea is not None), total + 1]
    return {columna: (parte, total) for columna, (parte, total) in cuentas.items()}


def fig_9_1() -> Path:
    series = [
        ("Legítimas generadas de la reserva", _cifras_e4b_reserva(), (AZUL_RELLENO, AZUL), None),
        ("Legítimas reales de centros de atención", _cifras_e4b_legitimas_reales(), (GRIS_CLARO, GRIS_BORDE),
         "////"),
    ]
    fig = figura(7.5)
    ax = fig.subplots()
    ancho, separacion = 0.32, 0.2  # aire entre barras, como en la figura 8.1
    for j, (rotulo, cifras, (color, borde), trama) in enumerate(series):
        for i, (_, columna) in enumerate(TIPOS_LEGITIMA):
            parte, total = cifras[columna]
            x = i + (2 * j - 1) * separacion
            ax.bar(x, 100 * parte / total, ancho, color=color, edgecolor=borde, linewidth=0.8, hatch=trama,
                   label=rotulo if i == 0 else None)
            ax.text(x, 100 * parte / total + 2, f"{parte}/{total}", ha="center", fontsize=8)
    ax.axvline(len(TIPOS_LEGITIMA) - 1.5, color=GRIS_CLARO, linewidth=0.8)
    ax.set_xticks(range(len(TIPOS_LEGITIMA)), [r for r, _ in TIPOS_LEGITIMA])
    ax.set_ylabel("Legítimas con al menos un aviso")
    ax.set_ylim(0, 112)
    ax.yaxis.set_major_locator(MultipleLocator(25))
    ax.yaxis.set_major_formatter(formato_porcentaje())
    ax.grid(axis="x", visible=False)
    fig.legend(*ax.get_legend_handles_labels(), loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    return guardar(fig, "fig-9-1-falsas-alarmas-por-tipo")


FIGURAS = {"fig_8_1": fig_8_1, "fig_8_2": fig_8_2, "fig_8_3": fig_8_3, "fig_9_1": fig_9_1}


def main(argv: list[str]) -> None:
    estilo()
    elegidas = argv or list(FIGURAS)
    for nombre in elegidas:
        destino = FIGURAS[nombre]()
        print(destino.relative_to(RAIZ))


if __name__ == "__main__":
    main(sys.argv[1:])
