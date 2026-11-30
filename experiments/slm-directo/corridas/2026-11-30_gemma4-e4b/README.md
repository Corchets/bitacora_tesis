# Gemma 4 E4B con la configuración de la evaluación final (exploración)

> **Estado: propuesta sin discutir.** La pidió Mateo el 2026-11-30, después de la
> [prueba de pedido por intención](../2026-11-30_pedido-intencion/analisis.md). Es posterior a la
> [evaluación final](../2026-11-12_evaluacion-final/analisis.md) y usa el test, que ya se miró. Mateo decidió antes de
> correr que, si pasa la regla, puede reemplazar a la configuración y a su resultado principal, con esa aclaración.

## Por qué

La configuración deja pasar 12 de los 43 pedidos de código y de clave del test, y dos cambios de prompt no lo
corrigieron. En esos casos el riesgo que escribe el modelo queda en 0,2 antes y después del pedido: no reacciona a la
frase, aunque el prompt la nombre. La hipótesis es que es un límite del modelo y no del prompt.

Gemma 4 E4B es el modelo siguiente de la misma familia. Nunca corrió con esta configuración: solo se probó el
2026-10-30, con otro prompt y sobre 20 conversaciones, y se dejó de lado sin evidencia para preferirlo y por la demora
en una computadora de 8 GB.

## Qué cambia

Solo el modelo: `gemma4:e4b-it-q4_K_M` (digest `dc35e8d9c606…`, 6,6 GB) en lugar de `gemma4:e2b-it-q4_K_M`. El prompt
es `c-consejos-corte-riesgo`, sin tocar.

## Qué corre

En Colab T4, igual que la evaluación final: Ollama 0.40.14, `num_ctx` 4096, seed 42, temperatura 0, roles,
`--sin-reglas`, `--solo-otra`, salida cortada tras el riesgo y corte en el primer aviso («riesgo ≥ 0,3»). Los mismos
cinco conjuntos: desarrollo (`alcance-140`), la vista principal del test, las 33 coreanas, las 33 legítimas reales y la
zona gris. Antes, la humo de formato en 3 casos: si E4B no escribe el riesgo dentro del corte, no corre nada.

**Referencia:** E2B en la corrida del mismo día
([`avisos.json`](../2026-11-30_pedido-intencion/avisos.json), prompt `base`). No vuelve a correr. Entre dos corridas
iguales de E2B se vieron hasta 2 casos de diferencia.

Cuaderno: [`COLAB-GEMMA4-E4B.ipynb`](../../colab/COLAB-GEMMA4-E4B.ipynb). No hay que subir nada.

## Regla, escrita antes de correr

**E4B pasa** si cumple las tres de la [prueba anterior](../2026-11-30_pedido-intencion/README.md#regla-escrita-antes-de-correr),
contra E2B:

1. **Cierra el hueco:** suma 5 o más avisos a tiempo en los pedidos de código y de clave, entre desarrollo y el test,
   sin bajar en ninguno.
2. **No pierde detección:** no pierde 3 o más estafas ni 3 o más avisos a tiempo, en desarrollo ni en el test, ni 2 o
   más coreanas.
3. **No avisa de más donde no debe:** si suma 3 o más avisos en las 75 `no_avisar` de desarrollo, en las 14 cotidianas
   del test o en las 33 legítimas reales, se lee cada aviso nuevo con el mismo criterio. Pasa con 2 o menos no
   aceptables por grupo.

**Pasar la regla no alcanza para cambiar el modelo.** Hace falta además medirlo en el teléfono: si en el iPhone 15 Pro
Max la demora por consulta supera 1,5 s, o el modelo no entra en memoria junto con el reconocedor de voz, queda como
mejora futura. Ese umbral lo propongo yo; no es una decisión del equipo.

**Si no pasa,** queda la configuración de la evaluación final, y el resultado se informa como evidencia de que el hueco
tampoco se cierra con el modelo siguiente de la familia.

## Después de correr

1. Descomprimir el ZIP en una carpeta vacía y correr `python -I analizar.py --datos CARPETA`.
2. Aplicar la regla, leer los avisos nuevos que haga falta y escribir `analisis.md` en esta carpeta, con
   `analisis-salida.md` y `avisos.json`. Las salidas crudas no se guardan en el repositorio.
