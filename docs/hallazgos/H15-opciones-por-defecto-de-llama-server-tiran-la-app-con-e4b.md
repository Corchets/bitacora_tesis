# H15 — Con un modelo más grande, las opciones por defecto de `llama-server` hacen caer la app en el teléfono, y en la Mac no se ve

- **Fecha:** 2026-11-30
- **Tipo:** causa
- **Estado:** vigente
- **Evidencia:** [README](../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/README.md) (regla escrita
  antes de medir), [análisis](../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/analisis.md),
  [`resumen.json`](../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/resumen.json) y
  [`memoria-mac.json`](../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/memoria-mac.json);
  PR [#225](https://github.com/Corchets/bitacora_tesis/pull/225)
- **Afecta a:** [ADR 0010](../ingenieria/adr/0010-el-detector-usa-gemma4-e4b.md),
  [ADR 0011](../ingenieria/adr/0011-en-el-telefono-llama-server-sin-cache-de-prompts-y-8-checkpoints.md),
  [D09](../gestion/MAPA-DECISIONES.md#d09--elegir-asr-y-detector) y las secciones 5.4, 7.7, 8.8 y 9.5 del
  [informe](../tesis/INFORME.md)

## Qué encontramos

Gemma 4 E4B en el iPhone 15 Pro Max, con Parakeet a la vez, a ritmo real, sobre las seis conversaciones de desarrollo
(83 consultas):

- **Con las opciones por defecto, la app se cayó a los 3 min de audio** (pasada `asr-e4b`): 20 de 83 consultas válidas,
  `std::bad_alloc` en `llama-server` en la segunda consulta de la segunda conversación, justo después de que la primera
  guardara la conversación anterior en la caché, y la app abortó con el reconocedor. iOS no la cerró: en la última muestra le quedaban 1,79 GiB antes del límite. El `footprint` no anticipó
  la caída.
- **En la Mac, con el mismo `llama-server`, el problema no aparece, pero se ve el mecanismo:** la memoria del proceso
  crece de 300 a 1.207 MiB (+906 MiB) por dos cosas que este uso no necesita. La caché de prompts guarda la
  conversación anterior al empezar otra (453 MiB con E4B) y los checkpoints de contexto de la atención con ventana
  deslizante suman 20 MiB cada uno, hasta 32.
- **Con `--cache-ram 0 --ctx-checkpoints 8`, el crecimiento en la Mac baja a +259 MiB** y el riesgo es el mismo que con
  las opciones por defecto en las 83 líneas.
- **En el teléfono, con esas opciones, cumple la regla** (pasada `asr-e4b-2`): 83/83 consultas, 1,04 s por línea de
  mediana, la app viva, el reconocedor a tiempo real (atraso máximo 0,77 s) y 1,38 GiB de `footprint` pico. El riesgo
  es igual al de la Mac con las mismas opciones en las 83 líneas.
- **El costo:** sin la caché se reprocesa el prompt del sistema (unos 550 tokens) en la primera o segunda consulta de
  cada conversación, que tarda de 2,6 a 5,1 s. El primer aviso sin esperar el motivo pasa a 2,77 s de mediana, contra
  0,75 s de E2B con el reconocedor y las opciones por defecto.

## Qué tan seguro es

- **Una pasada por configuración.** No se sabe si la caída se repite siempre con las opciones por defecto, ni si la
  segunda configuración aguanta siempre.
- **La causa del `bad_alloc` no se comprobó en el teléfono.** El registro del teléfono no tenía el detalle necesario; el
  mecanismo se vio en la Mac, con el mismo código. Por qué `malloc` falló con 1,79 GiB libres sigue sin explicar: el
  espacio de direcciones (450 GiB) no parece haber sido el problema.
- **Con E2B no se midió esto en la Mac,** y E2B no se corrió en el teléfono con estas opciones. Que E2B no se haya caído
  con las opciones por defecto en el iPhone no prueba que tenga margen en un teléfono con menos memoria.
- Las dos pasadas no tuvieron el mismo estado térmico: la segunda llegó a `serious`.

## Qué cambia

- **El ADR 0010 deja de tener pendiente la medición en el teléfono,** con una nota fechada, y el
  [ADR 0011](../ingenieria/adr/0011-en-el-telefono-llama-server-sin-cache-de-prompts-y-8-checkpoints.md) fija las
  opciones de `llama-server` en el teléfono.
- **Probar en la Mac no alcanza para saber si un modelo anda en el teléfono.** El mismo `llama-server` con el mismo
  modelo anduvo en la Mac y se cayó en el iPhone. Las opciones del motor que gastan memoria son parte de la
  configuración, como los parámetros que mueven el riesgo ([H11](H11-el-riesgo-cambia-con-el-runtime.md)).
- **El informe** ([`INFORME.md`](../tesis/INFORME.md)) decía que E4B no se había medido en un teléfono; se corrigió en
  el mismo cambio que este hallazgo. No queda ninguna marca `Corregir` por esto.

> **Estado: propuesta sin discutir.** Para cualquier otro modelo o teléfono, medir con las opciones del ADR 0011 desde
> el principio y mirar la memoria del proceso en la Mac con el registro detallado antes de pasar al teléfono.
