# Análisis — Gemma 4 E4B en el iPhone 15 Pro Max, 2026-11-30

> **Decidido el 2026-11-30:** Mateo aceptó adoptar E4B en el teléfono con `--cache-ram 0 --ctx-checkpoints 8`. Lo
> registra el ADR 0011 (`docs/ingenieria/adr/`), junto con el ADR 0010 que adoptó E4B como modelo del detector.

## Resultado en una línea

**Con las opciones por defecto de `llama-server`, E4B no cumple la regla; sin la caché de prompts y con 8
checkpoints, la cumple** ([regla](README.md#regla-de-lectura-escrita-antes-de-medir)). La segunda pasada (`asr-e4b-2`)
hizo las 83 consultas con el reconocedor andando, a 1,04 s por línea de mediana, sin que la app se cayera. El costo
de esas opciones: el primer aviso tarda 2,6 a 3,0 s cuando cae al empezar una conversación, porque se reprocesa el
prompt del sistema.

## Primera pasada (`asr-e4b`, opciones por defecto)

**No cumple la regla.** El teléfono cargó el
modelo y respondió las primeras 20 consultas con el reconocedor andando, pero a los 3 min de audio `llama-server` no
pudo reservar memoria (`std::bad_alloc`), la app abortó y se cortó todo, reconocedor incluido. En las 18 líneas que
alcanzó a medir, la mediana por línea fue 1,03 s, debajo del umbral propuesto de 1,5 s.

### La pasada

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

### La regla

| Condición | Valor | ¿Cumple? |
|---|---|---|
| Mediana por línea ≤ 1,5 s | 1,03 s, sobre 18 líneas | sí |
| Las 83 consultas válidas | 20/83 | no |
| La app sigue viva hasta el final | no | no |
| El reconocedor termina el audio sin bloques con más de 1 s de atraso | no terminó | no |

### Qué pasó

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
- **Por qué no pudo reservar memoria no está comprobado.** Ver [Causa probable](#causa-probable-lo-que-se-vio-en-la-mac)
  más abajo.
- **El reconocedor iba a tiempo real hasta la caída:** 39 finales y 199 borradores, el último final con 0,31 s de
  atraso.

## Causa probable: lo que se vio en la Mac

Con el `llama-server` del mismo commit en la Mac, E4B, las mismas seis conversaciones y la consulta del teléfono, con
el registro detallado (`-lv 5`) y el `footprint` del proceso cada segundo ([`memoria_mac.sh`](memoria_mac.sh),
[`memoria_mac.py`](memoria_mac.py) → [`memoria-mac.json`](memoria-mac.json)):

| Opciones de `llama-server` | Footprint: inicio → pico | Crecimiento | Riesgo distinto de «por defecto» | Consultas que reprocesan el prompt |
|---|---:|---:|---:|---:|
| por defecto (`asr-e4b`) | 300 → 1.207 MiB | +906 MiB | — | 0 |
| `--cache-ram 0` | 248 → 767 MiB | +520 MiB | 0/83 | 0 |
| `--cache-ram 0 --ctx-checkpoints 4` | 248 → 447 MiB | +200 MiB | 0/83 | 5 |
| `--cache-ram 0 --ctx-checkpoints 8` | 248 → 507 MiB | +259 MiB | 0/83 | 5 |

- **Dos mecanismos de `llama-server` hacen crecer la memoria, y ninguno le sirve a este uso:**
  - **Checkpoints de contexto.** Gemma usa atención con ventana deslizante, y el servidor guarda copias de ese
    estado para poder retroceder: unas dos por consulta, de 20 MiB cada una con E4B, hasta 32 por slot (640 MiB).
  - **Caché de prompts en RAM.** Al cambiar de conversación guarda la anterior entera: con E4B fueron 453 MiB
    (45 MiB de estado más 21 checkpoints).
- **En el teléfono, la caída fue justo en ese cambio de conversación:** la primera consulta de BANCO-002 llegó con
  `f_keep` = 0,441 (el servidor guarda en la caché cuando es menor que 0,5), y la consulta siguiente dio
  `std::bad_alloc`. El registro del teléfono no muestra esos mensajes porque se anotan con más detalle que el que
  tenía activado; el mecanismo se vio en la Mac, con el mismo código.
- **Con `--cache-ram 0 --ctx-checkpoints 8` el riesgo y los primeros avisos son iguales en las 83 líneas.** El costo
  es que al empezar cada conversación ya no queda el estado del prompt del sistema, y se reprocesan unos 550 tokens
  (5 consultas de 83).
- **Latencia en la Mac:** en una primera ronda, la mediana por línea fue la misma con esas opciones que por defecto
  (440 contra 435 ms). En la ronda que quedó en `memoria-mac.json` dio 518 ms, pero también generar fue más lento
  (222 contra 206 ms), y generar no depende de estas opciones: se atribuye a la carga de la Mac, sin comprobar.
- **Qué no explica:** por qué `malloc` falló con 1,79 GiB todavía disponibles según iOS. Puede ser el espacio de
  direcciones virtuales (el GGUF de 5,49 GB va mapeado entero) o un pico de memoria que la muestra cada 5 s no
  alcanzó a ver. No está comprobado. El permiso de Apple que amplía el espacio de direcciones
  ([«Extended Virtual Addressing»](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.kernel.extended-virtual-addressing),
  para apps que necesitan «a larger addressable space») no está disponible con la cuenta gratuita: en la
  [tabla de capacidades de Apple](https://developer.apple.com/help/account/reference/supported-capabilities-ios),
  leída el 2026-11-30, solo lo tienen marcado las columnas ADP y ADEP, que son los programas pagos.
- **Con E2B no se midió esto en la Mac.** Sus checkpoints deberían ser más chicos, porque tiene menos capas y la
  mitad de cabezas KV, pero no se comprobó.

## Segunda pasada (`asr-e4b-2`, `--cache-ram 0 --ctx-checkpoints 8`)

Lanzada a las 21:47 del 2026-11-30 con `sh medir.sh asr-e4b-2`, por Wi-Fi, con la app nueva (la que anota la memoria
virtual). Teléfono desenchufado, batería 45 % → 40 %. Mateo lo había estado usando antes: empezó en `nominal`, pasó
a `fair` y llegó a `serious` a los 8 min (69 muestras `nominal`, 27 `fair`, 85 `serious`).

| Condición | Valor | ¿Cumple? |
|---|---|---|
| Mediana por línea ≤ 1,5 s | 1,04 s (n=79) | sí |
| Las 83 consultas válidas | 83/83 | sí |
| La app sigue viva hasta el final | sí | sí |
| El reconocedor termina el audio sin bloques con más de 1 s de atraso | terminó; atraso máximo 0,77 s | sí |

Las cifras completas, al lado de la primera pasada y de E2B, salen de `python3 -I resumir.py asr-e4b asr-e4b-2`
([`resumen.json`](resumen.json)).

- **Tiempos:** por línea 1,04 / 1,27 / 5,15 s (mediana / p95 / máximo); servidor 0,89 s de mediana; procesar 0,47 s y
  generar 0,43 s con 6 tokens. Son los mismos que en las 18 líneas de la primera pasada (1,03 s), ahora sobre 79.
- **El costo de las opciones está al empezar cada conversación.** En la primera o segunda línea de 5 de las 6
  conversaciones ya no queda el estado del prompt del sistema y se reprocesan unos 550 tokens: esa consulta tarda
  2,6 a 5,1 s. Tres de los cuatro primeros avisos caen ahí, y por eso el aviso sin esperar el motivo tarda 2,77 s de
  mediana (E2B con reconocedor: 0,75 s). Con el motivo, el primer aviso llegó a tardar 13,6 s. Dos consultas salieron
  más de 1 s tarde (2,6 s como máximo) porque la anterior, con motivo, no había terminado.
- **El riesgo es idéntico al de la Mac con las mismas opciones** (`sin-cache-cp8` de `memoria_mac.sh`) en las 83
  líneas, con los mismos cuatro primeros avisos.
- **Memoria:** pico de `footprint` 1,38 GiB (en la primera pasada llegó a 1,56 GiB antes de caerse) y mínimo
  disponible 1,93 GiB, casi lo mismo que E2B con reconocedor (1,39 y 1,92 GiB).
- **El espacio de direcciones no parece haber sido el problema.** La app tiene 450 GiB de rango
  (`espacio_virtual_kb`), y la memoria virtual que informa iOS (`virtual_kb`) es ese mismo rango, así que no sirve
  para medir el uso. Un GGUF de 5,5 GB no se acerca a ese tope; queda como causa probable de la primera caída el pico
  de memoria al guardar la conversación en la caché, aunque no está comprobado en el teléfono.
- **No se probó `--cache-ram 0` solo**, sin limitar los checkpoints. En la Mac eso no reprocesa al empezar cada
  conversación, pero la memoria crece unos 520 MiB en vez de 260.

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

- **Una pasada por configuración.** No se sabe si la caída con las opciones por defecto se repite siempre, ni si la
  segunda pasada aguanta siempre: alcanza para diferencias grandes, no para estimar variabilidad.
- **Las dos pasadas no corrieron en el mismo estado térmico:** la primera, toda en `nominal`; la segunda llegó a
  `serious`, porque el teléfono venía de usarse. Las medianas dieron casi iguales (1,03 y 1,04 s).
- La comparación con E2B es con corridas de otro día, con otras condiciones (14 tokens, o sin reconocedor). E2B no
  se midió con `--cache-ram 0 --ctx-checkpoints 8`.
- La causa del `bad_alloc` no se comprobó en el teléfono: el mecanismo de memoria se vio en la Mac.
- Las opciones de `llama-server` son de la medición: adoptarlas para el teléfono es otra decisión.
