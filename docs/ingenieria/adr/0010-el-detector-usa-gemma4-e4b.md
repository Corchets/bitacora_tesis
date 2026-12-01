# ADR 0010 — El detector usa Gemma 4 E4B

- **Fecha:** 2026-11-30
- **Estado:** Aceptada
- **Participantes de la discusión:** el equipo, el 2026-11-30. Mateo Antenucci escribió antes de correr que, si E4B
  pasaba la regla, podía reemplazar a la configuración y a su resultado principal
  ([README de la corrida](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b/README.md)). Lo registra
  Ignacio Albarracín.
- **Ámbito:** arquitectura

> **Nota del 2026-11-30:** la medición pendiente en el teléfono se hizo el mismo día
> ([corrida](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/analisis.md)). En el iPhone 15 Pro
> Max, con Parakeet a la vez, E4B se cayó con las opciones por defecto de `llama-server` y cumplió la regla escrita
> antes de medir con `--cache-ram 0 --ctx-checkpoints 8`: 83/83 consultas, 1,04 s por línea de mediana y 1,38 GiB de
> `footprint` pico. Esas opciones se fijan en el [ADR 0011](0011-en-el-telefono-llama-server-sin-cache-de-prompts-y-8-checkpoints.md).
> Mateo aceptó seguir con E4B con esas opciones el mismo día. La regla de la corrida se leyó sobre la mediana; 6 de las
> 83 consultas tardaron más de 1,5 s, cinco de ellas al empezar una conversación.

Reemplaza al [ADR 0002](0002-detector-gemma4-e2b-solo-con-prompt-c-premisa.md) **solo en el modelo**. El prompt
([ADR 0008](0008-prompt-del-detector-c-consejos.md)), la salida cortada
([ADR 0006](0006-salida-cortada-tras-el-campo-que-decide-y-motivo-al-avisar.md)), cuándo se consulta
([ADR 0007](0007-consulta-al-cerrar-cada-turno-de-otra.md)), el umbral de 0,3 y el «solo el número» en el teléfono
([ADR 0009](0009-en-el-telefono-el-modelo-genera-solo-el-numero.md)) no cambian.

## Contexto

La configuración del ADR 0002 deja pasar 12 de los 43 pedidos de código y de clave del test, y dos cambios de prompt
no lo corrigieron ([prueba de pedido por intención](../../../experiments/slm-directo/corridas/2026-11-30_pedido-intencion/analisis.md)).
La hipótesis era que se trata de un límite del modelo y no del prompt.

Gemma 4 E4B solo se había probado el 2026-10-30, en la
[matriz #101](../../../experiments/slm-directo/corridas/2026-10-30_112956_101_informe_101.md): 20 conversaciones de
desarrollo, con el prompt `tarea`, sin roles, la respuesta completa en cada línea y en una PC con GPU. Ahí empató con
E2B (10/10 estafas, 1/10 falsas alarmas), y en la M1 de 8 GB de la demo era mucho más lenta. Se dejó de lado sin
evidencia para preferirla.

El 2026-11-30 se corrió E4B con todo lo demás de la evaluación final: Colab T4, Ollama 0.40.14, seed 42, el prompt
`c-consejos-corte-riesgo` y los cinco conjuntos
([análisis](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b/analisis.md)). Pasó la regla escrita
antes de correr. Contra E2B en la misma sesión, en el test: 88/100 estafas contra 75, 71/80 a tiempo contra 55, 39/43
a tiempo en código o clave contra 31, y 14/56 avisos en legítimas contra 17. En las legítimas reales, 17/33 contra 22.

## Decisión

Usamos `gemma4:e4b-it-q4_K_M` (digest `dc35e8d9c606…`, 4500 millones de parámetros efectivos) como modelo del
detector. El resultado principal de la evaluación final pasa a ser el de E4B, informado junto al de E2B.

## Alternativas consideradas

| Alternativa | A favor | En contra | Por qué se descartó |
|---|---|---|---|
| Seguir con Gemma 4 E2B (ADR 0002) | Se fijó antes de mirar el test. Medida en el iPhone: 0,54 s por línea | Deja pasar 12 de 43 pedidos de código y de clave; dos cambios de prompt no lo corrigieron | E4B lo supera en el test y en las legítimas reales con la misma configuración |
| Informar E4B solo como exploración posterior | No hay que explicar un cambio de modelo después del test | El informe recomendaría un modelo que no usa | El equipo decidió adoptarlo, como estaba previsto antes de correr |
| Esperar a medir E4B en el teléfono | Es la condición que puso el README de la corrida | No hay tiempo ni equipo antes de la entrega | Se adopta con la medición pendiente, declarada como límite |

## Consecuencias

- **El modelo se eligió mirando el test.** E4B no se ajustó contra ningún conjunto y se corrió una sola vez con el
  prompt elegido para E2B, pero la elección del modelo sí vio el test. Va en las amenazas a la validez (sección 9.9 del
  informe).
- **El requisito de latencia no está verificado con E4B.** El README pedía 1,5 s o menos por consulta en el iPhone 15
  Pro Max y que el modelo entre en memoria junto con Parakeet. Solo hay una referencia: en la T4, 302 ms de mediana
  contra 210 ms de E2B. Esa proporción no se traslada al teléfono sin medir. Es el primer paso del capítulo 11 y una
  limitación del 10.5.
- **Lo medido con E2B queda con E2B:** las referencias simples, la latencia en los teléfonos, la regla de pedido
  crítico, el aviso en dos niveles y las variantes de instrucción. No se repitieron con E4B.
- **Avisos nuevos en legítimas:** E4B avisa en el saludo de algunas entregas de correo y en todas las legítimas de
  banco del test. Ninguna pide un código, una clave, una tarjeta ni un pago.
- **Para reconsiderar:** si en el iPhone supera 1,5 s por consulta o no entra en memoria con Parakeet, se vuelve a E2B
  con un ADR que reemplace a este.

## Referencias

- [Análisis de la corrida de E4B](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b/analisis.md) y
  [salida completa](../../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b/analisis-salida.md).
- Gemma Team, Google DeepMind. (2026). *Gemma 4 model card*. https://gemma.ai/models/gemma-4/model-card/ (E4B:
  «4.5B effective (8B with embeddings)», contexto de 128K tokens).
