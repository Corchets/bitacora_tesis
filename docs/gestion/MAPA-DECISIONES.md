# Mapa de decisiones

**Destino:** ruta sin decisiones críticas abiertas para ejecutar y evaluar el Proyecto Final de vishing.

Cada decisión debe tener una sola fuente de verdad. Cuando una decisión técnica amerite detalle, se crea un
ADR en [`docs/ingenieria/adr/`](../ingenieria/adr/) y desde aquí solo se enlaza su conclusión.
Plantilla en [PLANTILLA-ADR.md](../ingenieria/adr/PLANTILLA-ADR.md).

> **Adopción 2026-10-08 (PR #58):** se integró la consolidación de arquitectura y
> estados de decisión elaborada por Luciano en `docs/ingenieria/arquitectura-web/`.
> Su contenido sustantivo se migró a este mapa — D02 y D06 como parciales, D11
> abierta, D12 parcial, y precisiones de D03, D04, D05, D07, D08, D09, D10 y D13
> rotuladas «consolidación PR #58» — conservando en cada ficha el antecedente que
> tenía registrado. No expresa una decisión nueva del equipo: es la
> lectura consolidada que se adoptó.

## Frontera: decisiones que pueden tomarse ahora

### D01 — Completar el contrato académico

- **Pregunta:** ¿qué fecha exacta, plantilla, estilo bibliográfico, entregables
  adicionales y proceso ético aplican al grupo?
- **Tipo:** requisitos académicos.
- **Responsable:** equipo.
- **Evidencia:** [REQUISITOS-ACADEMICOS.md](../propuesta/REQUISITOS-ACADEMICOS.md).
- **Desbloquea:** D02, D03, D10 y cronograma definitivo.
- **Estado:** resuelto (2026-09-09). Defensa presencial a fines de diciembre 2026; tutor asignado; ~100 págs promedio digital; sin comité de ética universitario formal.
- **Fechas (2026-10-28):**
  todo al 90 % el 2026-11-15, todo terminado el 2026-11-30, y en la segunda semana de diciembre
  (2026-12-07 a 2026-12-11) entrega de la documentación y presentación en vivo de 20 a 30 minutos
  como máximo. Reemplaza a «fines de diciembre». Falta el día exacto.

### D02 — Definir problema, usuario y necesidad

- **Pregunta:** ¿quién necesita qué decisión o protección, en qué momento de la
  llamada y frente a qué daño?
- **Tipo:** decisión de alcance con investigación del dominio.
- **Responsable:** equipo.
- **Evidencia:** problema en cinco líneas, persona/actor y tres escenarios.
- **Bloqueada por:** ninguna (D01 resuelto).
- **Desbloquea:** D06 y requisitos.
- **Estado:** resuelta por el equipo en [PLAN-DE-TRABAJO.md §2](../propuesta/PLAN-DE-TRABAJO.md#formulación-en-cinco-líneas).

### D05 — Elegir la fuente de audio demostrable

- **Pregunta:** ¿cuál será la integración objetivo entre replay en streaming, VoIP
  controlado y micrófono/altavoz de laboratorio?
- **Tipo:** decisión técnica.
- **Responsable:** equipo.
- **Evidencia:** [ALTERNATIVAS-CAPTURA-AUDIO.md](../ingenieria/ALTERNATIVAS-CAPTURA-AUDIO.md).
- **Desbloquea:** arquitectura y requisitos del prototipo.
- **Estado:** resuelto (2026-09-09). Replay como base experimental reproducible obligatoria; llamada VoIP propia como
  integración objetivo del prototipo; PSTN universal fuera de alcance.
- **Por qué no el altavoz:** era la única forma de llevarlo a una app que cualquiera instala, pero lo descartamos.
  Con el altavoz las dos voces llegan mezcladas por un solo micrófono: no hay dos canales y no se sabe quién habla en
  cada turno, y la voz remota pierde inteligibilidad. Además es frágil: si la persona no pone el altavoz, no funciona
  nada. Preferimos apuntar a una función que venga con el teléfono y proteja a todos, en lugar de una app que alguien
  tiene que descargar.
- **Cómo seguir (consolidación PR #58):** construir el entorno de pruebas VoIP con
  conversaciones simuladas por canal — paso 0 de VENTANA §10.
- **Demo (2026-10-28):**
  el panel captura en la notebook de la persona protegida su micrófono y el canal remoto desde
  Google Meet o WhatsApp Desktop, por canal y en local. Esa es la demo de la defensa, con la
  llamada de ejemplo en tiempo real como plan B. El ensayo con dos personas por Meet quedó hecho
  (#80); falta el de sala (#86).
- **WhatsApp Desktop fuera por ahora (Luciano, 2026-10-31):** BlackHole no funcionó con WhatsApp
  Desktop y no hace falta para la demo, que queda con Google Meet por pestaña de Chrome.

Las cinco opciones con el detalle técnico se encuentran en [ALTERNATIVAS-CAPTURA-AUDIO.md](../ingenieria/ALTERNATIVAS-CAPTURA-AUDIO.md):

### D06 — Definir corpus y piloto

- **Pregunta:** ¿qué conversaciones se producirán y con qué piloto se probará el método?
- **Estado:** selección inicial resuelta. Se producirán conversaciones ficticias
  fraudulentas y legítimas comparables, interpretadas por el equipo o familiares.
- **Piloto:** 14 conversaciones iniciales, siete de cada clase, con hasta seis
  repeticiones dirigidas por problemas concretos. No fija el tamaño del corpus final.
- **Fuente:** [método y selección del piloto](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/corpus/METODO-CREACION-CORPUS.md#6-piloto)
  y [catálogo](../corpus/CATALOGO-ESCENARIOS.csv).
- **Ejecución:** [primer par #39](https://github.com/Corchets/bitacora_tesis/issues/39)
  y [piloto completo #54](https://github.com/Corchets/bitacora_tesis/issues/54).
  El piloto permite revisar escenarios, calidad de grabación, anotación y costo.
- **Condiciones operativas (acordadas el 2026-09-24, [PR #35](https://github.com/Corchets/bitacora_tesis/pull/35)):**
  participantes adultos con datos ficticios, consentimiento previo de ambos
  interlocutores, resguardo local a cargo de Mateo, sin permiso de publicar voces.
  Antes de grabar falta completar fuera de Git el domicilio y contacto reales de los consentimientos.
- **Desbloquea:** piloto del corpus.
- **Grabación (2026-10-28):**
  se pueden grabar las voces del equipo con el esquema de consentimiento entre adultos y
  resguardo local fuera de Git: las 30 frases de #94 y los 24 diálogos de
  [`GRABACIONES-ASR.md`](../../experiments/slm-directo/casos/GRABACIONES-ASR.md). Los
  consentimientos firmados y el audio siguen fuera de Git.
- **Cómo seguir:** completar y firmar los consentimientos y grabar.
- **Pendiente en D08:** tamaño y composición final, particiones y criterio de parada.
  El resguardo de los materiales se consulta en el método; no exige otro documento.

## Decisiones precisas de alcance y experimentación

### D03 — Congelar alcance y contribución

- **Pregunta:** ¿cuál es el núcleo obligatorio, cuáles son los stretch goals y qué
  queda fuera de alcance?
- **Evidencia:** [Plan de Trabajo §6](../propuesta/PLAN-DE-TRABAJO.md#6-alcance).
- **Salida:** objetivos, aporte y lista explícita de exclusiones.
- **Estado:** resuelto (2026-09-09). Núcleo obligatorio y exclusiones (no PSTN, no deepfakes, no biometría) aprobados.
- **Precisión de alcance (2026-10-04, confirmada por Mateo; lo de la agenda y la dirección
  quedó superado el 2026-11-06, ver el punto siguiente):** el detector conserva
  contexto de la llamada actual y recibe solo su contenido transcripto. Agenda,
  historial, memoria entre sesiones, reputación y dirección entrante/saliente quedan
  fuera de sus entradas. La ventana y la política de alerta siguen abiertas en D08.
- **Alcance del detector (2026-11-06, decisión del equipo; [ADR 0003](../ingenieria/adr/0003-detector-solo-en-entrantes-de-no-agendados.md),
  aceptado el 2026-11-28):** el detector corre solo en llamadas entrantes de números no agendados. La app decide si lo
  activa, y el modelo sigue recibiendo solo la transcripción. El historial, la memoria entre llamadas y la reputación
  del número siguen afuera.
- **Público (2026-10-04, confirmado por Mateo; antecedente superado por la
  consolidación del PR #58):** se registró «sin foco etario específico» y se
  retiró D12 como decisión pendiente. La participación de personas adultas en el
  corpus sigue siendo una condición de producción, no una promesa de rendimiento
  para un grupo etario. El encuadre vigente de D12 quedó parcial: ver
  [D12](#d12--encuadre-del-foco-en-adultos-mayores).
- **Contribución defendible (consolidación PR #58):** la arquitectura incremental
  documentada (capas 3 y 4 del [diseño integrado](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/DISENO-INTEGRADO.md)),
  el hueco que deja la patente de Google US 2024/0388655 A1.
- **Alternativa con modelo por API (JEV), descartada (2026-10-28):**
  no entra en la tesis como modo del sistema: la transcripción no sale del teléfono. La inferencia sigue siendo
  100 % local.
- **Modelo remoto como referencia de comparación (2026-11-28, confirmado por Mateo):** la comparación con Gemini sobre
  conversaciones de desarrollo ([H14](../hallazgos/H14-gemini-avisa-antes-con-menos-falsas-alarmas-en-desarrollo.md))
  entra en el informe como resultado exploratorio. No es un modo del sistema.
- **Cómo se presenta (2026-11-30, Ignacio Albarracin, al redactar el capítulo 8):** el 8.10 la presenta como una
  comparación, sin marca de propuesta. Se descarta por un solo motivo: el sistema dejaría de ser 100 % local y
  dependería de un tercero.
- **Cómo seguir:** toda nueva funcionalidad se contrasta contra la lista de
  exclusiones aprobada.

### D04 — Aprobar preguntas e hipótesis

- **Pregunta:** ¿qué afirmaciones se evaluarán y qué observación podría refutarlas?
- **Evidencia:** [Plan de Trabajo §5](../propuesta/PLAN-DE-TRABAJO.md#5-preguntas-de-investigación) y [PREGUNTAS-DE-INVESTIGACION.md](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/PREGUNTAS-DE-INVESTIGACION.md).
- **Salida:** PI1–PI2 aprobadas, evaluación E1 diagnóstica y E2 secundaria.
  - **2026-11-10 ([#54](https://github.com/Corchets/bitacora_tesis/issues/54)):** E1 queda fuera y se declara como límite en el [protocolo §7.2](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/evaluacion/PROTOCOLO-EXPERIMENTAL.md#72-amenazas-a-la-validez).
- **Estado:** resuelto (2026-09-09).
- **Candidata nueva (consolidación PR #58):** discutir entre los cuatro agregar
  «cuánto contexto mira el detector» como eje de PI1 (VENTANA §9).

### D07 — Aprobar taxonomía y evento crítico

- **Pregunta:** ¿qué referencia humana necesita la evaluación y cómo se anotan
  pedidos, cumplimiento y evidencia sin confundirlos con solicitudes legítimas?
- **Estado:** abierta. La referencia mínima del piloto fue acordada por Mateo el
  2026-10-04: clase por conversación, `T_R`/`T_C` cuando correspondan y evidencia
  seleccionada, sin etiquetado exhaustivo por turno. Falta probar las reglas con
  el piloto y resolver sus ambigüedades.
- **Nota del 2026-11-21:** sigue abierta. La evaluación final del 2026-11-19 corrió sin cerrarla
  ([capítulo 8, §8.3.4](../tesis/CAP-08-RESULTADOS-EXPERIMENTALES.md#834-evaluación-final)):
  - Las marcas de pedido y cumplimiento son las del generador, sin revisión humana. La anticipación se informó en
    líneas, no en segundos.
  - En el repositorio no hay una muestra común anotada por los cuatro, que es lo que pide «Para cerrar».
  - Las estafas sin pedido se informan con los dos denominadores: sobre las 100 estafas del test y sobre las 80 que
    tienen pedido.
  - El aviso no usa la histéresis de la «Selección de trabajo»: es la primera consulta con riesgo ≥ 0,3
    ([ADR 0002](../ingenieria/adr/0002-detector-gemma4-e2b-solo-con-prompt-c-premisa.md)).
  - Queda como límite declarado.
- **Para empezar:** una versión de trabajo del manual con criterios aplicables a
  los primeros casos. El piloto prueba esa versión; no necesita D07 cerrada.
- **Selección de trabajo (acuerdo del 2026-10-02, consolidación PR #58):**
  taxonomía de dos capas multi-label de seis etiquetas cada una (6+6) como
  vocabulario candidato — no la taxonomía final. `REQUEST_AUTH_CODE` incluye
  menciones de códigos; `T_C` es la referencia principal de `Preventive@δ`
  reportando ambos márgenes; `T_A` se define con histéresis (primer cruce que se
  sostiene dos actualizaciones). Queda abierta hasta probarla con el piloto y
  adjudicar ambigüedades.
- **Prioridad de revisión planteada por Luciano (2026-11-04):** comprobar si los casos
  son ambiguos o están mal construidos antes de atribuir los errores al prompt o a
  RoBERTuito. El [panel de lectura](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/experiments/slm-directo/analisis/tablero/revision-casos.html)
  expone diálogos, fichas y dudas originales. Es una hipótesis a contrastar caso por
  caso; no adjudica referencias, no da por probada la causa ni cambia D09.
- **Para cerrar:** manual probado en una muestra común por los cuatro integrantes,
  anotaciones originales conservadas y desacuerdos adjudicados.
- **Fuente:** [MANUAL-ANOTACION.md](../corpus/MANUAL-ANOTACION.md). Sus dos capas de
  etiquetas son un vocabulario candidato para fichas y explicaciones. El
  [catálogo](../corpus/CATALOGO-ESCENARIOS.csv) aporta casos para
  contrastar sus definiciones.

Las definiciones de las marcas viven en [METRICAS.md](../evaluacion/METRICAS.md).
D07 precisa cómo observar `T_R` y `T_C`; D08 fija la política que produce `T_A`.

### D08 — Congelar protocolo experimental

- **Pregunta:** ¿cómo se muestrea, divide y evalúa sin fuga de información?
- **Estado:** resuelta con límites (Mateo, 2026-11-21, al cerrar [#33](https://github.com/Corchets/bitacora_tesis/issues/33)). El protocolo quedó fijado por partes
  antes de la evaluación final del 2026-11-19, sin D07 resuelta. El detalle está en la nota del 2026-11-21, al final
  de esta ficha.
- **Estado anterior (hasta el 2026-11-21):** abierta. Puede prepararse el diseño con el piloto; se congela antes de
  la evaluación final, con D07 resuelta y una configuración elegida sobre desarrollo.
- **Salida:** composición del corpus, particiones, comparadores, política de alerta,
  métricas y criterio de interpretación definidos; test reservado y procedimiento repetible.
- **Antes de ampliar:** acordar separación de semillas y variantes en
  [#55](https://github.com/Corchets/bitacora_tesis/issues/55). Ver
  [método del corpus §9](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/corpus/METODO-CREACION-CORPUS.md#9-división-de-datos).
- **Antes del test:** congelar el protocolo en
  [#33](https://github.com/Corchets/bitacora_tesis/issues/33): unidades e instantes de evaluación, falsas alarmas,
  referencias temporales, configuración e incertidumbre a informar. Ver
  [METRICAS.md](../evaluacion/METRICAS.md#5-pendientes-para-congelar-la-evaluación).
  Las preguntas caracterizan desempeño; no requieren inventar un umbral de éxito.
- **Antecedentes:** [ventana y alerta](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/VENTANA-DE-CONTEXTO-Y-ALERTA.md)
  y [diseño integrado](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/DISENO-INTEGRADO.md) proponen mecanismos.
  Sus números sintéticos no prueban rendimiento ni congelan el protocolo.
- **Por fijar antes de medir (consolidación PR #58):** la restricción de falsos
  positivos por revisión (VENTANA §7.1: máximo de llamadas legítimas con alerta y
  acierto requerido derivado), la regla de persistencia del contador (opciones
  A/B/C en VENTANA §11), el reloj de actualización, el conteo de alertas y las
  franjas de duración.
- **Evidencia nueva disponible (2026-10-17, material de desarrollo, no test):**
  - Módulo de cálculo según `METRICAS.md` probado en [`experiments/metricas/`](../../experiments/metricas/) y evaluado sobre los 53 casos de `slm-directo` ([`experiments/metricas/salidas/2026-10-17-desarrollo/metricas.md`](../../experiments/metricas/salidas/2026-10-17-desarrollo/metricas.md)); revela alta sensibilidad a falsas alarmas en negativos difíciles (58.3 % en reglas, 62.5 % en Qwen3.5 4B, 33.3 % en 0.8B y 8.3 % en 2B).
  - Simulación incremental con cola secuencial y política de aviso único implementada en [`experiments/replay/`](../../experiments/replay/) ([#28](https://github.com/Corchets/bitacora_tesis/issues/28)), con corrida de punta a punta sobre ASR de audio sintético TTS ([`experiments/replay/corridas/2026-10-17_e2e-zipformer-reglas-sc_wa_code_01/`](../../experiments/replay/corridas/2026-10-17_e2e-zipformer-reglas-sc_wa_code_01/)).
  - Cuatro propuestas metodológicas derivadas de literatura para congelar el protocolo experimental en D08 documentadas en [`docs/investigacion/SINTESIS-ESTADO-DEL-ARTE.md §7`](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/SINTESIS-ESTADO-DEL-ARTE.md#7-qué-cambia-para-la-evaluación) ([#25](https://github.com/Corchets/bitacora_tesis/issues/25)).
  - Propuesta de protocolo experimental redactada en [`docs/evaluacion/PROTOCOLO-EXPERIMENTAL.md`](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/evaluacion/PROTOCOLO-EXPERIMENTAL.md) ([#33](https://github.com/Corchets/bitacora_tesis/issues/33)), definiendo unidades de análisis (conversación, actualización), instantes de corte y métricas operativas candidatas; corrida replay E2E evaluada con SLM directo (0.8B y 2B GGUF) sobre audio TTS mono y estéreo ([`experiments/replay/corridas/2026-10-17_RESUMEN-E2E.md`](../../experiments/replay/corridas/2026-10-17_RESUMEN-E2E.md)) y métricas formales temporales en [`experiments/metricas/salidas/2026-10-17-e2e-tts/`](../../experiments/metricas/salidas/2026-10-17-e2e-tts/).

- **Meta de trabajo propuesta (2026-10-23, Luciano Grosso):** avisar en al menos el 95 %
  de las estafas con a lo sumo 5 % de falsas alarmas en legítimas (95/5). Falta el acuerdo
  del equipo. Faltaba también decidir el denominador. Corrección del recuento (2026-11-04):
  11 de las 75 estafas de desarrollo no tienen T_R, contando `TR-12`; si no se avisa en
  ninguna de esas once, el máximo es 64/75 (85,3 %). La
  [pasada 0](../../experiments/slm-directo/analisis/2026-10-21-pasada-0/README.md)
  es el antecedente; el [recuento corregido](../../experiments/slm-directo/corridas/2026-11-04_132229_e2b-directo-150/comparacion-con-tito.md)
  incluye `TR-12`.

  Antecedente reemplazado por la meta de referencia que sigue.

- **Meta de referencia (2026-10-28):**
  avisar en el **80–85 %** de las estafas con **10–15 %** de falsas alarmas en legítimas.
  Es una idea del equipo, no un criterio de aprobación: se busca el
  mayor porcentaje posible sin ajustar el sistema solo para llegar a ese número (aclaración de
  Mateo, 2026-11-07).
  Criterio del equipo: el aviso no puede salir solo porque aparezca «código», «transferime plata»,
  «pasame el código» o «decime la contraseña» en una conversación que no es estafa. Ignacio y
  Evaristo trabajan en esas falsas alarmas. **Denominador: todas las estafas**, incluidas las que
  no tienen pedido de referencia (11 de las 75 de desarrollo, contando `TR-12`; recuento corregido el 2026-11-04).

  > **Nota del 2026-11-30:** el informe (capítulo 2, §2.6) pasa a la referencia que el equipo planteó al tutor:
  > **80 % de las estafas con a lo sumo 20 % de falsas alarmas**, priorizando la detección sobre las falsas alarmas
  > (Luciano, 2026-11-30).

- **Diagnóstico del 2026-11-04 ([comparación por caso](../../experiments/slm-directo/corridas/2026-11-04_132229_e2b-directo-150/comparacion-con-tito.md), #51/#68):**
  E2B directo avisa en 55/75 estafas con 18/75 falsas alarmas; con Tito viejo,
  51/75 y 13/75. Ambos cortan al primer aviso. Los 150 son desarrollo sin revisión
  humana; hay nueve pérdidas con T_R y diez sin T_R compartidas. Se propone
  adjudicar ambigüedades, aislar compuerta/indicio y separar desarrollo para elegir
  y comprobar mejoras. No se aprueba ninguna variante, no se reabre D09 ni se
  cambia el denominador pendiente de falsas alarmas; D07/D08 siguen abiertas.

- **Dirección solicitada por Luciano (2026-11-04):** mejorar SLM y Tito aislando
  cada cambio; conservar SLM solo como control experimental. La [matriz propuesta
  prompt × Tito](../../experiments/slm-directo/corridas/2026-11-04_132229_e2b-directo-150/comparacion-con-tito.md#matriz-para-separar-prompt-y-tito)
  combina prompt actual/nuevo con SLM solo/Tito viejo/Tito mejorado. Los candidatos,
  repeticiones, particiones y política siguen como propuesta; no se cierra D08 ni
  se cambia la configuración vigente de D09.

- **Evidencia para la política de alerta y el denominador (2026-11-05, [análisis](../../experiments/slm-directo/corridas/2026-11-04_193946_prompt-v3-a-solo-y-con-indicio/analisis.md#tanda-de-roles-qué-dejó)):**
  v4 da 55/13 con el primer aviso; simulando persistencia, 51/11 con dos alertas en la llamada y 49/8 con dos seguidas.
  El corpus v2, que es toda la reserva, da 27/46 en estafas y 6/51 en falsas alarmas. Hay 20 estafas sin pedido
  entre las 100 reservadas, así que un detector que avisa solo por pedidos no puede pasar de 80/100. Son casos ya vistos sin
  revisión humana. No se elige política ni se cambia el denominador.

- **Dirección de Luciano (2026-11-05):** no esperar una definición sobre las estafas sin pedido; informar el corpus v2 por
  separado; seguir probando con pruebas unitarias y recién después congelar la configuración. Primero pidió modificar el detector para
  avisar esas estafas. Al leer los controles planteó que, hasta donde cortan, no hay evidencia suficiente para avisar, y pidió completar
  esas llamadas en la reserva (rama `reserva-sin-cortes`). El 2026-11-07, Luciano y Mateo descartaron esa corrección: las
  estafas cortadas se escribieron así a propósito, y completarlas ajustaría el test al detector que busca pedidos ([#45](https://github.com/Corchets/bitacora_tesis/issues/45)). El [prompt v5](../../experiments/slm-directo/corridas/2026-11-05_prompt-v5-tito-sin-indicio/analisis.md) no las avisa ni le gana a v4 con una
  diferencia defendible; la candidata propuesta es v4 con roles, sin indicio y primer aviso. No cierra D07 ni D08: falta
  el acuerdo del equipo, y adoptar otro prompt implica reabrir el [ADR 0001](../ingenieria/adr/0001-parakeet-filtro-y-gemma4-e2b-con-tito-viejo.md).
- **Nota del 2026-11-21, qué quedó fijado antes del test:**
  - **Alcance:** llamadas entrantes de números no agendados
    ([ADR 0003](../ingenieria/adr/0003-detector-solo-en-entrantes-de-no-agendados.md), aceptado el 2026-11-28).
  - **Corpus y particiones:** legítimas entrantes nuevas y test aparte
    ([ADR 0004](../ingenieria/adr/0004-legitimas-entrantes-nuevas-y-test-aparte.md)). Luciano verificó las particiones el
    2026-11-11, en [#33](https://github.com/Corchets/bitacora_tesis/issues/33).
  - **Reglas para elegir:** escritas antes de correr, con la reserva mirada una sola vez
    ([ADR 0005](../ingenieria/adr/0005-reglas-de-evaluacion-escritas-antes-de-correr.md), aceptado el 2026-11-30).
  - **Política de alerta:** un aviso por llamada, en la primera consulta con riesgo ≥ 0,3
    ([ADR 0002](../ingenieria/adr/0002-detector-gemma4-e2b-solo-con-prompt-c-premisa.md)). Se consulta al cerrar cada turno de
    quien llama ([ADR 0007](../ingenieria/adr/0007-consulta-al-cerrar-cada-turno-de-otra.md)), con la salida cortada tras el riesgo
    ([ADR 0006](../ingenieria/adr/0006-salida-cortada-tras-el-campo-que-decide-y-motivo-al-avisar.md)) y el prompt
    `c-consejos-corte-riesgo` ([ADR 0008](../ingenieria/adr/0008-prompt-del-detector-c-consejos.md)).
  - **Comparadores e incertidumbre:** `v4-corte` y las reglas v1. Se informan cifras con intervalo y la comparación
    pareada, sin criterio de aprobación (Mateo, 2026-11-18; [README de la corrida](../../experiments/slm-directo/corridas/2026-11-12_evaluacion-final/README.md)).
  - **Corrida:** una pasada sobre el test, con el tag `colab/143-evaluacion-final-2`
    ([análisis](../../experiments/slm-directo/corridas/2026-11-12_evaluacion-final/analisis.md)).
- **Qué no se fijó (2026-11-21):**
  - [D07](#d07--aprobar-taxonomía-y-evento-crítico) sigue abierta: el test corrió sin referencia humana.
  - Lo de «Por fijar antes de medir» no se usó: ni la persistencia del contador, ni la restricción de falsos positivos
    por revisión, ni las franjas de duración. El aviso es el primer cruce.
  - Los márgenes en segundos no se midieron: la anticipación se informó en líneas.
  - El [protocolo experimental](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/evaluacion/PROTOCOLO-EXPERIMENTAL.md) sigue como propuesta del 2026-10-17 y no se
    reescribió con lo de arriba.
  - La referencia del control de desarrollo pasó de un punto a un rango el 2026-11-19, después de una primera pasada
    que cortó antes de tocar el test. Está declarado en el README de la corrida.

### D09 — Elegir ASR y detector

- **Pregunta:** ¿qué combinación satisface la calidad y el presupuesto de cómputo?
- **Ejecución:** [issue #51](https://github.com/Corchets/bitacora_tesis/issues/51).
- **Estado:** resuelta (Luciano por el equipo, 2026-11-03). ASR: Parakeet con corte RMS 0,8 s / 0,008
  y filtro Silero. Detector: Tito viejo como compuerta de Gemma 4 E2B. Motivo, alternativas y límites
  en [ADR 0001](../ingenieria/adr/0001-parakeet-filtro-y-gemma4-e2b-con-tito-viejo.md). Se resolvió sin
  el piloto revisado que pedía la versión anterior de esta ficha; el rendimiento se mide en el test
  reservado, con [D07](#d07--aprobar-taxonomía-y-evento-crítico) y
  [D08](#d08--congelar-protocolo-experimental) todavía abiertas.
- **Nota del 2026-11-07:** el ADR 0001 ahora fija solo el ASR. Tito se está descartando, y el detector lo fija el
  ADR 0002 ([#143](https://github.com/Corchets/bitacora_tesis/issues/143)).
- **Nota del 2026-11-10 ([#152](https://github.com/Corchets/bitacora_tesis/issues/152)):** E2B como ASR transcribe
  peor que Parakeet y más lento sobre el mismo audio TTS, y E2B escuchando directo queda afuera sin medir
  ([corrida](../../experiments/asr-local/corridas/2026-11-10_152-opcion-b-e2b-transcribe/resumen.md)).
  > **Estado: propuesta sin discutir.** Seguir con Parakeet; se decide en la reunión del equipo del 2026-11-11.
- **Nota del 2026-11-11 ([#51](https://github.com/Corchets/bitacora_tesis/issues/51)):** el detector queda fijado en el
  [ADR 0002](../ingenieria/adr/0002-detector-gemma4-e2b-solo-con-prompt-c-premisa.md): Gemma 4 E2B solo, sin Tito, con
  `c-premisa-corte-riesgo`, aviso con riesgo ≥ 0,3 y consulta solo en las líneas de OTRA. La configuración está
  elegida; el protocolo con que se corre la reserva sigue en [D08](#d08--congelar-protocolo-experimental).
- **Nota del 2026-11-18 ([#143](https://github.com/Corchets/bitacora_tesis/issues/143)):** el prompt pasa a
  `c-consejos-corte-riesgo` ([ADR 0008](../ingenieria/adr/0008-prompt-del-detector-c-consejos.md)). Lo eligió Mateo después de la revisión de
  producto, por fuera de la regla escrita antes de correr, que dejaba `c-premisa-corte-riesgo`.
- **Nota del 2026-11-21 ([#172](https://github.com/Corchets/bitacora_tesis/issues/172)):** en el teléfono el modelo genera solo el número
  del riesgo ([ADR 0009](../ingenieria/adr/0009-en-el-telefono-el-modelo-genera-solo-el-numero.md)). No cambia el prompt ni
  ningún aviso en desarrollo; la demo y Colab, con Ollama, siguen con la salida de 14 tokens.
- **Nota del 2026-11-30 (el equipo):** el modelo del detector pasa a Gemma 4 E4B
  ([ADR 0010](../ingenieria/adr/0010-el-detector-usa-gemma4-e4b.md)), después de la
  [corrida con la configuración de la evaluación final](../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b/analisis.md).
  Se eligió con el test ya mirado, y falta medirlo en el teléfono.
- **Nota posterior del 2026-11-30 (Mateo):** E4B se midió en el iPhone 15 Pro Max con Parakeet a la vez
  ([corrida](../../experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/analisis.md)). Con las opciones por
  defecto de `llama-server` la app se cayó ([H15](../hallazgos/H15-opciones-por-defecto-de-llama-server-tiran-la-app-con-e4b.md));
  con `--cache-ram 0 --ctx-checkpoints 8` cumplió la regla escrita antes de medir. Mateo aceptó seguir con E4B con
  esas opciones ([ADR 0011](../ingenieria/adr/0011-en-el-telefono-llama-server-sin-cache-de-prompts-y-8-checkpoints.md)).
- **Salida:** ASR, detector y configuración elegidos según errores de transcripción,
  detección, falsas alarmas, tiempos y memoria, con límites del hardware medido.
- **Línea base:** reglas solas, también como respaldo sin modelo de la demo.
- **Detector de la demo (Luciano, 2026-11-02):** el panel ofrece Gemma 4 E2B o E4B con Tito viejo,
  por la [matriz #101](../../experiments/slm-directo/corridas/2026-10-30_112956_101_informe_101.md).
  La matriz es exploratoria y sin audio. Antecedente de la resolución del 2026-11-03.
  Desde el 2026-11-03 el panel ofrece solo Gemma 4 E2B con Tito viejo, o reglas (Luciano).
- **Material para consultar cuando corresponda:**
  [recorte inicial de modelos](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/PRIMERA-INVESTIGACION-MODELOS.md),
  [estrategia NLP](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/ESTRATEGIA-MODELOS-NLP-Y-COMPRESION.md) y
  [contraste con el laboratorio](../investigacion/CONTRASTE-NLP-TEORIA-Y-LABORATORIO.md).
  Son antecedentes de candidatos y pruebas, no requisitos nuevos. La comparación
  debe declarar qué código y datos reutiliza y qué cambió.
- **Preparación delegada por el usuario (2026-10-29):** el usuario aprobó las veinte
  conversaciones de #101 y delegó resolver los parámetros técnicos sin nuevas
  aprobaciones genéricas. [Preparación operativa](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/experiments/slm-directo/DATOS-TITO.md#preparación-técnica-delegada--2026-10-29):
  particiones por ID/hash, historial acumulado como entrada principal del Tito nuevo,
  búsqueda acotada y supervisión IA explícita para desarrollo. #98–#102 actualizados
  en GitHub. La auditoría semántica entre fuentes y las etiquetas de prefijos siguen
  siendo trabajo técnico antes de entrenar; no se fabrican revisiones humanas ni se
  habilita el protocolo final por esta delegación. D07/D08/D09 siguen abiertas.
- **Plan exploratorio acordado con el usuario (2026-10-26):** Tito como filtro
  que activa al SLM ante sospecha, con contexto completo e indicio falible; ocho
  conversaciones de desarrollo, todos los SLM previamente ejecutados y umbral
  inicial 0,5. [Plan y matriz exacta en ARQUITECTURA §7](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/ingenieria/ARQUITECTURA.md#7-plan-de-experimento-tito-como-filtro-de-consulta-al-slm).
  Especificación publicada en [#68](https://github.com/Corchets/bitacora_tesis/issues/68)
  con `ready-for-agent`, asignada a Ignacio; punto principal de prueba confirmado
  por el usuario. Descomposición aprobada y publicada en seis subissues de #68,
  con bloqueos nativos; primera entrega [#69](https://github.com/Corchets/bitacora_tesis/issues/69).
  Sin entrenamiento ni corridas nuevas; no cierra D09 ni reabre automáticamente
  los issues históricos retirados.
- **Antecedentes del laboratorio (spike #29, medidos con semillas provisorias con
  sesgo de dialecto — no cierran D09):** la cascada RoBERTuito+LR→SLM (zona gris
  0,35–0,75) no mejoró al encoder solo en la corrida del 2026-09-28 (goteo
  12/16→7/16, AUROC 0,666→0,537, mismas 5/10 falsas alarmas) y no entra en el
  presupuesto de 1024 MB junto al SLM (~1,7 GB sin ASR). Candidatos de trabajo
  propuestos en aquel recorte: Moonshine tiny-es en gama baja y Zipformer Kroko ONNX en media/alta
  para ASR; SLM local directo (p. ej. Llama-3.2-1B) como detector. Zipformer fue retirado de la
  selección activa el 2026-10-29 (ver actualización debajo). La
  recomendación del laboratorio de retomar datos reales para encoder y cascada
  (#41/#42) está retirada como `not_planned` en GitHub: revivirla exige una
  replanificación acordada; se evalúa como alternativa en #51, no como tarea abierta.
- **Gama objetivo propuesta (2026-10-23, Luciano Grosso):** teléfonos de gama alta, con
  iPhone 16 o posterior, Samsung de gama alta y equivalentes de otras marcas como referencia
  de hardware. Reemplazaría a la gama media de 6–8 GB de
  [PREFACTIBILIDAD-TECNICA.md](../investigacion/PREFACTIBILIDAD-TECNICA.md), que no se modificó
  hasta que haya acuerdo. iOS sigue [fuera de alcance](#fuera-de-alcance-provisional) como
  plataforma: el iPhone sirve de referencia de la gama, no de destino de la demo. Si el único
  detector que llega a la meta no entra en esa gama (el 9B `q4_K_M` pesa 6,6 GB sin ASR ni
  caché), se documenta como techo de referencia y se elige el mejor que sí entra.

  > **Estado: propuesta sin discutir.** La RAM y los límites de memoria por app de cada
  > modelo de teléfono deben citarse de fuente del fabricante antes de usarse en la tesis.

- **RoBERTuito:** queda como antecedente del spike #29 (no mejoró al encoder solo).
- **Gama de referencia (2026-10-28):**
  la gama más alta de teléfonos disponible a la fecha, sin escatimar recursos; la optimización
  para gamas menores queda para después. Confirma la propuesta anterior; sigue pendiente citar la
  RAM del fabricante y reemplazar la gama media de
  [PREFACTIBILIDAD-TECNICA.md](../investigacion/PREFACTIBILIDAD-TECNICA.md).

- **Evidencia nueva disponible (2026-10-17, material de desarrollo, no test):**
  - ASR local repetible en [`experiments/asr-local/`](../../experiments/asr-local/) ([#19](https://github.com/Corchets/bitacora_tesis/issues/19)) con Zipformer Kroko (streaming, RTF 0.10–0.17, RSS ~357–423 MB, WER 4.35–5.00 % sobre audio TTS de humo) y Faster-Whisper base (lotes, RTF 0.27, WER 17.39 % con pérdida de dígitos "cero"); la corrida de entrega espera audio humano de #39.
  - Ensayo SLM local directo en [`experiments/slm-directo/`](../../experiments/slm-directo/) ([#50](https://github.com/Corchets/bitacora_tesis/issues/50)) sobre 53 casos de texto con Qwen3.5 (0.8B, 2B, 4B); en CPU con 2 hilos la latencia p50 sube a 3.9 s (0.8B) y 8.2 s (2B), superando el presupuesto de tiempo real. Corridas completas comparadas frente a reglas en [`experiments/metricas/salidas/2026-10-17-desarrollo/metricas.md`](../../experiments/metricas/salidas/2026-10-17-desarrollo/metricas.md).
  - **2026-10-28 (voz real, sin referencia):** Zipformer Kroko transcribe mal la voz de Luciano en el panel. Parakeet TDT 0.6B v3 int8 (`sherpa-onnx`, por frases con borrador cada 0,5 s) se ve mejor en 4 llamadas reales, con ~1,0–1,2 GB de RSS y palabras inventadas en inglés ante ruido; Whisper large-v3-turbo no sirve para vivo. Ambos ASR se eligen en el panel. El 2026-10-29 se agregó un filtro para los borradores en inglés ([§9.1](../../experiments/asr-local/PLAN-VOZ-REAL.md#91-el-borrador-sale-en-inglés-y-después-se-corrige-2026-10-29)). **Estado: propuesta sin discutir**; no cambia el candidato de D09 ([detalle](../../experiments/asr-local/PLAN-VOZ-REAL.md#9-zipformer-anda-mal-con-voz-real-probamos-parakeet-2026-10-28)).
  - **2026-10-29 (Luciano Grosso):** Zipformer Kroko queda como antecedente histórico, retirado de la selección activa por los errores observados con su voz; se conservan código y corridas para reproducción. Parakeet sigue en prueba, sin seleccionar reemplazo ni cerrar D09. La [auditoría de VAD y preaudio](../../experiments/asr-local/PLAN-VOZ-REAL.md#10-auditoría-de-vad-preaudio-y-comparación-de-modelos-2026-10-29) confirma RMS y preaudio de hasta 300 ms en el motor por frases; no hay Silero en esa ruta ni medición móvil de batería. El valor por defecto del panel sigue siendo Zipformer: la retirada documental no modifica el arranque del software.
  - **2026-10-30 (Luciano Grosso):** el corte de Parakeet se define comparando en diálogos reales dos opciones: Silero solo (0,9 / 0,3 s) y el RMS 0,8 s / 0,008 con filtro Silero. Sale de las mediciones con voz real del [§12.7–§12.8](../../experiments/asr-local/PLAN-VOZ-REAL.md#128-toma-4-audio-nuevo-para-las-mezclas-y-silero-solo-2026-10-30): con lectura rápida, Silero solo da WER 13,4 % contra 17,0 % del RMS, y el filtro da el mismo texto que el RMS sin transcribir ruido. Hasta esa comparación no cambian los valores por defecto (RMS 0,8 s / 0,008 en «Probar el ASR», 0,9 s / 0,003 en la llamada) ni se cierra D09 ([cómo se graba y se decide](../../experiments/asr-local/PLAN-VOZ-REAL.md#129-dos-candidatos-para-comparar-en-diálogos-reales-2026-10-30)).
  - **2026-11-02 (voz real, 9 llamadas guionadas por Meet con dos voces, no es rendimiento):** Parakeet con Silero solo (A) y con RMS 0,8 s / 0,008 y filtro Silero (B), con Gemma 4 E2B: aviso en las 7 estafas y ninguno en las 2 legítimas, con las dos. Sobre el mismo audio, B da WER 25,6 % y A 32,8 %, 127 y 205 segmentos para 129 frases, y A saca la frase final 0,75 s antes y mete más palabras en otro idioma. E2B no cumple los 2 s de #84: mediana de 3,74 s por consulta en el M1 de 8 GB. Luciano eligió B para la demo y como valor por defecto del panel; eso no cambia el candidato de D09 ([corrida](../../experiments/voip/corridas/2026-11-02-voz-real-meet.md)). El audio original [se perdió](../../experiments/voip/corridas/2026-11-02-voz-real-meet.md#audio-original-perdido) el mismo día: la medición no se puede repetir con esos archivos.
  - Comparación de candidatos sobre desarrollo en [`docs/evaluacion/COMPARACION-CANDIDATOS-DESARROLLO.md`](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/evaluacion/COMPARACION-CANDIDATOS-DESARROLLO.md) ([#51](https://github.com/Corchets/bitacora_tesis/issues/51)); corridas en Apple M1 (`2026-10-17_150516_m1-gguf`) con Qwen3.5 0.8B y 2B completas y 4B interrumpida por swap/memoria ([`experiments/slm-directo/corridas/2026-10-17_150516_m1-gguf/resumen.md`](../../experiments/slm-directo/corridas/2026-10-17_150516_m1-gguf/resumen.md)), junto con el estudio de reproducibilidad M1 vs Windows 11 en [`experiments/slm-directo/analisis/2026-10-17-m1-vs-windows/`](../../experiments/slm-directo/analisis/2026-10-17-m1-vs-windows/).
- Matriz Tito→SLM ejecutada el 2026-10-26 (material de desarrollo, no test): 6 artefactos × 8 conversaciones × 2 variantes = 96 evaluaciones con Tito real único y umbral 0,5; consolidado y regeneración en [`experiments/slm-directo/analisis/2026-10-26-tito-slm-consolidado/`](../../experiments/slm-directo/analisis/2026-10-26-tito-slm-consolidado/CONSOLIDADO.md) ([#74](https://github.com/Corchets/bitacora_tesis/issues/74), parte de #68). No cierra D07/D08/D09 ni #51; revisión cruzada pendiente.
- **Continuación acordada con el usuario (2026-10-27):** [#95](https://github.com/Corchets/bitacora_tesis/issues/95)
  prioriza evaluación independiente revisada y diagnóstico del Tito actual;
  mantiene RoBERTuito para este trabajo y permite comparar encoder congelado y
  fine-tuning condicionado a calidad insuficiente, además de frase aislada y
  contexto reciente. Después se mide el flujo completo y una política de
  reconsulta. [Acuerdo y alcance en ARQUITECTURA §7.5](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/ingenieria/ARQUITECTURA.md#75-continuación-acordada-validar-tito-antes-de-optimizar-consultas).
  La especificación tiene `ready-for-agent`, está asignada a Ignacio en H4 y
  conserva pendientes explícitos de referencia, particiones, criterio de
  insuficiencia y margen preventivo mínimo. No se ejecutaron nuevas corridas
  ni se resolvieron D07/D08/D09 por publicar este plan.
  Descomposición aprobada el 2026-10-27 y publicada en siete subissues (#96–#102)
  de #95, con seis bloqueos nativos; las primeras entregas disponibles son
  [#96](https://github.com/Corchets/bitacora_tesis/issues/96) y
  [#97](https://github.com/Corchets/bitacora_tesis/issues/97), en paralelo.

- **Aceptación de la curación de Tito (2026-10-28):** el usuario revisó los
  informes y aprobó #96 expresamente; el issue queda cerrado para continuar
  la secuencia de #95. [Registro de aprobación](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/experiments/slm-directo/CURACION-TITO-2026-10-28.md#aprobación-del-usuario--2026-10-28).
  Codex creó #103 por interpretar incorrectamente que se aprobaban solo informes;
  se retiró como no planificado y se eliminó su bloqueo de #98. No constituye una
  nueva condición ni exige otra aprobación de #96. Se conserva la distinción entre
  revisión IA y aprobación humana, sin atribuir anotaciones inexistentes a otras
  personas. No resuelve D07/D08/D09 ni implica entrenamiento o inferencia.

### D10 — Congelar estructura de entrega y defensa

- **Pregunta:** ¿qué índice, anexos, paquete reproducible, duración y demo se
  entregan?
- **Bloqueada por:** D01 y resultados de evaluación.
- **Salida:** checklist final de entrega.
- **Alcance (consolidación PR #58):** incluye el diseño exacto del aviso y el
  método de evaluación con usuarios, todavía no especificado.
- **Cómo seguir:** definir la demo (replay/VoIP) y la prueba de comprensión de
  avisos con personas.

### D11 — Análisis lingüístico o también acústico

- **Estado:** abierta. Antecedente: el 2026-10-04 Mateo la registró cerrada con
  «detector sobre transcripción y contexto de la llamada actual; los rasgos
  acústicos quedan como trabajo futuro». La consolidación del PR #58 (2026-10-07)
  la vuelve a listar abierta hasta que los cuatro ratifiquen «solo transcripción»;
  su recomendación coincide con ese registro.
- **Decisión registrada:** detector sobre transcripción y contexto de la llamada
  actual. El audio se usa para ASR y mediciones; los rasgos acústicos quedan como
  trabajo futuro.
- **Evidencia nueva disponible (2026-10-17, material de desarrollo, no test):** En el replay E2E sobre audio TTS ([`experiments/replay/corridas/2026-10-17_RESUMEN-E2E.md`](../../experiments/replay/corridas/2026-10-17_RESUMEN-E2E.md) y [`docs/evaluacion/COMPARACION-CANDIDATOS-DESARROLLO.md`](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/evaluacion/COMPARACION-CANDIDATOS-DESARROLLO.md)), se observaron falsas alarmas de 0.8B y 2B en la única legítima mono y una confusión de mención con pedido. Cambian también la segmentación y las latencias entre mono y estéreo: este par TTS no aísla el efecto del hablante ni establece la separación de canales como requisito. D11 sigue abierta.
- **Cómo seguir:** ratificar entre los cuatro «solo transcripción» para acotar el
  pipeline; seguimiento en
  [#51](https://github.com/Corchets/bitacora_tesis/issues/51).

### D12 — Encuadre del foco en adultos mayores

- **Pregunta:** ¿se mantiene el foco en adultos mayores y con qué justificación?
- **Estado:** parcial. Antecedente: la precisión de alcance del 2026-10-04 (ver
  D03) la retiró como decisión pendiente y dejó el público «sin foco etario
  específico». La consolidación del PR #58 (2026-10-07) la mantiene parcial: el
  foco se conserva pero cambia su justificación —gravedad potencial de las
  pérdidas y exposición a suplantación— y las personas adultas mayores entran por
  evaluación y prueba de usabilidad, no como requisito del corpus.
- **Fuente:** [PLAN-DE-TRABAJO.md](../propuesta/PLAN-DE-TRABAJO.md).

### D13 — Título definitivo

- **Pregunta:** ¿cuál es el título final de la tesis?
- **Estado:** resuelta (Mateo, 2026-11-30). Título: «Detección local e incremental de vishing para llamadas en
  español»; en inglés, «Local, incremental vishing detection for Spanish-language calls». Está en la carátula de
  [`INFORME.md`](../tesis/INFORME.md).
- **Bloqueada por:** D03 y la composición geográfica real del corpus.
- **Salida:** título consistente con lo que el corpus efectivamente cubre.
- **Regla:** no cerrarlo antes de tener el corpus. Un título que promete "español argentino" obliga
  a un corpus que lo sostenga.
- **Cómo seguir:** definirlo al conocer la cobertura real del corpus
  (consolidación PR #58).

### D14 — Ayuda memoria visual del proyecto

- **Pregunta:** ¿cómo facilitar al equipo de cuatro la reincorporación al trabajo, la consulta de hitos y la entrada a los issues sin añadir sobrecarga de gestión en GitHub ni crear un segundo backlog?
- **Tipo:** herramienta de coordinación interna y consulta del repositorio.
- **Responsable:** Mateo Antenucci / Equipo.
- **Evidencia:** [issue #57](https://github.com/Corchets/bitacora_tesis/issues/57), [README de ayuda-memoria](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/ayuda-memoria/README.md), [sistema de diseño](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/ayuda-memoria/DESIGN.md) y [skill de proyecto](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/.agents/skills/actualizar-ayuda-memoria/SKILL.md).
- **Desbloquea:** incorporación fluida del equipo al hito H2 sin fricción ni reconstrucción del repositorio.
- **Estado:** resuelta (2026-10-07).
- **Conclusión:** sitio web estático (`ayuda-memoria/`, HTML/CSS/JS con generador Node) con vistas para `laboratorio-main` (entrada principal) y `main`. Muestra hitos, issues abiertos agrupados, roadmap, glosario y briefs de arranque para H2 (#19, #32, #39, #50, #54). Los briefs son orientaciones mantenidas en la web, no campos obligatorios de los issues en GitHub ni un segundo backlog. Se actualizan mediante la skill explícita `$actualizar-ayuda-memoria` a nivel proyecto. El build consulta datos de GitHub y archivos de cada commit sin publicar copias viejas. Publicación por enlace en Vercel alimentada por workflow ante pushes y cambios en issues (requiere secrets de despliegue). No altera el alcance de tesis, no ejecuta IA desatendida y no cierra D07/D08/D09.
- **Evolución (2026-10-08):** por pedido del usuario, el roadmap local pasa a un grafo navegable de dependencias reales con filtros, zoom, panel de contexto y alternativa accesible en lista. [Diseño y fuentes de la librería](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/ayuda-memoria/DESIGN.md#24-componentes-del-mapa-de-entregas-roadmap). Bundle y licencia servidos localmente, versión fijada en lockfile. PR #58 agrega la vista de arquitectura y simulador ilustrativo, con decisiones cargadas desde el mapa adoptado. Estas mejoras están en el árbol local; falta integrar y publicar la rama.
- **Evolución (2026-10-21):** por pedido del usuario, el roadmap se organiza por componentes con avances, pendientes e issues relacionados, sin modificar la visualización de arquitectura; deja de requerir Cytoscape. Integrado en `main` mediante [PR #60](https://github.com/Corchets/bitacora_tesis/pull/60), con [deploy exitoso](https://github.com/Corchets/bitacora_tesis/actions/runs/39687885945). Integrado también en `laboratorio-main` mediante [PR #61](https://github.com/Corchets/bitacora_tesis/pull/61), sin conflictos, con [deploy exitoso](https://github.com/Corchets/bitacora_tesis/actions/runs/39688319419). Se corrigió el workflow de laboratorio para descargar el SHA del evento; los pushes de ambas ramas publican al mismo proyecto Vercel. Configuración y límites en [README](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/ayuda-memoria/README.md#publicar-y-automatizar).
- **Skill de cierre (2026-10-21):** el usuario pidió ampliar `$actualizar-ayuda-memoria` para que el equipo invoque el circuito de actualización de seguimiento y preparación del PR después de trabajar un issue. Conserva invocación explícita y modo solo briefs; integrar y comprobar Vercel requiere que ese sea el alcance solicitado. Procedimiento y límites en su [SKILL.md](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/.agents/skills/actualizar-ayuda-memoria/SKILL.md).

## Decisiones cerradas

- **Institución y equipo:** UNSTA, Ingeniería en Informática, Plan 2008; Albarracín
  Ignacio, Antenucci Mateo, Grosso Luciano y Villalobo Evaristo están autorizados
  como grupo de cuatro.
- **Formato base:** entrega digital, A4, carilla simple, portada institucional,
  resúmenes español/inglés, cuerpo técnico y unas 100 páginas como referencia.
- **Horizonte (actualizado el 2026-10-28):** 90 % el 2026-11-15, todo
  terminado el 2026-11-30, entrega de documentación y presentación en vivo de 20–30 min
  en la segunda semana de diciembre; falta el día exacto. Reparto de semanas en
  [PLAN-DE-TRABAJO.md §11](../propuesta/PLAN-DE-TRABAJO.md#11-cronograma).
- **No basar la tesis en capturar cualquier llamada PSTN desde una app Android
  ordinaria:** la plataforma reserva esas fuentes a componentes privilegiados.
- **Separar motor e integración:** replay en streaming es la base experimental;
  VoIP controlado es la integración preferida si el spike confirma viabilidad.
- **No hacer detección de deepfake en el núcleo:** responde una pregunta distinta
  a detectar manipulación y pedidos peligrosos.
- **Línea base registrada:** reglas solas, según el cambio documental del
  [2026-09-29](https://github.com/Corchets/bitacora_tesis/commit/9eda2948321466124ec4789882882fb0ab8ce154).
  Ese cambio también retiró TF–IDF basándose en el laboratorio. La justificación
  debe revisarse en D09: una prueba con datos reutilizados o fuga no demuestra que
  el método sea inútil en general.

  > **Estado: propuesta sin discutir.** Mantener reglas como referencia inicial y
  > revisar la exclusión general de TF–IDF cuando se elijan comparadores en
  > [D09](#d09--elegir-asr-y-detector). No hace falta agregarlo como trabajo obligatorio.
- **Criterios de prefactibilidad (#24):** Se definieron presupuestos y umbrales de [PREFACTIBILIDAD-TECNICA.md](../investigacion/PREFACTIBILIDAD-TECNICA.md)
  como punto de partida para medir, no como evidencia de rendimiento. D09 y la elección de modelos
  permanecen abiertas; la viabilidad en Android requiere medición en ese entorno.

## No especificado todavía

- Diseño exacto del warning y método de evaluación con usuarios.
- Modelo de estado temporal, ventana y política final de alerta: los valores de
  [VENTANA-DE-CONTEXTO-Y-ALERTA.md](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/VENTANA-DE-CONTEXTO-Y-ALERTA.md)
  son hipótesis de laboratorio, no D08 cerrada. Las configuraciones de memoria e hilos
  de [PREFACTIBILIDAD-TECNICA.md](../investigacion/PREFACTIBILIDAD-TECNICA.md) son
  presupuestos de medición, no evidencia de que una combinación de modelos funcione
  en Android. El [recorte #29](https://github.com/Corchets/bitacora_tesis/issues/29)
  tampoco cierra D09.
  **Observación (2026-09-18, issue #23):** con el máximo de 3 turnos, "dos veces seguidas" se
  cumple con un solo pico y la histéresis no reduce las falsas alarmas. Compite con el riesgo con
  decaimiento y doble umbral de la ventana de contexto. Cuenta y opciones en
  [VENTANA-DE-CONTEXTO-Y-ALERTA.md §11](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/VENTANA-DE-CONTEXTO-Y-ALERTA.md#11-reconciliación-con-el-contador-del-recorte-de-modelos). Propuesta sin discutir.
- Dispositivo Android concreto para la demo y mediciones de rendimiento, batería y temperatura.
  Los presupuestos de laboratorio ya están definidos en
  [PREFACTIBILIDAD-TECNICA.md](../investigacion/PREFACTIBILIDAD-TECNICA.md), pero no prueban
  rendimiento móvil.
- Posibilidad y licencia de publicación del corpus o solo sus metadatos.
- Técnica estadística final, que depende del tamaño y distribución obtenidos.

## Fuera de alcance provisional

- Captura universal de llamadas PSTN en Android stock.
- iOS, múltiples idiomas, caller-ID reputation, detección de malware y análisis de
  mensajes de texto.
- Detección de voz sintética o identidad biométrica del interlocutor.
- Backend de producción, publicación en Play Store y operación comercial.
- Estudio clínico o generalización poblacional con adultos mayores.

## Regla de uso

En cada seguimiento se puede cerrar una o dos decisiones con evidencia. No se
discute tecnología bloqueada por una decisión anterior. Al cerrar una decisión:

1. registrar fecha, participantes, alternativas y evidencia;
2. escribir conclusión y consecuencias;
3. actualizar bloqueos y promover lo que ya pueda especificarse;
4. cambiar el Plan de Trabajo si altera alcance, tiempo o entregables;
