"""Resume las corridas de memoria_mac.sh: footprint, checkpoints, caché de prompts, latencia y riesgo contra la primera.

    python3 -I memoria_mac.py SALIDA defecto sin-cache sin-cache-cp4 sin-cache-cp8

Escribe `memoria-mac.json` en esta carpeta. «Reprocesa» son las consultas que procesaron más de 120 tokens nuevos
(las demás procesan 60 a 90): el servidor no encontró un estado reutilizable y volvió a procesar el prompt.
"""
import json
import math
import re
import statistics
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent


def p95(v):
    o = sorted(v)
    return o[max(0, math.ceil(0.95 * len(o)) - 1)]


def main():
    salida, etiquetas = Path(sys.argv[1]), sys.argv[2:]
    base, resumen = None, {}
    for e in etiquetas:
        d = salida / e
        fp = [int(x.split()[1]) for x in (d / "footprint.txt").read_text().splitlines() if len(x.split()) == 2]
        log = (d / "server.log").read_text(encoding="utf-8", errors="replace")
        turnos = [json.loads(x) for x in (d / "corrida" / "turnos.jsonl").read_text(encoding="utf-8").splitlines()]
        slm = [t for t in turnos if t["consulta"] == "slm"]
        linea = [t["total_ms"] for t in slm if t.get("ms_etapa2") is None]
        riesgo = {(t["case_id"], t["linea"]): t.get("riesgo") for t in slm}
        aviso = {t["case_id"]: t["linea"] for t in slm if t.get("primer_aviso")}
        if base is None:
            base = (e, riesgo, aviso)
        guardados = [float(x) for x in re.findall(r"saving prompt with length \d+, total state size = ([\d.]+) MiB", log)]
        cache = [float(x) for x in re.findall(r"cache state: \d+ prompts, ([\d.]+) MiB", log)]
        tamanos = sorted({float(x) for x in re.findall(r"created context checkpoint .*size = ([\d.]+) MiB", log)})
        resumen[e] = {
            "servidor": json.loads((d / "corrida" / "manifiesto.json").read_text(encoding="utf-8"))["servidor"],
            "validas": f"{sum(bool(t['valida']) for t in slm)}/{len(slm)}",
            "footprint_inicio_mib": round(fp[0] / 2**20), "footprint_pico_mib": round(max(fp) / 2**20),
            "crecimiento_mib": round((max(fp) - fp[0]) / 2**20),
            "checkpoints_creados": len(re.findall(r"created context checkpoint", log)),
            "checkpoint_mib": tamanos,
            "cache_prompts_guardados": len(guardados), "cache_estado_guardado_mib": guardados,
            "cache_total_max_mib": max(cache) if cache else 0.0,
            "linea_ms": {"mediana": round(statistics.median(linea)), "p95": round(p95(linea)), "max": round(max(linea))},
            "reprocesa": [[t["case_id"], t["linea"], t["tokens_prompt"]] for t in slm if t["tokens_prompt"] > 120],
            f"riesgo_distinto_de_{base[0]}": sum(riesgo[k] != base[1].get(k) for k in riesgo),
            f"primer_aviso_distinto_de_{base[0]}": sum(aviso.get(c) != base[2].get(c) for c in set(aviso) | set(base[2])),
        }
        r = resumen[e]
        print(f"{e}: {r['validas']} válidas, footprint {r['footprint_inicio_mib']} → {r['footprint_pico_mib']} MiB "
              f"(+{r['crecimiento_mib']}), {r['checkpoints_creados']} checkpoints de {r['checkpoint_mib']} MiB, caché "
              f"hasta {r['cache_total_max_mib']} MiB, línea {r['linea_ms']}, reprocesa {len(r['reprocesa'])}, riesgo "
              f"distinto {r[f'riesgo_distinto_de_{base[0]}']}")
    (AQUI / "memoria-mac.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
