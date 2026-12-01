"""Resumen de la medición de E4B en el iPhone, con las corridas de E2B del 2026-11-21 como referencia y la regla del
README.

    python3 -I resumir.py asr-e4b

Cada corrida pasa por `resumen()` del `resumir.py` del 2026-11-20 (latencia, memoria pico) y por `extra()` del
`resumir.py` del 2026-11-21 (servidor por línea, muestras de estado térmico, memoria disponible, ASR): las mismas
definiciones que las mediciones de E2B. El modelo de cada corrida sale del `-m` de `medir.json`. Agrega, contra la
referencia de E2B con reconocedor, las líneas en que el riesgo difiere (dato del modelo y del runtime, no de
detección). Escribe `resumen.json`.
"""
import argparse
import importlib.util
import json
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def cargar(nombre, ruta):
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


r20 = cargar("resumir_20", AQUI.parent / "2026-11-20_iphone-15-pro-max-latencia" / "resumir.py")
r21 = cargar("resumir_21", AQUI.parent / "2026-11-21_iphone-15-pro-max-asr-y-detector" / "resumir.py")
s = r20.s
# E2B en el teléfono, medido el 2026-11-21 (no se repite): con reconocedor y 14 tokens, y sin reconocedor con solo el
# número.
REFERENCIAS = {
    "E2B asr-y-detector (2026-11-21, 14 tokens)": AQUI.parent / "2026-11-21_iphone-15-pro-max-asr-y-detector" / "asr-y-detector",
    "E2B iphone-numero (2026-11-21, sin reconocedor)": AQUI.parent / "2026-11-21_solo-el-numero" / "iphone-numero",
}
UMBRAL_S = 1.5  # Estado: propuesta sin discutir (ver README)


def modelo_de(carpeta):
    medir = json.loads((carpeta / "medir.json").read_text(encoding="utf-8"))
    partes = medir["servidor"].split()
    return partes[partes.index("-m") + 1], medir


def fila(carpeta):
    """Los tiempos salen de las consultas válidas: si la app se cae, las que siguen fallan sin tiempos. Con todas
    válidas es lo mismo que antes. `consultas` y `validas` cuentan todas."""
    archivo, medir = modelo_de(carpeta)
    todas, original = r20.turnos(carpeta), (r20.turnos, r21.anterior.turnos)
    r20.turnos = r21.anterior.turnos = lambda c: [x for x in original[0](c) if x["valida"]]
    try:
        r = {**r20.resumen(carpeta), **r21.extra(carpeta)}
    finally:
        r20.turnos, r21.anterior.turnos = original
    r.update(consultas=len(todas), validas=sum(bool(x["valida"]) for x in todas))
    # Desde el 2026-11-30 la app anota la memoria virtual (virtual_kb) y el rango de direcciones (espacio_virtual_kb).
    log = carpeta / "recursos.log"
    texto = log.read_text(encoding="utf-8") if log.exists() else ""
    virtual = [int(x) for x in re.findall(r"virtual_kb=(\d+)", texto)]
    espacio = re.search(r"espacio_virtual_kb=(\d+)", texto)
    r.update(virtual_pico_gib=max(virtual) / 2**20 if virtual else None,
             espacio_virtual_gib=int(espacio.group(1)) / 2**20 if espacio else None)
    r.update(archivo=archivo, e4b="e4b" in archivo, con_asr=bool(medir.get("asr")),
             app_viva_al_final=medir.get("app_viva_al_final"), salida_ejecutor=medir.get("salida_ejecutor"),
             health_ida_y_vuelta_ms=medir.get("health_ida_y_vuelta_ms"))
    return r


def regla(filas):
    """La lectura del README, sobre las corridas de E4B. Devuelve una lista de (qué, valor, cumple)."""
    salida = []
    for c, r in filas.items():
        if not r["e4b"]:
            continue
        mediana = r["linea_med"] / 1000
        salida.append((f"`{c}`: mediana por línea ≤ {UMBRAL_S:.1f} s".replace(".", ","), s(r["linea_med"]) + f" s (n={r['linea_n']})",
                       mediana <= UMBRAL_S))
        salida.append((f"`{c}`: las {r['consultas']} consultas válidas", f"{r['validas']}/{r['consultas']}",
                       r["validas"] == r["consultas"] and r["salida_ejecutor"] == 0))
        if r["con_asr"]:
            asr = r.get("asr") or {}
            salida.append((f"`{c}`: la app siguió viva hasta el final", str(r["app_viva_al_final"]), r["app_viva_al_final"] is True))
            salida.append((f"`{c}`: el ASR terminó el audio sin bloques con más de 1 s de atraso",
                           f"terminado={asr.get('terminado')}, bloques>1 s={asr.get('bloques_mas_de_1s')}",
                           asr.get("terminado") is True and asr.get("bloques_mas_de_1s") == 0))
    return salida


def main():
    p = argparse.ArgumentParser()
    p.add_argument("carpetas", nargs="+")
    p.add_argument("--carpeta", type=Path, default=AQUI, help="dónde están las corridas")
    p.add_argument("--salida", type=Path, default=AQUI / "resumen.json")
    a = p.parse_args()
    base = a.carpeta.resolve()
    filas = {**{c: fila(base / c) for c in a.carpetas}, **{n: fila(r) for n, r in REFERENCIAS.items()}}
    rutas = {**{c: base / c for c in a.carpetas}, **REFERENCIAS}

    print("| Corrida | Modelo | ASR | Válidas | Por línea: mediana / p95 / máx. | Servidor por línea: mediana / p95 | "
          "Procesar / generar (tokens) | Sin esperar el motivo: mediana / máx. | Footprint pico | Residente pico | "
          "Disponible mín. | Virtual pico / espacio | Estado térmico (muestras) | App viva |")
    print("|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|")
    gib = lambda v: "—" if v is None else f"{v:.2f} GiB".replace(".", ",")
    for c, r in filas.items():
        m = r["memoria_gib"]
        print(f"| `{c}` | `{r['archivo']}` | {'sí' if r['con_asr'] else 'no'} | {r['validas']}/{r['consultas']} | "
              f"{s(r['linea_med'])} / {s(r['linea_p95'])} / {s(r['linea_max'])} s | "
              f"{s(r['servidor_med'])} / {s(r['servidor_p95'])} s | "
              f"{s(r['procesar_med'])} / {s(r['generar_med'])} s ({r['tokens_gen_med']:.0f}) | "
              f"{s(r['aviso_sin_esperar_med'])} / {s(r['aviso_sin_esperar_max'])} s | {gib(m.get('footprint_pico'))} | "
              f"{gib(m.get('residente_pico'))} | {gib(r.get('disponible_min_gib'))} | "
              f"{gib(r['virtual_pico_gib'])} / {gib(r['espacio_virtual_gib'])} | "
              f"{', '.join(f'{k} {v}' for k, v in (r.get('termico_muestras') or {}).items()) or '—'} | "
              f"{r['app_viva_al_final']} |")

    riesgo = {}
    for c, r in filas.items():
        if not r["e4b"]:
            continue
        pares = [x for x, q in filas.items() if not q["e4b"] and q["con_asr"] == r["con_asr"]]
        if pares:
            d = r20.diferencias(rutas[pares[0]], rutas[c])
            for x in d["riesgo_distinto"] + d["primer_aviso_en_otra_linea"]:  # claves cortas en vez de rutas
                x["e2b"], x["e4b"] = x.pop(rutas[pares[0]], None), x.pop(rutas[c], None)
            riesgo[f"{c} vs {pares[0]}"] = d
            print(f"\n- `{c}` contra `{pares[0]}`: riesgo distinto en {len(d['riesgo_distinto'])}/{d['lineas']} "
                  f"líneas; primer aviso en otra línea en {len(d['primer_aviso_en_otra_linea'])} conversaciones")

    lectura = regla(filas)
    print(f"\nUmbral propuesto: {UMBRAL_S:.1f}".replace(".", ",") + " s por línea (mediana).")
    for que, valor, cumple in lectura:
        print(f"- {que}: {valor} → {'cumple' if cumple else 'NO cumple'}")
    a.salida.write_text(json.dumps({"corridas": filas, "riesgo_e4b_contra_e2b": riesgo,
                                    "regla": [{"que": q, "valor": v, "cumple": c} for q, v, c in lectura]},
                                   ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
