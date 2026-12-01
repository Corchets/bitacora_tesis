# Glosario

Términos que usamos con un sentido preciso. Si en una discusión dos personas usan uno de estos con
sentidos distintos, se define acá.

| Término | Definición |
|---|---|
| **Vishing** | *Voice phishing*. Estafa por ingeniería social ejecutada en una conversación de voz. |
| **ASR** | *Automatic Speech Recognition*. Transcripción automática de voz a texto. |
| **On-device / inferencia local** | Todo el procesamiento ocurre en el dispositivo; ni el audio ni la transcripción salen de él. |
| **Turno conversacional** | Intervención de un hablante. No tiene que coincidir con un bloque de audio ni una actualización del ASR. El [manual](corpus/MANUAL-ANOTACION.md) define cómo se usa al anotar. |
| **`T_A`, `T_R`, `T_C`** | Marcas de alerta del sistema, pedido riesgoso y cumplimiento observable. Definiciones, fuentes y casos sin dato en [METRICAS.md](evaluacion/METRICAS.md#1-marcas-temporales). |
| **`L_R`, `L_C`, `Preventive@δ`** | Márgenes y proporción de alertas con anticipación suficiente respecto de una referencia. Fórmulas y denominadores en [METRICAS.md](evaluacion/METRICAS.md). |
| **Detección incremental** | Decidir con información disponible hasta cada actualización, usando contexto previo de la llamada, sin consultar lo que se dirá después. |
| **Filtro de consulta al SLM (compuerta)** | Componente que decide, con el contenido disponible de la llamada, si corresponde solicitar una evaluación del SLM. Omitir una consulta no constituye una clasificación de la llamada como legítima. No clasifica: despierta al SLM ante cualquier línea sensible y solo deja sin consulta lo que no tiene nada sensible ([H09](hallazgos/H09-tito-clasificador-en-vez-de-compuerta.md)). |
| **Línea sensible** | Línea que menciona o pide algo que una estafa podría usar: un código, una clave, datos personales o de una tarjeta, dinero, instalar una aplicación o compartir la pantalla. Lo es sin importar quién la diga ni si el contexto es inocente. |
| **Cobertura de la compuerta** | Proporción de llamadas con alguna línea sensible en las que la compuerta ya despertó al SLM cuando llega la primera línea sensible. Se informa por clase. Una falsa alarma que desaparece porque la compuerta no vio esa línea no es un acierto. |
| **Hallazgo** | Algo que aprendimos, con su evidencia, su estado y lo que cambia. Se registra en [`hallazgos/`](hallazgos/README.md) con un número (`H01`, `H02`…). |
| **Contexto de consulta** | Conjunto de fragmentos de la conversación en curso seleccionados para que el SLM evalúe una consulta. Puede abarcar toda la conversación disponible hasta ese momento o una selección de ella, siempre sin contenido futuro. |
| **Early classification** | Campo que estudia clasificar secuencias lo antes posible sin destruir el rendimiento predictivo. |
| **Baseline** | Método de referencia contra el que se compara. La línea base acordada son reglas solas; su implementación se debe explicitar. Que un candidato no la supere también es un resultado válido. |
| **Multi-label** | Cada turno puede tener varias etiquetas simultáneas, o ninguna. |
| **Kappa (Cohen / Fleiss)** | Coeficiente de acuerdo entre anotadores que descuenta el acuerdo por azar. Cohen para dos anotadores, Fleiss para más. |
| **Speaker-disjoint** | Partición en la que los hablantes de test no aparecen en entrenamiento. |
| **Familia** | Modalidad amplia, como banco o soporte. Puede contener varias semillas; ver el [diseño del corpus v2](../experiments/slm-directo/casos/DISENO-CORPUS-V2.md#cantidades). |
| **Semilla** | Situación concreta que puede tener distintas interpretaciones. Separación de variantes y particiones pendiente de adoptar en [D08](gestion/MAPA-DECISIONES.md#d08--congelar-protocolo-experimental). |
| **Hard negative** | Llamada legítima deliberadamente parecida a un fraude. Es lo que distingue un sistema útil de uno molesto. |
| **Sin opinión** | Turno en el que el goteo no tiene evidencia para puntuar el riesgo. No es una estafa ni una llamada que parece legítima, y no cuenta como actualización de `T_A`. Propuesta del spike #29 (2026-09-23); no cierra D09. |
| **Caché de prompts** | En `llama-server`, memoria donde el motor guarda el estado de una conversación anterior al empezar otra, por si vuelve. En el teléfono va apagada (`--cache-ram 0`, [ADR 0011](ingenieria/adr/0011-en-el-telefono-llama-server-sin-cache-de-prompts-y-8-checkpoints.md)). No es la caché del prefijo, que reutiliza la parte ya procesada de la misma conversación. |
| **Checkpoint de contexto** | En `llama-server`, copia del estado de la atención con ventana deslizante que el motor guarda para poder retroceder en la conversación. Con Gemma 4 E4B pesa unos 20 MiB; por defecto se guardan hasta 32, y en el teléfono, hasta 8 (`--ctx-checkpoints 8`, [ADR 0011](ingenieria/adr/0011-en-el-telefono-llama-server-sin-cache-de-prompts-y-8-checkpoints.md)). |
| **WER** | *Word Error Rate*. Métrica de calidad del ASR. |
| **Real-time factor (RTF)** | Tiempo de procesamiento dividido por la duración del audio. RTF < 1 = procesa más rápido de lo que escucha. |
| **Corrida** | Ejecución única del prototipo de laboratorio: entra, procesa un audio autorizado, escribe evidencia y termina. No es un servicio levantado ni la demo Android. |
| **Replay en streaming** | Alimentar un WAV autorizado al ASR en pedazos ordenados, como si la llamada estuviera llegando. No es transcribir el archivo de un saque ni una llamada en vivo. |
| **Vista de presentación** | Representación visual de una llamada destinada al público de la demostración, que permite seguir a los interlocutores, la conversación y las detecciones. |
| **`CAPTURE_AUDIO_OUTPUT`** | Permiso de Android reservado a componentes privilegiados del sistema, necesario para capturar `VOICE_CALL` / `VOICE_UPLINK` / `VOICE_DOWNLINK`. Es la restricción que define el alcance del proyecto. |
| **ADR** | *Architecture Decision Record*. Registro fechado de una decisión y sus alternativas descartadas. |
| **UFECI** | Unidad Fiscal Especializada en Ciberdelincuencia (Argentina). |
| **Ley 25.326** | Ley argentina de Protección de Datos Personales. |
| **Brief** | En el ayuda memoria del proyecto: orientación técnica breve derivada para un issue que explica resultado observable, contexto necesario (fuentes de esa rama), primer paso ejecutable y evidencia de terminado. No es un campo obligatorio del issue en GitHub ni un segundo backlog. |
