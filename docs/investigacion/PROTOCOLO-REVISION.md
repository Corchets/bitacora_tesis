# Protocolo de revisión bibliográfica

**Versión:** 0.1  
**Tipo propuesto:** revisión de alcance reproducible, no revisión sistemática plena  
**Propósito:** fundamentar decisiones del Proyecto Final y establecer el vacío que
responden sus preguntas de investigación.

> **Límite:** el registro de búsquedas no cubre todas las búsquedas del proyecto. El informe cita
> fuentes que no figuran acá, por ejemplo Shen 2025, SentinelEdge, Dwork, Mizrahi, Sclar, Xiong,
> GSMA y SK Telecom.

## Preguntas de la revisión

1. ¿Qué señales lingüísticas, conversacionales, acústicas o contextuales se han
   usado para detectar vishing?
2. ¿Qué trabajos detectan durante la conversación y cómo miden la detección
   temprana o el momento de intervención?
3. ¿Qué datasets existen y cuáles son sus idiomas, orígenes, unidades de anotación,
   licencias y amenazas de leakage/sesgo?
4. ¿Qué métodos de ASR local en español e inferencia móvil son viables bajo las
   restricciones del prototipo?
5. ¿Cómo se diseñan y evalúan advertencias de seguridad durante interacciones bajo
   presión?
6. ¿Qué restricciones legales, éticas y de plataforma afectan la captura y el
   procesamiento de conversaciones en Argentina y Android?

## Fuentes

### Académicas

- IEEE Xplore, ACM Digital Library, Scopus o Web of Science si la UNSTA tiene acceso.
- Google Scholar para descubrimiento y seguimiento de citas, no como único índice.
- Crossref/DOI y sitio del editor para verificar metadatos.
- arXiv/OpenReview solo cuando no exista versión revisada; etiquetar preprints.

### Primarias no académicas

- UNSTA, su repositorio institucional y normativa nacional para requisitos
  institucionales y legales.
- Android Developers para capacidades de plataforma.
- Documentación de los proyectos/modelos para versiones, licencias y despliegue.
- Organismos argentinos para patrones de fraude y recomendaciones públicas.

## Cadenas iniciales

Adaptar sintaxis por base y guardar literalmente cada consulta ejecutada.

```text
(vishing OR "voice phishing" OR "phone scam" OR "scam call")
AND (detect* OR classif* OR intervention OR warning)

(vishing OR "voice phishing" OR "scam call")
AND ("real time" OR realtime OR incremental OR early OR prefix OR streaming)

(vishing OR "voice phishing")
AND (dataset OR corpus OR annotation OR transcript)

(security warning OR risk warning)
AND (voice call OR phone OR conversational)
AND (usability OR comprehension OR intervention)

(Spanish OR español OR Argentina OR Latin America)
AND (vishing OR "voice phishing" OR "phone scam")
```

## Inclusión

- Estudio primario, survey relevante o documentación oficial.
- Explica método, datos o restricciones suficientes para extraer evidencia.
- Relación directa con al menos una pregunta de revisión.
- Para estado del arte técnico: preferencia 2019–2026; trabajos anteriores se
  incluyen si son fundacionales.
- Idioma español o inglés.

## Exclusión

- Phishing escrito sin una transferencia clara al canal de voz.
- Detección exclusiva de caller-ID/spoofing o deepfake si no informa el detector
  semántico/conversacional.
- Artículo duplicado, resumen sin texto verificable o fuente comercial sin método.
- Métricas sin descripción del dataset o split.
- Fuente secundaria que solo repite una afirmación accesible en la fuente primaria.

## Selección y control de calidad

1. Registrar búsqueda, fecha, base, cadena, filtros y cantidad de resultados.
2. Deduplicar por DOI/título.
3. Cribado de título/resumen por una persona; revisar exclusiones dudosas en pareja.
4. Texto completo y motivo de exclusión explícito.
5. Extraer evidencia en la tabla de literatura primaria de [SINTESIS-ESTADO-DEL-ARTE.md](SINTESIS-ESTADO-DEL-ARTE.md).
6. Hacer snowballing hacia atrás y adelante sobre los trabajos centrales.
7. Detener cuando cada afirmación material tenga respaldo primario, las
   contradicciones estén acotadas y otra búsqueda no cambie decisiones.

Evaluar, como mínimo:

- correspondencia entre población/datos y la afirmación;
- origen y licencia del dataset;
- independencia de train/validation/test;
- baselines y métricas apropiadas;
- medición real de tiempo/latencia si se afirma “real time”;
- código/datos disponibles y versión;
- limitaciones y conflictos de interés.

Los [estándares empíricos de ACM SIGSOFT](https://www2.sigsoft.org/EmpiricalStandards/docs/standards)
se usarán como checklist metodológico. Si hiciera falta declarar una revisión
sistemática o scoping review formal, se amplía este protocolo y se utiliza la guía
[PRISMA 2020](https://www.prisma-statement.org/prisma-2020) o PRISMA-ScR según
corresponda; PRISMA guía el reporte y no reemplaza la evaluación de calidad.

## Familias de evidencia

Cada familia se crea como issue de investigación y se toma por autoasignación. La
persona revisora debe ser distinta cuando la síntesis afecte el método o alcance.

| Familia | Revisión requerida | Salida |
|---|---|---|
| Requisitos académicos y proceso UNSTA | otra persona del equipo | checklist del Plan de Trabajo |
| Dominio, escenarios argentinos y ética | revisión cruzada de datos/evaluación | taxonomía de escenarios y plan de datos |
| Datasets y anotación | revisión cruzada de datos/evaluación | tabla comparativa + manual v0 |
| Detectores y modelado temporal | revisión cruzada de ML/datos | tabla de métodos/baselines |
| ASR local y restricciones Android | revisión cruzada de audio/integración | benchmark y ADR de audio |
| Intervención, warning y evaluación UX | revisión cruzada de UX/ética | requisitos de warning y prueba formativa |

Una afirmación crítica requiere revisión cruzada y fuente accesible. La cantidad de
papers no es una métrica de avance.

## Fuentes semilla verificadas

- [Ingeniería en Informática — UNSTA](https://www.unsta.edu.ar/ingenieria/ingenieria-informatica/)
- [Proyectos finales de Ingeniería Informática — repositorio UNSTA](https://rdi.unsta.edu.ar/collections/6fbdcceb-6920-47f6-935d-7183c5692153)
- [Triantafyllopoulos et al., 2025 — survey de vishing](https://doi.org/10.1016/j.csl.2025.101802)
- [Ampel, Samtani y Chen, 2026 — VishGPT](https://aisel.aisnet.org/misq/vol50/iss2/9/)
- [An analysis of scam-baiting calls](https://arxiv.org/abs/2307.01965)
- [ACM SIGSOFT Empirical Standards](https://www2.sigsoft.org/EmpiricalStandards/)
- [Android: compartir entrada de audio](https://developer.android.com/media/platform/sharing-audio-input)
- [Gobierno argentino: qué es el vishing](https://www.argentina.gob.ar/justicia/convosenlaweb/situaciones/que-hago-si-me-piden-datos-personales-por-telefono)
- [Ley argentina 25.326, texto actualizado](https://www.argentina.gob.ar/normativa/nacional/64790/actualizacion)

## Registro de búsquedas

| Fecha | Base | Cadena/filtros | Resultados | Seleccionados | Responsable | Notas |
|---|---|---|---:|---:|---|---|
| 2026-09-17 | Argentina.gob.ar / Infoleg + Android Developers | `Ley 25.326 arts. 2, 4–6, 9–11; Decreto 1558/2001 art. 5; Código Penal arts. 153, 153 bis y 197; Ley 19.798 arts. 18–21; Ley 27.078 art. 5; Android voice call CAPTURE_AUDIO_OUTPUT` | 5 normas + 1 documento técnico | 6 | Mateo Antenucci | Consulta dirigida para #24; textos actualizados y fuentes primarias oficiales. |
| 2026-09-23 | Argentina.gob.ar, BCRA, ANSES, MPF/UFECRI y Banco Galicia | `site:argentina.gob.ar estafa whatsapp codigo verificacion llamada`; `site:bcra.gob.ar premios datos telefonicos estafas`; `site:anses.gob.ar linea 130 consultas tramites` y verificación directa de las URL del catálogo | búsqueda dirigida, no exhaustiva | fuentes complementarias verificadas | Mateo Antenucci, revisión cruzada asistida | #17: código de WhatsApp por SMS, premio por llamada y canal ANSES iniciado por la persona. Afirmaciones y límites por fila en [CATALOGO-ESCENARIOS.csv](../corpus/CATALOGO-ESCENARIOS.csv); no se infiere prevalencia. |
| 2026-10-04 | MPF/UFECI, GCBA y texto publicado de Stajano–Wilson (2011) | Recuperación dirigida del PR #38: informe UFECI 2024 pp. 18 y 20; capacitación UFECI–WhatsApp 2021-11-24; consejos GCBA 2020-10-08; Stajano–Wilson pp. 71–73 | 4 fuentes leídas | 4 | revisión asistida por IA; revisión del equipo pendiente | #26: fuentes nuevas por escenario en el [catálogo](../corpus/CATALOGO-ESCENARIOS.csv); correspondencias y límites en el [manual](../corpus/MANUAL-ANOTACION.md#de-dónde-salen). Ferreira y Jones no pudieron cotejarse; no se adoptan sus citas ni se valida D07. |
| 2026-10-04 | Repositorios/fichas de autores, arXiv, catálogo LDC y API de Zenodo | `github scam-detection CallHome ES-Port`; `site:huggingface.co BothBosu scam dataset menaattia`; `site:wspr.csc.ncsu.edu robocall dataset`; `"VISH-GUARD" "07724"`; verificación directa de las URL del PR #43 y `/api/records/17938406`, `/api/records/21066049` | 9 antecedentes y una fuente complementaria LDC; acceso editorial Nature fallido | 9 filas con límites | revisión asistida por IA; revisión del equipo pendiente | Recuperación como antecedente en [síntesis §2.3](SINTESIS-ESTADO-DEL-ARTE.md#23-datasets-y-límites-de-reutilización-recuperación-de-43). Solo documentación/metadatos: sin descarga de audios ni conversaciones. Licencia del repositorio y de sus datos se distinguen; no se adopta entrenamiento ni se reabre #41. |
| 2026-11-06 | Buscador web y documentación oficial (ai.google.dev, developers.google.com, ollama.com y el repositorio de llama.cpp) | `Gemma 4 E2B audio input speech recognition on-device`; `Gemma 4 audio support Ollama llama.cpp LiteRT-LM`; verificación directa de la ficha de Gemma 4, la documentación de LiteRT-LM, la página de `gemma4` en Ollama y `docs/multimodal.md` de llama.cpp | 14 resultados | 4 fuentes primarias | Mateo Antenucci; búsqueda asistida por IA; revisión del equipo pendiente | Para [#152](https://github.com/Corchets/bitacora_tesis/issues/152) (Gemma 4 con audio). Ficha en [lecturas/2026-gemma-4-audio.md](lecturas/2026-gemma-4-audio.md). #152 se cerró: Gemma 4 E2B como ASR se midió y perdió contra Parakeet. El informe cita la ficha del modelo (model card). Dos fuentes secundarias quedan anotadas como no citables. |
