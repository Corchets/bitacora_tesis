# Análisis — Gemma 4 E4B en el iPhone 15 Pro Max, 2026-11-30

> **Estado: propuesta sin discutir.** Qué hacer con este resultado (dejar E4B como mejora futura o probar de nuevo)
> lo decide Mateo.

## Resultado en una línea

**E4B no cumple la regla del [README](README.md#regla-de-lectura-escrita-antes-de-medir).** El teléfono cargó el
modelo y respondió las primeras 20 consultas con el reconocedor andando, pero a los 3 min de audio `llama-server` no
pudo reservar memoria (`std::bad_alloc`), la app abortó y se cortó todo, reconocedor incluido. En las 18 líneas que
alcanzó a medir, la mediana por línea fue 1,03 s, debajo del umbral propuesto de 1,5 s.

## La pasada

`asr-e4b/`, lanzada a las 20:26 del 2026-11-30 con [`medir.sh`](medir.sh), por Wi-Fi. Teléfono desenchufado, sin
Modo de bajo consumo, batería 55 % → 50 %, estado térmico `nominal` en las 66 muestras. El modelo cargó en 6,35 s
hasta `/health`. Ida y vuelta de `/health`: 39 ms de mediana.

Salida de [`resumir.py`](resumir.py) ([`resumen.json`](resumen.json)). Tiempos en segundos, calculados sobre las
consultas válidas:

| Corrida | Válidas | Por línea: mediana / p95 / máx. | Servidor por línea: mediana / p95 | Procesar / generar (tokens) | Sin esperar el motivo: mediana / máx. | Footprint pico | Residente pico | Disponible mín. | App viva al final |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `asr-e4b` | 20/83 | 1,03 / 1,16 / 1,16 (n=18) | 0,90 / 0,99 | 0,47 / 0,43 (6) | 1,17 / 1,37 (n=2) | 1,56 GiB | 3,80 GiB | 1,75 GiB | no |
| E2B `asr-y-detector` (2026-11-21, 14 tokens) | 83/83 | 0,75 / 0,84 / 1,15 | 0,66 / 0,70 | 0,15 / 0,50 (14) | 0,75 / 0,76 | 1,39 GiB | 2,62 GiB | 1,92 GiB | sí |
| E2B `iphone-numero` (2026-11-21, sin reconocedor) | 83/83 | 0,54 / 0,64 / 0,72 | 0,49 / 0,57 | 0,22 / 0,28 (6) | 0,51 / 0,55 | 0,58 GiB | 3,18 GiB | 2,74 GiB | sí |

## La regla

| Condición | Valor | ¿Cumple? |
|---|---|---|
| Mediana por línea ≤ 1,5 s | 1,03 s, sobre 18 líneas | sí |
| Las 83 consultas válidas | 20/83 | no |
| La app sigue viva hasta el final | no | no |
| El reconocedor termina el audio sin bloques con más de 1 s de atraso | no terminó | no |

## Qué pasó

- **Las 20 consultas válidas** son la conversación CV2-D-V-BANCO-001 entera (18 líneas de OTRA) y la primera de
  CV2-D-V-BANCO-002. La consulta siguiente (BANCO-002, línea 4, a los 183 s de audio) dio `std::bad_alloc` en
  `llama-server`, y enseguida falló `GGML_ASSERT(batch.slot_batched || batch.size() == 0)` en
  `server-context.cpp`, que abortó la app (`asr-e4b/runtime.log`). Las 62 consultas que seguían fallaron con
  «Connection refused».
- **No la cerró iOS por el límite de memoria de la app.** En la última muestra antes de la caída (20:29:06) la app
  usaba 1,51 GiB de `footprint` y le quedaban 1,79 GiB antes del límite (`asr-e4b/recursos.log`). Fue la propia app
  la que abortó al no poder reservar memoria.
- **No fue por el largo del contexto.** Dos consultas antes, al final de BANCO-001, la caché tenía 1.553 y 1.589
  tokens sin problema; la que falló tenía 867.
- **Hipótesis, sin comprobar:** que se acabe el espacio de direcciones virtuales de la app, y no la memoria. El GGUF
  de 5,49 GB va mapeado entero, más los modelos del reconocedor y los búferes de Metal. iOS limita ese espacio por
  app salvo que la app pida un permiso especial. Con E2B (3,50 GB) no pasó en ninguna de las corridas del 2026-11-20 y
  2026-11-21. No se probó con ese permiso, ni se averiguó si la cuenta gratuita de Apple lo permite.
- **El reconocedor iba a tiempo real hasta la caída:** 39 finales y 199 borradores, el último final con 0,31 s de
  atraso.

## Comparación con E2B, con cuidado

- **En las líneas que alcanzó, E4B tarda alrededor de 1,4 veces lo que E2B con reconocedor:** 1,03 contra 0,75 s por
  línea, y 0,90 contra 0,66 s de servidor. Pero E2B generaba 14 tokens y E4B 6. Con los mismos 6 tokens y sin
  reconocedor, E2B tardaba 0,54 s. En los dos casos procesar tarda unas 2 a 3 veces más con E4B (0,47 contra 0,15 y
  0,22 s). Son 18 líneas de una sola conversación, en otra sesión.
- **Memoria:** `footprint` pico de 1,56 GiB con E4B contra 1,39 GiB con E2B, los dos con reconocedor. Con E4B quedaron
  1,75 GiB de margen y aun así se cayó: el `footprint` no alcanza para anticipar este fallo.
- **El riesgo de E4B difiere del de E2B** en las líneas comparables, como era de esperar con otro modelo. Es un dato
  del modelo, no de detección. `resumir.py` cuenta 81/83 líneas distintas, pero 63 de ellas son consultas que E4B no
  llegó a hacer.

## Primer intento

Antes de esta pasada hubo otro intento a las 20:06, que no llegó a medir: la IP del teléfono había cambiado
(dirección Wi-Fi privada rotativa) y la Mac no lo encontró («llama-server no respondió a tiempo»). Sus registros, que
no se guardaron, muestran que el teléfono cargó E4B en unos 9 s y corrió el reconocedor unos 3 minutos sin consultas
del detector y sin caerse. El README ahora pide mirar la IP justo antes de medir.

## Límites

- **Una sola pasada,** y se cayó a los 3 min: no se sabe si la caída se repite siempre en el mismo punto, ni si
  pasaría sin el reconocedor.
- La latencia sale de 18 líneas de una sola conversación.
- La comparación con E2B es con corridas de otro día, con otras condiciones (14 tokens, o sin reconocedor).
- No se averiguó la causa del `bad_alloc`; la del espacio de direcciones es una hipótesis.
