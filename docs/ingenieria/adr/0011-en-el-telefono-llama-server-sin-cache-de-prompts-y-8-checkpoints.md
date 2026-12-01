# ADR 0011 — En el teléfono, `llama-server` corre sin caché de prompts y con 8 checkpoints

- **Fecha:** 2026-11-30
- **Estado:** Aceptada
- **Participantes de la discusión:** Mateo Antenucci, el 2026-11-30, después de la
  [medición de E4B en el iPhone](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/analisis.md).
- **Ámbito:** arquitectura

Completa al [ADR 0010](0010-el-detector-usa-gemma4-e4b.md) (el modelo es Gemma 4 E4B) y al
[ADR 0009](0009-en-el-telefono-el-modelo-genera-solo-el-numero.md) (en el teléfono el modelo genera solo el número).
No cambia el prompt, el umbral ni la salida.

## Contexto

En el iPhone 15 Pro Max, con Parakeet y E4B a la vez, la primera pasada con las opciones por defecto de
`llama-server` se cayó a los 3 min de audio, después de 20 de 83 consultas: `std::bad_alloc` y la app abortó, con
1,79 GiB todavía libres antes del límite de iOS. En la Mac, con el mismo `llama-server`, se vio que dos mecanismos que
este uso no necesita hacen crecer la memoria unos 900 MiB: la caché de prompts guarda la conversación anterior al
empezar otra (453 MiB con E4B) y los checkpoints de contexto suman 20 MiB cada uno, hasta 32
([`memoria-mac.json`](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/memoria-mac.json)).

## Decisión

En el teléfono, `llama-server` corre con `--cache-ram 0 --ctx-checkpoints 8`.

## Alternativas consideradas

| Alternativa | A favor | En contra | Por qué se descartó |
|---|---|---|---|
| Las opciones por defecto | Es lo que se midió con E2B | Con E4B la app se cayó a los 3 min | No cumple la regla escrita antes de medir |
| Solo `--cache-ram 0` | En la Mac no reprocesa el prompt del sistema al empezar cada conversación | En la Mac la memoria crece 520 MiB en vez de 259 | No se probó en el teléfono |
| `--cache-ram 0 --ctx-checkpoints 4` | En la Mac la memoria crece 200 MiB | Mismo costo al empezar cada conversación que con 8 | No se probó en el teléfono; con 8 hay más margen para retroceder |
| Volver a E2B | Medido en el iPhone con el reconocedor y las opciones por defecto | Detecta menos ([ADR 0010](0010-el-detector-usa-gemma4-e4b.md)) | E4B cumple la regla con estas opciones |

## Consecuencias

- **E4B anda en el teléfono con el reconocedor.** En la segunda pasada, con estas opciones: 83/83 consultas, 1,04 s
  por línea de mediana, la app viva, el reconocedor a tiempo real y 1,38 GiB de `footprint` pico.
- **El riesgo no cambia:** en la Mac, igual que con las opciones por defecto en las 83 líneas, y en el teléfono, igual
  que en la Mac con las mismas opciones.
- **El primer aviso tarda más al empezar una conversación.** Sin la caché se reprocesa el prompt del sistema (unos 550
  tokens) en la primera o segunda consulta de cada conversación: tarda de 2,6 a 5,1 s, y tres de los cuatro primeros
  avisos cayeron ahí. 77 de las 83 consultas respondieron en 1,5 s o menos.
- **La causa del `bad_alloc` no se comprobó en el teléfono.** El mecanismo se vio en la Mac, y el `footprint` no
  anticipó la caída.
- **Lo medido con E2B en el teléfono fue con las opciones por defecto.** E2B no se midió con estas.

**Para reconsiderarla:** que con estas opciones la app vuelva a caerse, o que otro modelo o una conversación más larga
necesite más checkpoints.

## Referencias

- [README](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/README.md) (regla escrita antes de
  medir) y [análisis](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/analisis.md) de la corrida.
- [H15](../../hallazgos/H15-opciones-por-defecto-de-llama-server-tiran-la-app-con-e4b.md).
