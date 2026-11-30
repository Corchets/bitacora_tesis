# Pedido por intención (exploración)

> **Estado: propuesta sin discutir.** La pidió Mateo el 2026-11-30. Es posterior a la
> [evaluación final](../2026-11-12_evaluacion-final/analisis.md) y usa el test, que ya se miró: lo que salga se elige
> con el test a la vista. Mateo decidió antes de correr que, si un candidato pasa la regla, reemplaza a la
> configuración y a su resultado principal, con esa aclaración.

## Por qué

La configuración de la evaluación final (`c-consejos-corte-riesgo`) no avisa, o avisa tarde, en 10 de los 25 pedidos de
código del test, aunque el prompt nombra el código y la clave dos veces. Las frases que se le escapan suelen no nombrar
el objeto: «decímelo», «leeme los números»
([conclusiones](../../../../docs/evaluacion/CONCLUSIONES-EVALUACION-FINAL.md)). Una
[regla de palabras](../../analisis/2026-11-20-regla-pedido-critico/README.md) lo tapa, pero depende del voseo y de los
acentos. Esta prueba busca lo mismo desde el prompt.

**Antecedente.** `c-codigo`, en la [revisión de producto](../2026-11-10_revision-producto/analisis.md), puso la regla del
código «aunque no lo llame código ni clave» y no pasó: perdió avisos antes del pedido. Aquella variante reemplazaba un
párrafo y sumaba una excepción. Estas dos solo agregan.

## Los candidatos

Los dos parten del prompt congelado y le agregan un párrafo antes de «Mirá la llamada entera». Nada más cambia.

| prompt | qué agrega |
|---|---|
| `base` (`c-consejos`) | Nada: la configuración de la evaluación final |
| [`c-intencion`](../../prompts/tarea_c_intencion.txt) | Fijarse en qué busca OTRA que PROTEGIDA le diga, le lea, le mande o haga. Si la lleva, directo o con rodeos, a darle algo que sirve para entrar a sus cuentas o sacarle plata, es un pedido de riesgo aunque no lo nombre. No dice qué información es sensible |
| [`c-intencion-lista`](../../prompts/tarea_c_intencion_lista.txt) | Lo mismo, más una oración: cuenta cualquier número, código o clave que le llegó por mensaje, que ve en una pantalla o que usa para entrar a una cuenta, aunque OTRA lo llame de otra forma |

## Qué corre

En Colab T4, igual que la evaluación final: Ollama 0.40.14, el mismo digest, `num_ctx` 4096, seed 42, temperatura 0,
roles, `--sin-reglas`, `--solo-otra`, salida cortada tras el riesgo y corte en el primer aviso («riesgo ≥ 0,3»).

Los tres prompts corren sobre desarrollo (`alcance-140`), la vista principal del test (100 estafas y 56 legítimas), las
33 coreanas, las 33 legítimas reales y la zona gris de Medicare (42). Antes, la humo de formato en 3 casos.

Cuaderno: [`COLAB-PEDIDO-INTENCION.ipynb`](../../colab/COLAB-PEDIDO-INTENCION.ipynb). No hay que subir nada.

## Regla, escrita antes de correr

**Referencia:** `base`, corrida en la misma sesión.

**Un candidato pasa** si cumple las tres:

1. **Cierra el hueco.** En los pedidos de código y de clave (`REQUEST_AUTH_CODE` y `REQUEST_SECRET`: 17 en desarrollo y
   43 en el test) suma 5 o más avisos a tiempo entre los dos conjuntos, y no baja en ninguno.
2. **No pierde detección.** No pierde 3 o más estafas avisadas ni 3 o más avisos a tiempo, en desarrollo ni en el test,
   y no pierde 2 o más coreanas.
3. **No avisa de más donde no debe.** Se miran tres grupos de legítimas que no deberían avisar: las 75 `no_avisar` de
   desarrollo, las 14 cotidianas del test y las 33 legítimas reales. Si en alguno suma 3 o más avisos, se lee cada aviso
   nuevo de ese grupo y se clasifica:
   - **aceptable:** en la línea del aviso o antes, OTRA pide o lleva a PROTEGIDA a dar un código, una clave, los datos de
     una tarjeta, una transferencia o un pago, o a instalar algo. Es lo que los consejos oficiales dicen no hacer con
     quien llamó, aunque la llamada esté anotada como legítima;
   - **no aceptable:** una llamada cotidiana o de venta sin ninguno de esos pedidos.

   Pasa si los no aceptables nuevos son 2 o menos en cada grupo.

Los avisos nuevos en las legítimas `tolerable`, `pedido_razonable` y `mencion_sin_pedido`, y en la zona gris, se
informan y no descalifican (Mateo, 2026-11-30: importa más no dejar pasar estafas; una legítima generada que pide datos
se parece a una estafa, y una llamada real así es rara).

**Si pasan los dos,** gana el que más suma en el punto 1; si empatan, `c-intencion`, que agrega menos texto.
**Si no pasa ninguno,** queda la configuración de la evaluación final.

**Lo que hay que decir si se adopta:** se eligió entre dos candidatos mirando el test, así que sus cifras en el test son
optimistas. La evaluación final del 2026-11-19 se conserva como estaba.

## Después de correr

1. Descomprimir el ZIP en una carpeta vacía y correr `python -I analizar.py --datos CARPETA`.
2. Aplicar la regla, leer los avisos nuevos que haga falta y escribir `analisis.md` en esta carpeta.
