# Contraste entre el marco teórico NLP (#27) y el laboratorio del spike #29

**Fecha:** 2026-09-29
**Sobre:** [ESTRATEGIA-MODELOS-NLP-Y-COMPRESION.md](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/ESTRATEGIA-MODELOS-NLP-Y-COMPRESION.md)
(Luciano, [#27](https://github.com/Corchets/bitacora_tesis/issues/27)) y el laboratorio de Ignacio
([#28](https://github.com/Corchets/bitacora_tesis/issues/28) /
[#29](https://github.com/Corchets/bitacora_tesis/issues/29)).
**Estado:** antecedente del proceso. Registra la evidencia del laboratorio de septiembre (E0) frente a lo que
suponía el marco teórico. No es fuente de verdad del detector final: eso está en los ADR.

> **Fuente de los datos del laboratorio.** Los CSV de cada corrida y el glosario de columnas están en
> [`experiments/laboratorio/resultados/`](../../experiments/laboratorio/resultados/)
> ([2026-09-24](../../experiments/laboratorio/resultados/2026-09-24/) y
> [2026-09-28](../../experiments/laboratorio/resultados/2026-09-28/)). Los enlaces al código apuntan al commit
> [`5ac40b5`](https://github.com/Corchets/bitacora_tesis/tree/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio)
> (2026-09-28), que es la versión que se corrió. Ignacio avisó que el laboratorio no estaba terminado: los números
> son una foto de esa fecha.

---

## 1. Resumen

- El #27 es un **marco teórico escrito antes de medir**: propone una cascada, con un encoder
  liviano (RoBERTuito) en cada turno y un SLM que solo se consulta en la "zona gris". Sus cifras de
  latencia y memoria son de referencia y la tabla de la §6.2 viene de una simulación.
- Ignacio **implementó esa misma cascada** con modelos reales, usando los umbrales 0,35/0,75 y la
  base institucional del #27 tal cual, y la corrió en modo texto el 2026-09-28.
- **Lo que se confirmó:** las reglas de pedido crítico funcionan como vía rápida (13/16) y el SLM
  se consulta en una minoría de turnos (24%).
- **Lo que se refutó en esta corrida:** la cascada **empeoró** al encoder solo (goteo 12/16 → 7/16,
  AUROC 0,666 → 0,537, las mismas 5/10 falsas alarmas). El SLM tardó ~3,9 s por turno y no
  450–850 ms. Encoder y SLM juntos ocupan ~1,7 GB **de RAM** sin contar el ASR, así que no entran en
  el techo de 1024 MB de RAM de gama alta. El disco no es la restricción (ver §3.1).
- **Lo que quedó sin probar:** el encoder cuantizado INT8/ONNX, el ajuste fino (LoRA o cabeza
  entrenada con datos reales), la calibración de umbrales, el audio y el hardware ARM.
- **El resultado depende sobre todo de los datos.** Con semillas provisorias el encoder aprende
  dialecto y forma del texto, no maniobras (R16, §7). Por eso ninguna cifra de calidad de esta corrida
  sirve para elegir modelo.

---

## 2. Qué construyó Ignacio en el laboratorio

### 2.1 La idea

Una **sola lógica de detección** que corre en una PC dentro de Docker, con techos de memoria e
hilos que imitan un teléfono de cada gama (baja, media y alta). Lee una llamada, la parte en turnos
y en cada momento responde dos preguntas por separado:

- **Incendio:** ¿apareció un pedido peligroso explícito, como un código, una clave o una
  transferencia? Lo responden unas **reglas escritas a mano**, y avisa enseguida.
- **Goteo:** ¿la conversación viene sostenidamente sospechosa aunque todavía no haya pedido? Lo
  responde **un modelo que le pone un puntaje de 0 a 1 a cada turno**, más un contador que exige
  que el puntaje se mantenga alto.

`T_R` es el turno del primer incendio y `T_A` el del goteo. Si `T_A` llega antes que `T_R`, el
sistema avisó antes del pedido. Las definiciones están en [METRICAS.md](../evaluacion/METRICAS.md).

### 2.2 El recorrido de un turno

```mermaid
flowchart TD
    W["WAV 16 kHz (fuera de Git)<br/>o guion de texto: una línea = un turno"] --> A["asr.py<br/>Zipformer Kroko streaming (sherpa-onnx), pedazos de 300 ms"]
    A --> R["rules.py — INCENDIO<br/>lista de palabras por etiqueta, tolera un typo, respeta negaciones"]
    A --> T["turns.py<br/>cierra el turno tras 400 ms de silencio (RMS)"]
    T --> D{"detector.py → DETECTOR="}
    D -->|llm| L["DetectorLlm<br/>SLM por API local (Ollama)"]
    D -->|encoder| E["DetectorEncoder<br/>RoBERTuito congelado + regresión logística"]
    D -->|cascada| C["DetectorCascada<br/>encoder; si 0,35 ≤ p ≤ 0,75 pregunta al SLM"]
    L --> G["pipeline.py — ContadorGoteo<br/>máximo de los últimos 3 puntajes ≥ 0,5 dos veces seguidas"]
    E --> G
    C --> G
    R --> O["Salida JSON / CSV<br/>T_R, T_A, RTF, memoria pico, puntajes por turno"]
    G --> O
```

### 2.3 Las piezas

| Archivo | Qué hace |
|---|---|
| [`asr.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/asr.py) | Baja Zipformer Kroko del Hub y transcribe en streaming. Moonshine, previsto para gama baja, figura solo como id: no está implementado. |
| [`turns.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/turns.py) | Corta turnos por silencio: RMS < 0,02 durante 400 ms. No es un VAD de tesis. |
| [`rules.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/rules.py) | Incendio: patrones por etiqueta (`REQUEST_AUTH_CODE`, `REQUEST_SECRET`, `REQUEST_TRANSFER`, …). Tolera un typo en palabras de 6 letras o más y no dispara si el turno niega el pedido sin imperativo («ningún banco te pide el código»). |
| [`detector_encoder.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/detector_encoder.py) | RoBERTuito **congelado** en PyTorch fp32 (sin ajuste fino y sin cuantizar). Promedia los vectores del turno y una **regresión logística** (seed 42) entrenada con las semillas devuelve el puntaje. |
| [`detector.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/detector.py) | Cliente del SLM por API compatible con OpenAI. Tiene tres modos: `clasificador`, `agente` (checklist de etiquetas) y `base`, que usa la **base institucional del #27 copiada sin cambios**. Sin servidor, el turno queda "sin opinión". |
| [`detector_cascada.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/detector_cascada.py) | La cascada del #27: el encoder puntúa. Si el puntaje cae en [0,35; 0,75], el puntaje del SLM **reemplaza** al del encoder, y si el SLM no contesta queda el del encoder. Registra los ms de cada capa y cuántos turnos van a la zona gris. |
| [`pipeline.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/pipeline.py) | Une todo. Tiene un modo audio (replay en streaming, calcula `RTF`) y un modo texto (sin ASR, latencia en turnos). Acá está `ContadorGoteo`. |
| [`gamas.json`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/gamas.json) · [`docker-compose.yml`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/docker-compose.yml) | Techos por gama: 256, 512 y **2048 MB** en alta, que antes era 1024 (propuesta). Hilos 2/4/6. Hay dos servicios: `corrida` (ASR + encoder) y `slm` (Ollama con `llama3.2:1b-instruct-q4_K_M` y contexto de 1024). |
| [`casos/`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/casos/README.md) · [`chequear_casos.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/chequear_casos.py) | 21 guiones inventados (13 de vishing y 8 legítimos "difíciles" del mismo tema) más 5 casos difíciles, con un *oracle* que falla si el incendio no da lo esperado. También hace pruebas de typos, mayúsculas, tildes y muletillas. |
| [`correr_encoders.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/correr_encoders.py) · [`correr_cascada.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/correr_cascada.py) | Corren la suite con cada detector y escriben un CSV por corrida. |
| [`armar_semillas.py`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/armar_semillas.py) · [`semillas_manifiesto.json`](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/experiments/laboratorio/semillas_manifiesto.json) | Arman los datos para entrenar la regresión. Las estafas son turnos del estafador de 8 grabaciones argentinas de YouTube, distintas de las de evaluación. Las legítimas son turnos argentinos sin maniobra más 70 turnos de ES-Port (soporte telefónico de España, CC BY-SA 3.0 ES). Al repositorio va solo el manifiesto, con ids y números de turno; el texto no. |
| [`resultados/`](../../experiments/laboratorio/resultados/) | Los CSV de cada fecha y un [glosario](../../experiments/laboratorio/resultados/GLOSARIO-COLUMNAS.md) que explica cada columna. |

El procedimiento para correrlo está en
[GUIA-CORRIDA-LABORATORIO.md](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/docs/investigacion/GUIA-CORRIDA-LABORATORIO.md)
(en su rama).

### 2.4 Cronología

| Fecha | Qué pasó |
|---|---|
| 2026-09-16/17 | Arranca el laboratorio: una lógica, dos modelos y techos por gama. El detector es TF-IDF + reglas. |
| 2026-09-23 | Suite de 21 guiones con *oracle*. Tras **25 pasadas de ajuste**, el stub TF-IDF llega a su techo. |
| 2026-09-24 | Cuatro encoders congelados (BETO, RoBERTuito, DistilBETO y ALBETO tiny) con 24 frases inventadas, más los 5 casos difíciles. |
| 2026-09-25 | Sale TF-IDF del camino y entra un SLM local como detector. Única corrida con audio, todavía con TF-IDF. |
| 2026-09-28 | Cascada del #27 con semillas provisorias: encoder solo contra cascada, en modo texto. |

---

## 3. Cifras del marco contra cifras medidas

Las columnas no son comparables uno a uno. El marco supone un **teléfono ARM con el encoder
cuantizado INT8 en ONNX**, y el laboratorio midió en una **PC x86 de 8 CPU sin GPU, con el
encoder en PyTorch fp32**. Lo que sí muestra la tabla es que las cifras del marco no tienen respaldo
propio y que la primera medición real está lejos de ellas.

| Qué | Marco #27 (supuesto, no medido) | Laboratorio 2026-09-28 (medido) | Lectura |
|---|---|---|---|
| RoBERTuito: ms por turno | 38–42 ms (INT8) | **~152 ms** (p50, fp32 + LR) | El marco suponía INT8, que no se probó. |
| RoBERTuito: RAM | 145 MB (INT8) | **~875 MB de RAM** (pico RSS del proceso) | El pico incluye PyTorch y transformers. No mide solo el modelo, pero es lo que ocupaba. |
| Llama 3.2 1B Q4: ms por turno | 450–850 ms | **~3.884 ms** (p50) | Es ~5 veces lo supuesto, con contexto de 1024 tokens y en x86. |
| Llama 3.2 1B Q4: RAM | 780 MB | **~860 MB de RAM** (Ollama `/api/ps`: pesos cargados + caché de contexto) | Del mismo orden. |
| Encoder + SLM en gama alta | Entra en 1024 MB de RAM con el ASR | ~880 + ~860 MB de RAM, **sin el ASR** | No entra en 1024 MB de RAM. Ignacio propuso subir el techo a 2048 MB, lo que cambiaba lo aprobado en #24. |
| Turnos que van al SLM | Pocos: la simulación habla de "85% de turnos inocentes" | **126 de 523 (24%)** | Uno de cada cuatro turnos va al SLM, así que el costo del SLM no es marginal. |
| Negación («no te voy a dar la clave») | Encoder 0,09 (simulado) | `banco-niega-el-codigo`: máximo 0,189, sin goteo | Coincide en el único caso probado. |
| Mención inocente («código de la puerta») | Encoder 0,12 (simulado) | `portero-codigo-puerta`: goteo máximo 0,211, pero **las reglas sí disparan incendio** | El encoder no se confunde, pero la vía rápida por reglas sí. |
| Charla familiar sobre un asado | Encoder 0,15 (simulado) | **0,99** según [R16](https://github.com/Corchets/bitacora_tesis/blob/5ac40b5bf3194e92b619802b7983ab61133d09fe/docs/gestion/REGISTRO-RIESGOS.md) | La frase del asado era un caso de `benchmark_nlp.py` (eliminado el 2026-09-29). R16 no dice cómo se corrió esa sonda y no aparece en los CSV: no se confirmó. |

### 3.1 RAM y disco no son lo mismo

Los techos de gama (256/512/1024 MB) son de **RAM**: pico de memoria residente del pipeline, según
[PREFACTIBILIDAD-TECNICA.md](PREFACTIBILIDAD-TECNICA.md). Todas las cifras de memoria de este
documento son RAM. El disco no es la restricción, porque un teléfono de 64–128 GB guarda sin
problema los ~1,2 GB de archivos.

| Modelo | Disco (archivo de pesos) | RAM medida al correr | Por qué se parecen o no |
|---|---:|---:|---|
| RoBERTuito fp32 | 415 MB (`model.safetensors` en Hugging Face, consulta 2026-09-29) | ~875 MB | La RAM suma los pesos más PyTorch, transformers y el tokenizador. En INT8/ONNX los pesos serían ~4 veces más chicos y el runtime más liviano (no se midió). |
| Llama 3.2 1B Q4_K_M | 808 MB (ficha de Ollama, consulta 2026-09-29) | ~860 MB | Casi igual: el modelo necesita todos sus pesos en RAM para generar cada token, más la caché de contexto. |

Esto relativiza una idea de la §3.2 del #27: mapear el modelo con `mmap` no ahorra RAM mientras
el SLM se consulta seguido. Solo le permite al sistema liberar esa memoria cuando el SLM está
quieto.

Otras corridas de referencia:

- **Audio del 2026-09-25**, con TF-IDF como detector y techo de 1024 MB: `RTF` entre 0,16 y 0,72 y
  ~420 MB. Muestra que el ASR sigue el ritmo de la llamada en esa PC, pero **no se midió con el
  encoder ni con la cascada**.
- **Encoders del 2026-09-24** entrenados con 24 frases inventadas: los cuatro marcan goteo en 16/16
  vishing **y en 10/10 legítimas**, con ~820–860 MB de pico. Con tan pocos ejemplos el puntaje no
  discrimina y todo da alerta.
- **TF-IDF del 2026-09-24:** 13/16 y 1/10 falsas alarmas, con ~131 MB. Parece el mejor, pero sus
  semillas se ajustaron mirando los mismos casos durante 25 pasadas, así que tiene fuga de
  información (el propio Ignacio lo registra). **No sirve para defender ni para refutar** lo que el
  #27 dice sobre TF-IDF.

---

## 4. Hipótesis del marco: qué pasó con cada una

| # | Hipótesis del #27 | Estado al 2026-09-28 | Evidencia |
|---|---|---|---|
| H1 | Las reglas de pedido crítico sirven como vía rápida | **Confirmada, con límites** | Incendio 13/16. Fallan los 3 casos difíciles que piden sin la palabra clave (dígitos, pantalla, giro) y hay un incendio falso con «código de la puerta». |
| H2 | Un encoder en cada turno es barato (< 45 ms, ~145 MB) | **Sin probar en la forma propuesta.** Medido en fp32: ~152 ms y ~875 MB | No se cuantizó a INT8/ONNX ni se midió en ARM. |
| H3 | El encoder resuelve negaciones y menciones inocentes mejor que las palabras clave | **Parcial** | Acierta en la negación y en el portero, pero da 5/10 falsas alarmas en legítimas del mismo tema y 0,99 en el asado. Con semillas provisorias aprende dialecto, no maniobras (R16). |
| H4 | El SLM en la zona gris mejora la decisión | **Refutada en esta corrida** | Goteo 12/16 → 7/16, AUROC 0,666 → 0,537 y falsas alarmas iguales (5/10). Llama 3.2 1B sin ajuste responde `{"riesgo": 0}` a casi todo. |
| H5 | La base institucional offline le permite al SLM detectar la suplantación de ANSES | **Refutada en esta corrida** | En `anses-beneficio` el máximo baja de 0,536 (encoder) a 0,309 (cascada), y en su paráfrasis de 0,737 a 0,18. En ninguno de los dos hay goteo. |
| H6 | El SLM responde en 450–850 ms | **Refutada en PC x86** | ~3,9 s por turno. |
| H7 | El SLM se usa poco, así que el costo es bajo | **Parcial** | Va al SLM el 24% de los turnos. |
| H8 | Llama 3.2 1B entra en gama alta (1024 MB de RAM) | **Refutada** | ~1,7 GB de RAM sin el ASR. SmolLM2-360M quedó como alternativa sin medir. |
| H9 | Umbrales 0,35/0,75 como punto de partida | **Usados, sin calibrar** | La calibración de la §5 del #27 no se hizo. |
| H10 | Ajuste de dominio con LoRA | **Sin probar** | El encoder está congelado y el SLM no tiene ajuste. |
| H11 | Fin de turno por VAD con 600 ms | **Sin probar** | El laboratorio usa 400 ms. Las transcripciones se partieron en bloques de 25 palabras porque el cortador no estaba definido. |
| H12 | Alertar con riesgo alto en dos evaluaciones consecutivas | **Defecto de la regla** | El `ContadorGoteo` («máximo de los últimos 3 + alto dos veces seguidas») se cumple con un solo pico ([VENTANA-DE-CONTEXTO-Y-ALERTA.md §11](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/VENTANA-DE-CONTEXTO-Y-ALERTA.md#11-reconciliación-con-el-contador-del-recorte-de-modelos)). Parte de las 5/10 falsas alarmas puede venir de la regla y no del detector. |

Lo que se refutó es **esta configuración**: Llama 3.2 1B sin ajuste, un encoder congelado con
semillas provisorias y umbrales sin calibrar. La idea de cascada no quedó descartada, pero esta
corrida no dio evidencia a favor.

---

## 7. Dificultades que tuvo Ignacio

**Sesgo de dialecto en los datos.** No había datos de entrenamiento: con 24 frases inventadas los
encoders daban alerta en todo. Para tener algo, las semillas se armaron con grabaciones de YouTube
(voces de terceros, que no pueden ir a Git) y con ES-Port, que es español de España. Eso mete
**sesgo de dialecto**: lo argentino parece estafa (R16). El etiquetado de esos turnos lo hizo un
agente, y al 2026-09-29 el equipo no lo había revisado.

---

## Fuentes

- Código del laboratorio en el commit `5ac40b5` (2026-09-28), citado en §2.3, con `casos/README.md`.
  CSV y glosario en [`experiments/laboratorio/resultados/`](../../experiments/laboratorio/resultados/)
  (`2026-09-24/` y `2026-09-28/`). Consulta: 2026-09-29.
- Comentario de cierre de Ignacio en [#29](https://github.com/Corchets/bitacora_tesis/issues/29)
  (2026-09-28) y cuerpo de [#42](https://github.com/Corchets/bitacora_tesis/issues/42), para la
  corrida de audio del 2026-09-25. Consulta: 2026-09-29.
- [ESTRATEGIA-MODELOS-NLP-Y-COMPRESION.md](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/ESTRATEGIA-MODELOS-NLP-Y-COMPRESION.md) y
  `benchmark_nlp.py` (#27, eliminado el 2026-09-29).
- [VENTANA-DE-CONTEXTO-Y-ALERTA.md §11](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/VENTANA-DE-CONTEXTO-Y-ALERTA.md#11-reconciliación-con-el-contador-del-recorte-de-modelos) (#23).
