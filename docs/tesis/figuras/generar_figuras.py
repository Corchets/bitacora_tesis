#!/usr/bin/env python3
"""Genera los gráficos del informe con un estilo común, a partir de las salidas de las corridas.

Uso, desde la raíz del repositorio:

    .venv/bin/python docs/tesis/figuras/generar_figuras.py            # todas
    .venv/bin/python docs/tesis/figuras/generar_figuras.py fig_8_2    # una sola

Necesita matplotlib (ver requirements.txt de esta carpeta). Escribe un PNG por figura en esta carpeta.

Reglas del estilo (ver el §1 del esqueleto del informe):

- cada figura es una función `fig_<capítulo>_<número>` que lee sus datos de la corrida que los produjo;
- PNG a 300 ppp, del ancho del texto en A4 (16 cm), con tipografía con serifa;
- rótulos en español y coma decimal;
- sin título dentro de la imagen: el número, el título y la nota van en el texto del informe;
- se lee en escala de grises: las alternativas van en grises, con trama o marcador distinto, y la configuración
  adoptada siempre con el mismo color de acento (`ACENTO`).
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
ACENTO = "#1b5e8c"  # la configuración adoptada; en escala de grises queda como un gris oscuro
GRIS_OSCURO = "#3c3c3c"
GRIS_MEDIO = "#8c8c8c"
GRIS_CLARO = "#c8c8c8"


def estilo() -> None:
    """Estilo común de todos los gráficos del informe."""
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Libertinus Serif", "Linux Libertine O", "Liberation Serif", "Noto Serif", "DejaVu Serif"],
        "font.size": 9,
        "axes.titlesize": 9,
        "axes.labelsize": 9,
        "legend.fontsize": 8,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": GRIS_OSCURO,
        "axes.linewidth": 0.6,
        "axes.grid": True,
        "grid.color": "#e4e4e4",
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
    ancho = 0.36
    for i, (tamano, carpeta) in enumerate(serie):
        m = _metricas_corrida(carpeta, prefijo=prefijo)
        estafas = 100 * m["vishing_con_aviso"] / m["vishing"]
        fa = 100 * m["falsas_alarmas"] / m["legitimas"]
        ax.bar(i - ancho / 2, estafas, ancho, color=GRIS_OSCURO, label="Estafas avisadas" if i == 0 else None)
        ax.bar(i + ancho / 2, fa, ancho, color="white", edgecolor=GRIS_OSCURO, hatch="////",
               label="Falsas alarmas" if i == 0 else None)
        ax.text(i - ancho / 2, estafas + 1.5, f"{m['vishing_con_aviso']}/{m['vishing']}", ha="center", fontsize=6.5)
        ax.text(i + ancho / 2, fa + 1.5, f"{m['falsas_alarmas']}/{m['legitimas']}", ha="center", fontsize=6.5)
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
    ax.axvline(UMBRAL_ADOPTADO, color=ACENTO, linewidth=1.4, zorder=1)
    ax.text(UMBRAL_ADOPTADO + 0.015, 103, f"umbral adoptado: {coma(UMBRAL_ADOPTADO)}", color=ACENTO, fontsize=8,
            va="top")
    ax.plot(umbral, estafas, color=GRIS_OSCURO, marker="o", markersize=3.5, linewidth=1.1, label="Estafas avisadas")
    ax.plot(umbral, a_tiempo, color=GRIS_OSCURO, marker="s", markersize=3.2, linewidth=1.1, linestyle="--",
            label="Avisos a tiempo (estafas con pedido)")
    ax.plot(umbral, fa, color=GRIS_MEDIO, marker="^", markersize=3.5, linewidth=1.1, linestyle=":",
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
        color = ACENTO if adoptada else GRIS_CLARO
        ax.barh(y, mediana, height=0.6, color=color, edgecolor=GRIS_OSCURO if not adoptada else ACENTO,
                linewidth=0.5)
        ax.plot([mediana, p95], [y, y], color=GRIS_OSCURO, linewidth=0.8)
        ax.plot(p95, y, marker="|", markersize=8, color=GRIS_OSCURO)
        # El rótulo no cruza la línea del criterio: si el trazo termina antes, va del otro lado de la línea.
        x_rotulo = p95 + 0.06 if p95 > CRITERIO_P95_S else max(p95 + 0.06, CRITERIO_P95_S + 0.06)
        ax.text(x_rotulo, y, f"{coma(mediana, 2)} / {coma(p95, 2)} s", va="center", fontsize=7)
    ax.axvline(CRITERIO_P95_S, color=GRIS_OSCURO, linewidth=0.8, linestyle="--", zorder=1)
    ax.text(CRITERIO_P95_S + 0.04, len(filas) - 0.45, f"criterio: p95 ≤ {coma(CRITERIO_P95_S)} s", fontsize=7,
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


FIGURAS = {"fig_8_1": fig_8_1, "fig_8_2": fig_8_2, "fig_8_3": fig_8_3}


def main(argv: list[str]) -> None:
    estilo()
    elegidas = argv or list(FIGURAS)
    for nombre in elegidas:
        destino = FIGURAS[nombre]()
        print(destino.relative_to(RAIZ))


if __name__ == "__main__":
    main(sys.argv[1:])
