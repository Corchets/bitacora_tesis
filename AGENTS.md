# Instrucciones del repositorio

## Objetivo

Ayudar a producir un Proyecto Final defendible y reproducible sobre detección incremental de
vishing. Priorizar evidencia y decisiones trazables sobre volumen de documentación o complejidad
técnica. Español de Argentina; los nombres de etiquetas técnicas quedan en inglés
(`REQUEST_AUTH_CODE`).

Documentación y código conviven en este repositorio. La estructura objetivo está en
[README.md](README.md#3-mapa-del-repositorio-estructura-documental): las carpetas se crean
cuando aparece el primer artefacto real, nunca antes.

---

## Regla - No inventes decisiones

Antes de escribir, leer
[MAPA-DECISIONES.md](docs/gestion/MAPA-DECISIONES.md): define qué está resuelto y qué no.

- Si hace falta elegir para poder avanzar, escribí la opción **y** marcala:
  `> **Estado: propuesta sin discutir.**` con enlace a la decisión abierta correspondiente.
- Si una decisión abierta te bloquea, decilo y parás. No la resuelvas por tu cuenta.

---

## Flujo de trabajo con issues

Todo trabajo parte de un issue en GitHub Issues y se ejecuta en tres momentos:

### 1. Orientación y arranque

- **Si no hay tarea clara o el usuario no sabe por dónde arrancar:** inspeccionar los issues abiertos del milestone activo en GitHub Issues, verificar bloqueos en [MAPA-DECISIONES.md](docs/gestion/MAPA-DECISIONES.md) y proponer la próxima tarea concreta de mayor impacto técnico.
- **Si ya hay un issue asignado:** leer su objetivo y definición de terminado en [METODO-DE-TRABAJO.md](docs/gestion/METODO-DE-TRABAJO.md), autoasignarlo y cargar **únicamente** la referencia técnica que dispara la tarea (ver tabla _Dónde va cada cosa_).

### 2. Ejecución (Trabajo enfocado)

- Trabajar **exclusivamente** sobre el problema técnico del issue (código en `src/`, experimentos en `experiments/` o textos en `docs/`).
- Editar **únicamente** la fuente de verdad primaria afectada.
- No tocar bitácoras ni archivos de gestión mientras se está programando o investigando.

### 3. Cierre (Barrido Documental e integración)

Al completar el objetivo, sincronizar el repositorio en este orden antes de cerrar:

1. **Fuente de verdad:** verificar cambios, pruebas y enlaces relativos.
2. **Hallazgos (`docs/hallazgos/`):** si el trabajo dejó un aprendizaje que cambia una decisión, el diseño o la tesis, registrarlo con la [plantilla](docs/hallazgos/PLANTILLA-HALLAZGO.md), sumar su fila al índice y marcar en la tesis lo que contradice.
3. **Bitácora semanal (`docs/gestion/bitacora/AAAA-MM-semana-NN.md`):** registrar la fila en la tabla semanal con estado (`☑`) y agregar viñeta en _"Qué existe hoy que no existía la semana pasada"_ con el artefacto real generado.
4. **Decisiones (`docs/gestion/MAPA-DECISIONES.md`):** actualizar estado si se resolvió una decisión abierta. Si congeló una decisión arquitectónica duradera, crear el ADR correspondiente en `docs/ingenieria/adr/`.
5. **Riesgos (`docs/gestion/REGISTRO-RIESGOS.md`):** registrar mitigaciones o nuevos riesgos descubiertos.
6. **Comentario para GitHub:** entregar el bloque Markdown listo para copiar y cerrar el issue (`Closes #N`, resumen, evidencia observable, decisiones y próxima acción).

### Reglas de higiene

- Cada dato vive en un solo lugar. Los números quedan en la corrida o el análisis que los produjo; lo que significan, en un hallazgo que los enlaza. Actualizá ese lugar en vez de copiarlo.
- Una conclusión superada se conserva tal como estaba: se le agrega una nota con fecha que enlaza el hallazgo nuevo.

## Invariantes

- GitHub Issues es el único backlog activo; el roadmap contiene hitos, no tareas. Las ideas para después de la entrega van como issues con el label `trabajo-futuro`, sin milestone, y la tesis las resume en el capítulo 11.
- Cada afirmación externa material tiene fuente verificable.
- Cada experimento registra dataset/split, configuración, seed, versión de código, métricas y salida.
- Audio, consentimientos firmados, datos identificables y secretos permanecen fuera de Git.

---

### Dónde va cada cosa (Router del Repositorio)

Cada información tiene **una sola fuente de verdad**. Usar esta tabla para saber qué consultar y cuándo actualizar:

| Tarea o Contenido                                | Fuente de Verdad (Dónde vive)                                                                                                                           | Cuándo se lee / Cuándo se actualiza                                                                                                                                                    |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Plan general, alcance, cronograma**            | [`docs/propuesta/PLAN-DE-TRABAJO.md`](docs/propuesta/PLAN-DE-TRABAJO.md)                                                                                | **Lee:** para consultar metas, fases o exclusiones.<br/>**Actualiza:** solo si se aprueba un cambio de alcance o metodología.                                                          |
| **Requisitos UNSTA, formato y defensa**          | [`docs/propuesta/REQUISITOS-ACADEMICOS.md`](docs/propuesta/REQUISITOS-ACADEMICOS.md)                                                                    | **Lee:** para pautas formales de entrega (A4, ~100 págs, tribunal).<br/>**Actualiza:** ante novedades administrativas de la facultad.                                                  |
| **Método de trabajo y flujo de issues**          | [`docs/gestion/METODO-DE-TRABAJO.md`](docs/gestion/METODO-DE-TRABAJO.md)                                                                                | **Lee:** al planificar, crear, ejecutar o cerrar trabajo.                                                                                                                              |
| **Avance semanal del equipo**                    | `docs/gestion/bitacora/AAAA-MM-semana-NN.md`                                                                                                            | **Actualiza:** al cerrar un issue o finalizar la semana, registrando qué se hizo y qué artefacto nuevo existe (ver [README](docs/gestion/bitacora/README.md)).                         |
| **Reunión con el tutor (Ing. Rico)**             | `docs/gestion/seguimientos/AAAA-MM-DD.md`                                                                                                               | **Crea:** 24–48 h antes con dudas/consultas a llevar.<br/>**Actualiza:** dentro de las 24 h posteriores con la minuta de acuerdos (ver [README](docs/gestion/seguimientos/README.md)). |
| **Decisiones abiertas o pendientes**             | [`docs/gestion/MAPA-DECISIONES.md`](docs/gestion/MAPA-DECISIONES.md)                                                                                    | **Lee:** antes de asumir opciones de diseño.<br/>**Actualiza:** cuando un issue resuelve o desbloquea una disyuntiva del proyecto.                                                     |
| **Decisión arquitectónica duradera (ADR)**       | `docs/ingenieria/adr/NNNN-titulo.md`                                                                                                                    | **Crea:** solo cuando se congela una decisión técnica estructural permanente (ej. contratos de interfaz, pipeline de audio).                                                           |
| **Riesgos del proyecto**                         | [`docs/gestion/REGISTRO-RIESGOS.md`](docs/gestion/REGISTRO-RIESGOS.md)                                                                                  | **Actualiza:** al descubrir un nuevo riesgo técnico/plataforma o validar una mitigación.                                                                                               |
| **Privacidad del sistema y normativa**           | [`docs/corpus/PRIVACIDAD-DEL-SISTEMA.md`](docs/corpus/PRIVACIDAD-DEL-SISTEMA.md)                                                              | **Lee:** para fundamentar inferencia _on-device_, descarte de audio y Ley 25.326.                                                                                                      |
| **Diseño del corpus y llamadas**                 | [`docs/corpus/METODO-CREACION-CORPUS.md`](docs/corpus/METODO-CREACION-CORPUS.md)                                                              | **Lee:** para crear semillas, fichas de rol y negativos difíciles. Es el método previsto: el corpus que se usó es el de [`DISENO-CORPUS-V2.md`](experiments/slm-directo/casos/DISENO-CORPUS-V2.md) y el [ADR 0004](docs/ingenieria/adr/0004-legitimas-entrantes-nuevas-y-test-aparte.md).<br/>**Actualiza:** si cambia la metodología de recolección o parada. |
| **Catálogo de escenarios y fraudes**             | [`docs/corpus/CATALOGO-ESCENARIOS.csv`](docs/corpus/CATALOGO-ESCENARIOS.csv)                                                                  | **Actualiza:** al incorporar, modificar o descartar una semilla de llamada.                                                                                                            |
| **Conversaciones: qué hay, dónde y con qué lista** | [`experiments/slm-directo/casos/CATALOGO-CONVERSACIONES.md`](experiments/slm-directo/casos/CATALOGO-CONVERSACIONES.md) | **Lee:** antes de elegir casos para una corrida (`correr.py --lista`).<br/>**Actualiza:** con `python catalogo.py` al sumar casos, listas o corridas. |
| **Taxonomía y reglas de anotación**              | [`docs/corpus/MANUAL-ANOTACION.md`](docs/corpus/MANUAL-ANOTACION.md)                                                                          | **Actualiza:** si se ajustan la referencia por conversación, las marcas o las etiquetas de evidencia (`URGENCY_PRESSURE`, `REQUEST_AUTH_CODE`).                                                                              |
| **Definición de métricas y marcas**              | [`docs/evaluacion/METRICAS.md`](docs/evaluacion/METRICAS.md)                                                                                            | **Fuente única:** para fórmulas de `T_A`, `T_R`, `T_C`, márgenes `L_R`, `L_C` y falsas alarmas.                                                                                        |
| **Configuración final del detector y del ASR**   | [ADR 0001](docs/ingenieria/adr/0001-parakeet-filtro-y-gemma4-e2b-con-tito-viejo.md) (ASR), [ADR 0002](docs/ingenieria/adr/0002-detector-gemma4-e2b-solo-con-prompt-c-premisa.md) y [0006](docs/ingenieria/adr/0006-salida-cortada-tras-el-campo-que-decide-y-motivo-al-avisar.md)–[0009](docs/ingenieria/adr/0009-en-el-telefono-el-modelo-genera-solo-el-numero.md) (detector) | **Lee:** para saber qué se evaluó y qué corre en el teléfono: modelo, prompt, cuándo se consulta y cuándo se avisa.<br/>**Actualiza:** con un ADR nuevo que enlace al que cambia. |
| **Protocolo y evaluación final**                 | [`docs/evaluacion/PROTOCOLO-EXPERIMENTAL.md`](docs/evaluacion/PROTOCOLO-EXPERIMENTAL.md), [`corridas/2026-11-12_evaluacion-final/`](experiments/slm-directo/corridas/2026-11-12_evaluacion-final/README.md) y [`CONCLUSIONES-EVALUACION-FINAL.md`](docs/evaluacion/CONCLUSIONES-EVALUACION-FINAL.md) | **Lee:** antes de escribir resultados. El protocolo es la propuesta del 2026-10-17; lo que se fijó antes del test está en la [ficha de D08](docs/gestion/MAPA-DECISIONES.md#d08--congelar-protocolo-experimental) y en el README de la corrida. Las cifras, en su `analisis.md`. |
| **Conjuntos externos (reales)**                  | [`docs/corpus/RELEVAMIENTO-CORPUS-EXTERNO.md`](docs/corpus/RELEVAMIENTO-CORPUS-EXTERNO.md) (estafas coreanas) y [`docs/investigacion/FUENTES-LEGITIMAS-REALES.md`](docs/investigacion/FUENTES-LEGITIMAS-REALES.md) (legítimas de CallCenterEN) | **Lee:** para la procedencia, el filtro y los límites de los conjuntos externos de la evaluación final. |
| **Captura de audio y hardware**                  | [`docs/ingenieria/ALTERNATIVAS-CAPTURA-AUDIO.md`](docs/ingenieria/ALTERNATIVAS-CAPTURA-AUDIO.md) | **Lee:** para diseñar la captura de audio y el prototipo. El diseño del detector no sale de [`ARQUITECTURA.md`](docs/ingenieria/ARQUITECTURA.md), que es antecedente con notas: está en el [capítulo 5](docs/tesis/CAP-05-DISENO-Y-ARQUITECTURA.md) y en los ADR. |
| **Investigación y papers leídos**                | [`docs/investigacion/SINTESIS-ESTADO-DEL-ARTE.md`](docs/investigacion/SINTESIS-ESTADO-DEL-ARTE.md)                                                      | **Actualiza:** al analizar una fuente primaria siguiendo el [protocolo](docs/investigacion/PROTOCOLO-REVISION.md).                                                                     |
| **Antecedente: ventana de contexto y alerta (D08)** | [`docs/investigacion/VENTANA-DE-CONTEXTO-Y-ALERTA.md`](docs/investigacion/VENTANA-DE-CONTEXTO-Y-ALERTA.md) | **Lee:** solo como antecedente del proceso; no es fuente de verdad. D08 se resolvió con límites el 2026-11-21 sin ventana ni persistencia (ver la fila del protocolo). Sus números salen de llamadas sintéticas. |
| **Antecedente: recorte de modelos on-device (D09)** | [`docs/investigacion/PRIMERA-INVESTIGACION-MODELOS.md`](docs/investigacion/PRIMERA-INVESTIGACION-MODELOS.md) | **Lee:** solo como antecedente del proceso; no es fuente de verdad. D09 está resuelta (ver la fila de la configuración final). |
| **Mapa del proceso**                             | [`docs/tesis/MAPA-DEL-PROCESO.md`](docs/tesis/MAPA-DEL-PROCESO.md) | **Lee:** antes de redactar cualquier capítulo. |
| **Texto final del informe de tesis**             | [`docs/tesis/INFORME.md`](docs/tesis/INFORME.md), un solo archivo                                                                                       | **Lee:** antes de escribir, el [esqueleto](docs/tesis/ESQUELETO-INFORME.md) (estructura y reglas de redacción) y el [mapa del proceso](docs/tesis/MAPA-DEL-PROCESO.md).<br/>**Actualiza:** según [Informe final](#informe-final). Los `CAP-*.md` son material de partida: no se corrigen. |
| **Hallazgos, causas y cambios de enfoque**       | [`docs/hallazgos/`](docs/hallazgos/README.md)                                                                                                            | **Lee:** antes de escribir resultados, discusión o conclusiones, o de proponer una configuración.<br/>**Crea:** cuando un análisis deja un aprendizaje que cambia una decisión, el diseño o la tesis. |
| **Corrección pendiente en la tesis**             | Marca `> **Corregir (#N):**` en el capítulo                                                                                                              | **Crea:** cuando un hallazgo contradice el texto y corregirlo depende de un issue abierto.<br/>**Resuelve:** al cerrar ese issue, reescribiendo el texto y borrando la marca. |
| **Trabajo futuro**                               | GitHub Issues con label `trabajo-futuro`                                                                                                                 | **Crea:** cuando aparece una mejora que no se va a hacer antes de la entrega.                                                                                                           |
| **Handoff para mandar al equipo**                | `HANDOFF-*.md` en la raíz, fuera de Git                                                                                                                  | **Crea:** solo como resumen para compartir; lo que dice ya está en hallazgos o issues.                                                                                                  |
| **Término con significado preciso**              | [`docs/GLOSARIO.md`](docs/GLOSARIO.md)                                                                                                                  | **Actualiza:** cuando surge un término técnico nuevo o ambiguo.                                                                                                                        |

**No crear carpetas nuevas sin que el usuario lo pida.** Si algo no encaja en ninguna, consultá. El [README.md](README.md) mantiene el mapa de la estructura global.

## Informe final

- **Un solo archivo:** todo el informe está en [`docs/tesis/INFORME.md`](docs/tesis/INFORME.md). Cualquiera edita cualquier capítulo.
- **Cada cambio, en una rama corta** que sale de `main` y vuelve por PR el mismo día. Avisar al equipo qué capítulo se toma, para no pisarse.
- **Se cuenta lo que se hizo.** Lo que no se hizo va como límite o exclusión, sin la historia de lo que se pensaba hacer. Sin reuniones, nombres, issues ni códigos internos: las reglas completas están en el [esqueleto §1](docs/tesis/ESQUELETO-INFORME.md#1-criterios).
- **Lo que el equipo no decidió no se da por resuelto:** queda en el texto como `> **Estado: propuesta sin discutir.**`, `> **Corregir:**` o `> **Falta fuente:**`.
- **Exportar a PDF y Word:** `python3 docs/tesis/exportar.py` (necesita `brew install pandoc typst`). Saca las marcas y escribe en `artifacts/`, fuera de Git; con `--con-marcas` las deja.

## Convenciones

- **Ramas:** desde el 2026-11-21, `main` es la única rama: ahí se integra todo, por PR con merge commit, y desde ahí se levanta la demo. Las ramas de trabajo se borran al integrarse. No se reescribe la historia: los Colab fijan commits por SHA o tag (`colab/…`) y tienen que seguir alcanzables. Lo que salió en las podas está en los tags `archivo/…`; el estado completo antes de la limpieza del informe, en `archivo/pre-informe`. La reserva de test está en `experiments/slm-directo/casos/` (partición `test_reservado`) y ya se usó en la evaluación final: correr sobre ella es exploración.

- **Abrir o levantar la demo local:** leer primero [README.md §4](README.md#4-demo-local-de-llamadas-luciano), verificar la copia de trabajo del proceso que ocupa el puerto y contrastar el HTML servido con el de la copia indicada antes de entregar el enlace.

- **Archivos:** los documentos de proceso en `MAYUSCULAS-CON-GUION.md`; bitácoras
  `AAAA-MM-semana-NN.md`; seguimientos `AAAA-MM-DD.md`; ADRs `NNNN-titulo.md` con cuatro dígitos.
- **Fechas:** siempre absolutas (`2026-09-02`), nunca "la semana pasada".
- **Enlaces:** relativos entre documentos, formato Markdown. Verificá que resuelvan.
