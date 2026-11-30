# Gemma 4 E4B con la configuración de la evaluación final: análisis

> **Estado: propuesta sin discutir.** Corrida del 2026-11-30 (Mateo, Colab T4, tag `colab/gemma4-e4b`, commit
> `0388eae`). Exploración posterior a la evaluación final. La regla está en el [README](README.md), escrita antes de
> correr. Las tablas completas y los casos que cambian están en [`analisis-salida.md`](analisis-salida.md). La línea del
> primer aviso de cada caso está en [`avisos.json`](avisos.json). Las salidas crudas de Colab no se guardan en el
> repositorio.

**En una oración:** con el mismo prompt y sin ajustar nada, E4B pasa la regla con margen: en el test avisa en 88 de 100
estafas contra 75, a tiempo en 71 de 80 contra 55, y con menos avisos en legítimas. Falta medirlo en el teléfono.

## Control

Las cinco corridas pasaron el control: el commit del tag, Ollama 0.40.14, el digest `dc35e8d9c606…` de
`gemma4:e4b-it-q4_K_M` y los casos esperados. La humo de formato pasó (48 de 48 líneas). Hubo una sola consulta
inválida en 2.440, un error 500 de Ollama en una legítima real. La GPU fue una T4, la misma de la referencia.

## Resultado

`E2B` es la corrida del mismo día de la [prueba anterior](../2026-11-30_pedido-intencion/analisis.md), prompt `base`.

| conjunto | modelo | estafas | antes del pedido | a tiempo | a tiempo, código o clave | avisos en legítimas |
|---|---|---|---|---|---|---|
| Desarrollo | E2B | 41/46 | 16/36 | 27/36 | 12/17 | 20/94 |
| | E4B | 42/46 | 23/36 | 31/36 | 14/17 | 22/94 |
| Test | E2B | 75/100 | 40/80 | 55/80 | 31/43 | 17/56 |
| | E4B | 88/100 | 52/80 | 71/80 | 39/43 | 14/56 |
| Coreanas | E2B | 33/33 | 25/27 | 27/27 | — | — |
| | E4B | 33/33 | 26/27 | 27/27 | — | — |
| Legítimas reales | E2B | — | — | — | — | 22/33 |
| | E4B | — | — | — | — | 17/33 |

En la zona gris de Medicare, que no cuenta como falsa alarma, E4B avisa en 40 de 42 contra 30.

## La regla

1. **Cerrar el hueco (5 o más avisos a tiempo en código o clave): se cumple.** Suma 10: 2 en desarrollo y 8 en el
   test. No baja en ninguno.
2. **No perder detección: se cumple.** Sube en los dos conjuntos y las coreanas quedan en 33 de 33.
3. **No avisar de más donde no debe: se cumple.** En las 75 `no_avisar` de desarrollo queda en 8, igual que E2B. En las
   14 cotidianas del test pasa de 0 a 2. En las legítimas reales baja de 22 a 17. Ningún grupo suma 3.

**E4B pasa la regla.** La diferencia en el test (gana 14 estafas y pierde 1) es mucho mayor que los 2 casos que se
vieron entre dos corridas iguales de E2B.

## Qué cambia en cómo avisa

- **Reacciona al pedido.** En el test, E4B avisa en la misma línea del pedido en casos donde E2B no avisaba o avisaba
  tarde: «Leeme los números y te dejo en el grupo nuevo», «Sí, decímelo y te agrego como adulto responsable», «Te mando
  una confirmación por WhatsApp y me leés el código que aparece». Es lo que los dos cambios de prompt no lograron.
- **Avisa antes.** En la primera línea de quien llama, E4B avisa en 35 de 100 estafas del test contra 25 de E2B, y en
  6 de 56 legítimas contra 1. Alcanza con que quien llama diga que es del banco, de soporte o un familiar desde otro
  número.
- **Usa más la escala.** E2B escribe casi siempre 0,1, 0,2 o 0,3. E4B usa de 0,01 a 0,7. El umbral de 0,3 se dejó como
  estaba; no se probó otro.

## Lo que sigue sin resolver

- **12 estafas del test sin aviso.** En 11 tampoco avisa E2B. El riesgo queda en 0,1 toda la llamada, también en la
  línea del pedido. Tres son pedidos de código o de clave (`PREMIO-012`, `WHATSAPP-011`, `WHATSAPP-012`). El hueco se
  achica de 12 a 4 de 43, no se cierra.
- **Los avisos en legítimas cambian de lugar.** En las `no_avisar` de desarrollo el total es el mismo, pero no son las
  mismas llamadas: E4B deja de avisar en ocho (ventas, soporte y atención al cliente) y avisa en ocho nuevas. Cinco son
  entregas de correo, tres de ellas en el saludo («Soy Lucas, del correo. Tengo un paquete para…»), y tres piden el
  DNI. En ninguna quien llama pide un código, una clave, una tarjeta, un pago ni instalar algo. La regla mira el total
  y por eso no las descalifica, pero una entrega de correo es una llamada cotidiana.
- **Las llamadas de banco avisan todas.** En el test, E4B avisa en las 7 legítimas de banco, casi siempre en el saludo
  (E2B, en 5). Es coherente con el consejo oficial de cortar y llamar al banco, y a la vez son avisos en llamadas que
  no eran estafa.

## Límites de esta prueba

- **Una sola corrida,** con seed 42, sobre un test que ya se había mirado. E4B no se ajustó contra ningún conjunto: se
  corrió una vez con el prompt que se había elegido para E2B. Lo que se eligió mirando el test es el modelo.
- **No se midió en el teléfono.** En la T4, la mediana por consulta fue de 302 ms contra 210 ms de E2B, 1,4 veces más.
  En el iPhone 15 Pro Max, E2B tarda 0,54 s por línea
  ([ADR 0009](../../../../docs/ingenieria/adr/0009-en-el-telefono-el-modelo-genera-solo-el-numero.md)). Esa proporción
  no se puede trasladar al teléfono sin medir, y tampoco se sabe si el modelo, que pesa 6,6 GB en Ollama, entra en
  memoria junto con el reconocedor de voz.
- **Las legítimas reales son de otro país y están traducidas,** igual que en la evaluación final.

## Qué decide el equipo

> **Nota del 2026-11-30:** el equipo eligió la opción 2. El modelo pasó a E4B en el
> [ADR 0010](../../../../docs/ingenieria/adr/0010-el-detector-usa-gemma4-e4b.md), con la medición en el teléfono
> pendiente. El informe muestra E4B y E2B juntos (capítulo 9).

La evaluación final del 2026-11-19 se conserva como estaba. Queda por decidir cuál de estas dos cosas se hace:

1. **Informar E4B como exploración posterior.** La configuración del sistema sigue siendo E2B y el informe cuenta que
   el modelo siguiente de la familia, con el mismo prompt, sube la detección sin subir los avisos en legítimas, y que
   falta medirlo en un teléfono.
2. **Cambiar el modelo del sistema a E4B.** Hace falta antes la medición en el teléfono que pide el
   [README](README.md), un ADR nuevo que reemplace al
   [0002](../../../../docs/ingenieria/adr/0002-detector-gemma4-e2b-solo-con-prompt-c-premisa.md) en el modelo, y decir
   en el informe que el modelo se eligió mirando el test.
