# Detección local e incremental de vishing para llamadas en español

**Universidad del Norte Santo Tomás de Aquino (UNSTA)**  
**Facultad de Ingeniería — Ingeniería en Informática (Plan 2008)**  
**Proyecto Final Integrador | Año 2026**

- **Integrantes:** Albarracín Ignacio, Antenucci Mateo, Grosso Luciano, Villalobo Evaristo.
- **Tutor:** Ing. Ernesto Rico.

---

## 1. Sobre el proyecto

En el *vishing*, la estafa por llamada telefónica, quien llama se hace pasar por un banco, un organismo o un familiar
para que la persona dicte un código, entregue una clave o transfiera dinero mientras la llamada sigue. Este proyecto
desarrolló y evaluó un detector que analiza la conversación a medida que avanza y se ejecuta en el propio teléfono,
sin enviar el audio ni la transcripción a un servidor:

- un reconocedor de voz, **Parakeet TDT 0.6B v3**, transcribe cada canal de la llamada;
- cada vez que quien llama termina de hablar, un modelo de lenguaje pequeño, **Gemma 4 E4B**, lee lo conversado hasta
  ese momento y estima el riesgo;
- si el riesgo alcanza el umbral, aparece un aviso con un motivo breve.

La evaluación mide si el aviso llega antes del primer pedido riesgoso y antes de que la persona lo cumpla, sobre
conversaciones sintéticas reservadas y sobre transcripciones traducidas de llamadas reales. El recorrido completo, del
audio al aviso, se demostró en una llamada por internet, y los componentes se midieron en teléfonos.

---

## 2. Por dónde empezar

| Para… | Ir a |
|---|---|
| Leer el informe | [`docs/tesis/INFORME.md`](docs/tesis/INFORME.md). Se exporta a PDF y Word con `python3 docs/tesis/exportar.py` (necesita `brew install pandoc typst`) |
| Ver los resultados de la evaluación final | Capítulo 9 del informe; las cifras, en el [análisis de la corrida](experiments/slm-directo/corridas/2026-11-12_evaluacion-final/analisis.md), y el protocolo aplicado, en su [README](experiments/slm-directo/corridas/2026-11-12_evaluacion-final/README.md) |
| Saber qué configuración se adoptó y por qué | Las decisiones de arquitectura en [`docs/ingenieria/adr/`](docs/ingenieria/adr/), en especial el [ADR 0010](docs/ingenieria/adr/0010-el-detector-usa-gemma4-e4b.md) (modelo) y el [ADR 0011](docs/ingenieria/adr/0011-en-el-telefono-llama-server-sin-cache-de-prompts-y-8-checkpoints.md) (teléfono) |
| Ver lo que se aprendió en el camino | Los [hallazgos](docs/hallazgos/README.md) |
| Ver las mediciones en teléfonos | [iPhone con Gemma 4 E4B](experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone/README.md), [iPhone con Gemma 4 E2B](experiments/slm-directo/corridas/2026-11-21_iphone-15-pro-max-asr-y-detector/README.md) y [Samsung Galaxy A56](experiments/slm-directo/corridas/2026-11-10_a56-congelada-latencia/) |
| Ver el corpus y cómo se armó | [Catálogo de conversaciones](experiments/slm-directo/casos/CATALOGO-CONVERSACIONES.md), [diseño del corpus](experiments/slm-directo/casos/DISENO-CORPUS-V2.md) y [manual de anotación](docs/corpus/MANUAL-ANOTACION.md) |
| Levantar la demo | Sección 4 de este README |

El trabajo se organizó con GitHub Issues y solicitudes de revisión; las reglas del repositorio están en
[AGENTS.md](AGENTS.md) y las decisiones, en el [mapa de decisiones](docs/gestion/MAPA-DECISIONES.md).

**Datos fuera de Git.** El audio de las llamadas de prueba, los consentimientos firmados, los datos identificables y
los secretos no se suben al repositorio. Las conversaciones del conjunto reservado se usaron una sola vez en la
evaluación final; correr sobre ellas de nuevo es exploración.

---

## 3. Mapa del repositorio (Estructura documental)

La documentación vive en [`docs/`](docs/), sin copias paralelas; el código y las corridas, en
[`experiments/`](experiments/):

```text
bitacora_tesis/
├── README.md                      # Esta guía de entrada
├── AGENTS.md                      # Reglas del repositorio e instrucciones para asistentes de IA
├── docs/
│   ├── tesis/
│   │   ├── INFORME.md             # El informe final, en un solo archivo
│   │   ├── exportar.py            # Exporta el informe a PDF y Word
│   │   ├── INFORME-con-marcas.pdf # PDF para revisar en equipo, con las marcas pendientes
│   │   └── CAP-*.md               # Material de partida de los capítulos (no se corrigen)
│   ├── hallazgos/                 # Lo que se aprendió: un archivo por hallazgo, con evidencia y qué cambia
│   ├── ingenieria/
│   │   ├── adr/                   # Decisiones de arquitectura (0001…0011)
│   │   └── ALTERNATIVAS-CAPTURA-AUDIO.md # Cómo obtener el audio de cada interlocutor
│   ├── evaluacion/                # Definición de métricas y conclusiones de la evaluación final
│   ├── corpus/                    # Escenarios, manual de anotación, corpus externos y privacidad
│   ├── investigacion/             # Protocolo de revisión, estado del arte, fichas de lectura y fuentes reales
│   ├── gestion/                   # Mapa de decisiones
│   ├── propuesta/                 # Plan de trabajo inicial y requisitos académicos de la UNSTA
│   └── GLOSARIO.md                # Términos con significado preciso
└── experiments/
    ├── slm-directo/               # El detector: modelo de lenguaje sobre la transcripción acumulada
    │   ├── casos/                 # Corpus de desarrollo, reserva, conjuntos externos y catálogo
    │   ├── prompts/               # Instrucciones del detector y sus versiones
    │   ├── corridas/              # Una carpeta por corrida, con manifiesto, resultados y análisis
    │   ├── colab/                 # Notebooks para correr en Colab con GPU
    │   └── tests/                 # Pruebas del código
    ├── voip/                      # Demo: llamada en vivo, reconocedor por canal, detector y panel
    ├── asr-local/                 # Comparación de reconocedores de voz
    ├── replay/                    # Reproducción de llamadas con la cola de consultas y el aviso único
    ├── metricas/                  # Cálculo de las métricas de detección y anticipación
    └── laboratorio/               # Primer laboratorio: reglas, codificadores y cascada
```

Lo que se podó del repositorio durante el cierre queda en el tag
[`archivo/pre-informe`](https://github.com/Corchets/bitacora_tesis/tree/archivo/pre-informe).

---

## 4. Demo local de llamadas

La demo corre desde una copia de `main`, con la configuración final por defecto. El comando, de dónde sale Ollama y
las opciones están en [`experiments/voip/README.md` §3](experiments/voip/README.md#3-cómo-correrlo); la prueba con
voz real, en [`PRUEBA-VOZ-REAL-MEET.md`](experiments/voip/PRUEBA-VOZ-REAL-MEET.md).

```bash
ollama serve   # en otra terminal, o --ollama-url a otra máquina; solo reglas y Probar el ASR andan sin Ollama
cd <copia>/experiments/voip
<copia>/.venv/bin/python servidor.py --host 127.0.0.1
open http://localhost:8765/
```

Los modelos y audios de `experiments/asr-local/` están fuera de Git: en una copia nueva hay que enlazarlos o bajarlos.

**Qué se guarda.** Cada llamada deja en `experiments/voip/llamadas/` de la copia donde corre el servidor las voces
(`estereo.wav`) y sus registros (`actualizaciones.jsonl`, `detector.jsonl`, `manifiesto.json`). Esa carpeta está fuera
de Git y `git status` no la muestra: **borrar la copia borra las voces**. Antes de borrar una copia, mirá lo ignorado
con `git status --short --ignored` y resguardá las llamadas. Al arrancar, el servidor borra las pruebas que no se
guardaron.

**Antes de abrir localhost**, comprobá qué proceso ocupa el puerto y desde qué copia corre:

```bash
lsof -nP -iTCP:8765 -sTCP:LISTEN
lsof -a -p <PID> -d cwd
git -C <copia> status -sb   # tiene que estar en main
curl --fail --silent http://localhost:8765/ | cmp - <copia>/experiments/voip/panel.html
```

Si el servidor corresponde a otra copia, terminalo con `kill -TERM <PID>` y esperá que libere el puerto: el cierre
normal conserva la llamada en curso. `cmp` termina sin salida si el panel servido coincide con el de la copia. El
puerto **8765** queda para esta demo; el tablero de resultados se sirve aparte en **8766**.
