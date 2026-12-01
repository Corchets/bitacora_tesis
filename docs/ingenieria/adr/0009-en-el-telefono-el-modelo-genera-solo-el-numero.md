# ADR 0009 — En el teléfono, el modelo genera solo el número del riesgo

- **Fecha:** 2026-11-21
- **Estado:** Aceptada
- **Participantes de la discusión:** Mateo Antenucci, con la prueba del punto 2 de
  [#172](https://github.com/Corchets/bitacora_tesis/issues/172).
- **Ámbito:** arquitectura

> **Nota del 2026-11-30:** el modelo pasó a Gemma 4 E4B ([ADR 0010](0010-el-detector-usa-gemma4-e4b.md)). La
> decisión sigue vigente, porque generar solo el número no depende del modelo, pero las mediciones de este ADR son
> con E2B. Con E4B no se midió en el teléfono.

> **Nota posterior del 2026-11-30:** E4B se midió en el iPhone generando solo el número (6 tokens), con Parakeet a la
> vez y las opciones de `llama-server` del [ADR 0011](0011-en-el-telefono-llama-server-sin-cache-de-prompts-y-8-checkpoints.md):
> 1,04 s por línea de mediana ([corrida](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/analisis.md)).
> Que E4B avise igual con solo el número que con los 14 tokens no se comprobó.

## Contexto

Con la salida cortada tras el riesgo ([ADR 0006](0006-salida-cortada-tras-el-campo-que-decide-y-motivo-al-avisar.md)),
el modelo genera 14 tokens por línea y siete son siempre los mismos: `{\n  "riesgo":`. En el iPhone 15 Pro Max,
generar es dos tercios del tiempo de cada línea.

## Decisión

En el teléfono (`llama-server`), escribimos nosotros `{\n  "riesgo":` en el turno del modelo y el modelo genera solo
el número y la coma: 6 tokens. El prompt, el umbral, el motivo y el resto de la configuración no cambian.

## Alternativas consideradas

En el iPhone con GPU, con el teléfono en el mismo estado térmico, y en 150 conversaciones de desarrollo en la Mac
([corrida](../../../experiments/slm-directo/corridas/2026-11-21_solo-el-numero/README.md)):

| Alternativa | A favor | En contra | Por qué se descartó |
|---|---|---|---|
| Seguir generando los 14 tokens | Es lo que corrió la evaluación final | 0,93 a 0,98 s por línea contra 0,54 s | Se paga tiempo por texto fijo |
| Prellenar con un mensaje `assistant` final | No hay que armar el prompt a mano | La plantilla de Gemma le agrega un bloque de pensamiento: es otro prompt | Cambió el riesgo en 4 de 15 consultas |

## Consecuencias

- **El aviso no cambia:** las 150 conversaciones avisan igual y en la misma línea. El riesgo cambia en 11 a 20 de
  1.392 líneas, por 0,2 o menos; repetir la configuración anterior cambia 11.
- **La demo y las corridas de Colab siguen con los 14 tokens.** Usan Ollama, y ahí no se probó el prellenado. La
  evaluación final no se repite.
- El prefijo depende del prompt: si cambia el prompt, hay que mirar de nuevo qué escribe el modelo antes del número.

**Para reconsiderarla:** que en el teléfono cambie algún aviso respecto de los 14 tokens.

## Referencias

- [Corrida `solo-el-numero`](../../../experiments/slm-directo/corridas/2026-11-21_solo-el-numero/README.md).
- [H11](../../hallazgos/H11-el-riesgo-cambia-con-el-runtime.md).
