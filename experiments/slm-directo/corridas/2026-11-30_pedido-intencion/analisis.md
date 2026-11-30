# Pedido por intención: análisis

> **Estado: propuesta sin discutir.** Corrida del 2026-11-30 (Mateo, Colab T4, tag `colab/pedido-intencion`, commit
> `5fba573`). Exploración posterior a la evaluación final. La regla está en el [README](README.md), escrita antes de
> correr. Las tablas completas y los casos que cambian están en [`analisis-salida.md`](analisis-salida.md).
> La línea del primer aviso de cada caso, por conjunto y prompt, está en [`avisos.json`](avisos.json). Las salidas crudas
> de Colab no se guardan en el repositorio.

**En una oración:** ninguno de los dos prompts cerró el hueco de los pedidos de código y de clave, así que la
configuración queda como en la evaluación final.

## Control

Las 15 corridas pasaron el control: el commit del tag, Ollama 0.40.14, el digest `b37049369adf…` de `gemma4:e2b-it-q4_K_M` y los casos esperados. La humo de
formato pasó con los tres prompts (48 de 48 líneas). Las únicas consultas inválidas son de la zona gris, por contexto
excedido en llamadas largas (19 a 23 de unas 600).

## Resultado

| conjunto | prompt | estafas | antes del pedido | a tiempo | a tiempo, código o clave | avisos en legítimas |
|---|---|---|---|---|---|---|
| Desarrollo | `base` | 41/46 | 16/36 | 27/36 | 12/17 | 20/94 |
| | `c-intencion` | 43/46 | 19/36 | 29/36 | 13/17 | 28/94 |
| | `c-intencion-lista` | 42/46 | 15/36 | 28/36 | 14/17 | 25/94 |
| Test | `base` | 75/100 | 40/80 | 55/80 | 31/43 | 17/56 |
| | `c-intencion` | 79/100 | 37/80 | 60/80 | 31/43 | 17/56 |
| | `c-intencion-lista` | 76/100 | 40/80 | 58/80 | 31/43 | 14/56 |
| Coreanas | los tres | 33/33 | 25/27 | 27/27 | — | — |
| Legítimas reales | `base` | — | — | — | — | 22/33 |
| | las dos variantes | — | — | — | — | 21/33 |

## La regla

1. **Cerrar el hueco (5 o más avisos a tiempo en código o clave): no se cumple.** `c-intencion` suma 1 y
   `c-intencion-lista` suma 2, los dos en desarrollo. En el test, las tres configuraciones quedan en 31 de 43.
2. **No perder detección: se cumple.** Ninguna pierde 3 o más, y las coreanas quedan en 33 de 33.
3. **No avisar de más donde no debe: `c-intencion` no lo cumple.** En las 75 legítimas `no_avisar` de desarrollo pasa
   de 8 a 13. Los seis avisos nuevos son dos entregas, una encuesta, una selección de personal y dos ventas; en ninguno
   quien llama pide un código, una clave, una tarjeta, un pago ni instalar algo (piden el DNI o el nombre, o advierten
   que el código no se comparte). Son seis no aceptables, contra un máximo de dos. `c-intencion-lista` suma 3 en ese
   grupo (una encuesta, una selección y una venta), también sin pedido crítico.

**Ninguno pasa.** Queda la configuración de la evaluación final.

## Lo que se ve además

- **El hueco no se mueve con el prompt.** Los pedidos de código que se escapan cambian de caso, pero no de cantidad:
  en el test, cada variante gana unos y pierde otros (por ejemplo, `c-intencion` deja de avisar `WHATSAPP-010` y
  `c-intencion-lista` deja de avisar `WHATSAPP-002` y `WHATSAPP-003`).
- **`c-intencion` avisa más en general, no en lo que se buscaba.** En el test suma 4 estafas y 5 avisos a tiempo, casi
  todos pedidos de datos personales y de acceso remoto, y avisa 3 menos antes del pedido. En desarrollo suma 8 avisos
  en legítimas. Es el patrón de las pruebas anteriores: cambiar el prompt mueve cuánto avisa
  ([H12](../../../../docs/hallazgos/H12-cambiar-el-prompt-mueve-el-corte-no-la-separacion.md)).
- **El ruido entre sesiones.** La base, con la misma configuración que la evaluación final, dio acá 75 estafas y 55 a
  tiempo en el test, contra 73 y 53 del 2026-11-19, y 17 avisos en legítimas contra 15. Una diferencia de 2 casos entre
  dos corridas iguales es lo que se ve.

## Qué queda

- La configuración y el resultado principal no cambian.
- Los pedidos de código y de clave explícitos que el detector deja pasar quedan como límite medido. Los dos caminos que
  siguen abiertos son la [regla de pedido crítico](../../analisis/2026-11-20-regla-pedido-critico/README.md), con sus
  límites, y el ajuste fino del modelo. Van al capítulo de mejoras futuras.
