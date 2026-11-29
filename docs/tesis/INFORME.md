# Capítulo 1. Introducción

## 1.1. Contexto

El *vishing*, contracción de *voice phishing*, es una forma de ingeniería social que se realiza por llamada de voz.
Quien llama no aprovecha una falla del software, sino la confianza, la urgencia y la autoridad. Se presenta como
empleado de un banco, agente de un organismo público, técnico de una empresa o familiar en apuros, y lleva la
conversación hasta un pedido concreto: dictar el código que llegó por SMS, decir una clave, transferir dinero, instalar
una aplicación de acceso remoto o seguir instrucciones en el teléfono que terminan entregando el control de una cuenta.

En la Argentina, distintas fuentes oficiales describen estas modalidades. La Unidad Fiscal Especializada en
Investigación Criminal Compleja advierte sobre estafas telefónicas dirigidas a personas mayores, entre ellas la del
familiar que pide dinero y la del falso cambio de billetes (Ministerio Público Fiscal de la Nación, s. f.). El Banco
Central de la República Argentina recuerda que ninguna entidad pide códigos ni claves por teléfono (BCRA, s. f.-a). La
ANSES aclara que nunca solicita datos personales, claves ni información bancaria (ANSES, s. f.). El Estado nacional
publicó recomendaciones específicas contra el robo de cuentas de WhatsApp mediante el código de activación (Gobierno de
la Nación Argentina, 2022). Estas fuentes muestran que las modalidades existen y son conocidas, pero no miden su
frecuencia. Este trabajo tampoco afirma cifras de prevalencia.

## 1.2. El problema

Una llamada de vishing puede llegar desde un número que parece normal. El peligro se vuelve visible en lo que se dice
y en cómo avanza la conversación. Las defensas habituales no llegan a ese punto. Los filtros por reputación del número
no conocen el contenido de la llamada. Las campañas de prevención dependen de que la persona recuerde el consejo justo
cuando está bajo presión, sin poder verificar quién le habla y, muchas veces, con alguien que le pide no cortar.

El problema que aborda este trabajo es detectar, **mientras la llamada está en curso**, evidencia suficiente de que la
conversación lleva a la persona hacia una entrega riesgosa, y avisarle a tiempo para que pueda frenar. Tres condiciones
le dan forma:

1. **El aviso sirve solo si llega antes de que la persona cumpla el pedido.** Una detección perfecta al final de la
   llamada no protege a nadie. Lo que se mide no es solo si el sistema avisa, sino cuándo.
2. **Las falsas alarmas tienen costo.** La gran mayoría de las llamadas que recibe una persona son legítimas. Un aviso
   que salta seguido en llamadas normales se aprende a ignorar, y un aviso ignorado no protege.
3. **El contenido no prueba la identidad.** Si una llamada legítima y una estafa dicen lo mismo, el sistema dispone de
   la misma evidencia en las dos. Por eso el aviso no afirma que la llamada sea una estafa: sugiere cortar y verificar
   por otro canal.

A esas condiciones se suma una restricción de privacidad. Para analizar una llamada hay que procesar la voz de dos
personas. Si la transcripción viajara a un servidor, la protección contra un fraude abriría otro riesgo. El análisis
tiene que ocurrir en el propio teléfono, sin guardar el audio.

## 1.3. Lo que existe y lo que falta

La industria llegó a una conclusión parecida. Desde noviembre de 2024, Google ofrece en sus teléfonos Pixel una función
que analiza el contenido de la llamada en el dispositivo y avisa cuando detecta patrones de estafa (Farafonova y
Kafka, 2024). En los modelos más recientes la impulsa un modelo de lenguaje que corre en el teléfono (Google, 2025). La
función viene desactivada, no se usa en llamadas con contactos y no está disponible en la Argentina (Google, s. f.).
Samsung ofrece una función comparable en sus equipos Galaxy recientes, y operadores coreanos ofrecen servicios de
detección en el teléfono (SK Telecom, s. f.; GSMA, 2025).

> **Falta fuente:** la afirmación sobre Samsung no tiene fuente primaria en el repositorio. Conseguirla o reformular.

Estos productos muestran que analizar la conversación en el dispositivo es viable y que la industria lo considera el
lugar adecuado para intervenir. Pero son cerrados: no publican cómo procesan la llamada a medida que avanza, con qué
precisión detectan ni cuántas falsas alarmas producen, y no explican al usuario por qué lo alertan. No se pueden
reproducir ni comparar experimentalmente. Una solicitud de patente de Google describe el espacio de diseño de una
detección de este tipo (Farafonova et al., 2024), pero una patente no informa resultados.

En la literatura académica, la detección de vishing sobre transcripciones avanzó en los últimos años. Hay trabajos que
usan modelos de lenguaje grandes en servidores (Ampel et al., 2026), que ajustan modelos chicos para la tarea (Sim y
Kim, 2025) y que estudian el compromiso entre detectar más y avisar a tiempo (Shen et al., 2025). La mayoría trabaja
en inglés, coreano o chino, clasifica la llamada completa o corre en servidores, y no mide el costo en un teléfono. Un
relevamiento reciente señala además la escasez de datos públicos y la necesidad de diseñar la detección y la
intervención juntas (Triantafyllopoulos et al., 2025).

Lo que falta es un enfoque abierto y evaluable para el español rioplatense y los escenarios argentinos, que procese la
conversación mientras ocurre, corra en el teléfono y mida cuándo avisa respecto del pedido. Este trabajo apunta a eso.

## 1.4. Propuesta y aporte

Este trabajo diseña, implementa y evalúa un prototipo de detección de vishing durante la llamada. El sistema transcribe
el audio en el dispositivo y, cada vez que la otra persona termina de hablar, le pregunta a un modelo de lenguaje chico
qué riesgo hay en lo dicho hasta ese momento. Cuando el riesgo supera un umbral, muestra un único aviso con un motivo
breve. Nada sale del teléfono y el audio no se guarda.

Para evaluarlo se construyó un corpus de conversaciones en español con escenarios argentinos, que incluye estafas y
llamadas legítimas difíciles, con el momento del pedido y del cumplimiento marcados en cada una. El detector se eligió
sobre una parte de ese corpus y se evaluó una sola vez sobre otra parte reservada, con las reglas de lectura escritas
antes de correr. La evaluación se completó con estafas y llamadas legítimas reales de fuentes públicas, y el costo se
midió en dos teléfonos.

El análisis de la conversación durante la llamada no es una idea nueva. El aporte de este trabajo es la combinación
de:

- vishing en español, con escenarios argentinos;
- procesamiento incremental, en el que el detector solo ve lo dicho hasta cada momento;
- un aviso único, con un motivo que la persona puede entender;
- una evaluación centrada en el momento del aviso respecto del pedido y del cumplimiento;
- ejecución completamente local, medida en teléfonos;
- un registro reproducible de cada decisión y cada experimento, incluidos los resultados negativos.

En la literatura revisada no se identificó un corpus que reúna conversaciones fraudulentas y legítimas comparables del
dominio argentino con las marcas de tiempo que exige esta evaluación. Eso no significa que no exista.

## 1.5. Beneficiarios

La beneficiaria directa es la persona que recibe la llamada. El trabajo pone el foco en las personas mayores, por la
gravedad de las pérdidas que pueden sufrir y porque las fuentes oficiales las señalan como blanco de la suplantación.
Ese foco es parcial. Las conversaciones del corpus no fueron producidas por personas mayores y no se hizo una prueba
con usuarios, así que no se afirma un rendimiento particular para ese grupo.

Los beneficiarios indirectos son las entidades suplantadas, que hoy solo pueden advertir con campañas, y los
fabricantes de teléfonos y operadores, para quienes el trabajo documenta una arquitectura abierta, sus decisiones y
sus límites medidos.

## 1.6. Organización del informe

El capítulo 2 fija los objetivos, las preguntas de investigación y el alcance. El capítulo 3 presenta el marco
teórico: la ingeniería social, el reconocimiento del habla, los modelos de lenguaje, la clasificación temprana, el
problema de las falsas alarmas, los sistemas existentes y el marco normativo. El capítulo 4 describe la arquitectura
del sistema y el 5, las tecnologías que lo componen. El capítulo 6 explica las metodologías de trabajo, de
investigación y de evaluación, incluidos el corpus y las métricas. El capítulo 7 recorre las etapas del proyecto: qué
se probó, qué cambió y por qué. El capítulo 8 reúne las comparaciones que sostienen cada decisión, y el 9 presenta la
evaluación final y su discusión. El capítulo 10 concluye y el 11 propone las mejoras futuras y una hoja de ruta para
continuar el trabajo.

---

# Capítulo 2. Objetivos y alcance

## 2.1. Objetivo general

Diseñar, implementar y evaluar un prototipo que analice de manera incremental una conversación de voz en español,
mediante inferencia local, para estimar el riesgo de vishing, identificar maniobras de ingeniería social y emitir una
advertencia contextual antes de una acción crítica, cuantificando su desempeño, sus falsas alarmas, su latencia y su
margen temporal de intervención.

## 2.2. Objetivos específicos

1. Relevar el estado del arte, las modalidades de vishing relevantes en la Argentina y las restricciones técnicas,
   éticas y legales del problema.
2. Definir una taxonomía operativa de maniobras y de pedidos riesgosos.
3. Construir un corpus controlado y documentado de conversaciones de vishing y de llamadas legítimas difíciles en
   español.
4. Comparar alternativas de reconocimiento de voz que corran en el dispositivo.
5. Evaluar reglas de palabras clave como línea base para comparar los detectores candidatos.
6. Desarrollar un detector incremental que considere toda la conversación disponible hasta cada momento.
7. Diseñar advertencias explicables, derivadas de la evidencia de la conversación.
8. Integrar el recorrido audio → transcripción → detección → advertencia en un entorno controlado.
9. Evaluar la detección, las falsas alarmas, la anticipación respecto del pedido, la latencia y el consumo de recursos.
10. Documentar la arquitectura, las decisiones, los resultados, las limitaciones y el trabajo futuro.

## 2.3. Preguntas de investigación

El trabajo se organiza alrededor de dos preguntas:

- **Detección incremental.** ¿Con qué desempeño y con qué tasa de falsas alarmas puede detectarse vishing usando solo
  la parte de la conversación disponible hasta cada momento?
- **Utilidad temporal.** ¿Con cuánto margen respecto del primer pedido riesgoso y del primer cumplimiento puede
  emitirse el aviso?

Las preguntas no presuponen un resultado favorable. Un experimento que muestre poca anticipación, o que un método
simple rinde igual que uno complejo, es un resultado válido si está bien diseñado.

## 2.4. Alcance

**Idioma y escenarios.** Español, con prioridad de la variedad rioplatense y de las modalidades documentadas en la
Argentina. No se afirma representatividad nacional ni regional.

**Llamadas.** El detector se activa en llamadas entrantes de números que no están en la agenda del teléfono. Es la
situación típica del vishing y la misma que usan los productos comerciales comparables. Las consultas que inicia la
propia persona, en las que es normal que le pidan datos, quedan fuera. La aplicación decide si activa el detector; el
modelo recibe solo la transcripción.

> **Estado: propuesta sin discutir.** El alcance de entrantes de números no agendados
> ([ADR 0003](../ingenieria/adr/0003-detector-solo-en-entrantes-de-no-agendados.md)) se usó en la evaluación final,
> pero no está aceptado formalmente.

**Procesamiento.** Todo ocurre en el dispositivo: la transcripción, la detección y el aviso. La conversación no sale
del teléfono y el audio no se guarda. El sistema no consulta modelos remotos.

> **Estado: propuesta sin discutir.** Un modelo remoto se usó como referencia de comparación sobre conversaciones
> ficticias (capítulo 8). [D03](../gestion/MAPA-DECISIONES.md#d03--congelar-alcance-y-contribución) dice que no
> entra ni como referencia: el equipo tiene que actualizarla antes de cerrar este párrafo.

**Detección.** Sobre la transcripción de la llamada en curso, sin memoria de llamadas anteriores. El sistema emite un
solo aviso por llamada, con un motivo breve.

**Prototipo.** Un recorrido completo, desde el audio hasta el aviso, que funciona en vivo sobre una llamada por
internet en la que el sistema recibe la voz de cada persona por separado.

**Evaluación.** La detección se mide sobre conversaciones escritas: un corpus propio y conjuntos externos de llamadas
reales. El reconocimiento de voz se mide aparte, con voz real. La latencia y la memoria se miden en teléfonos.

## 2.5. Exclusiones

| Fuera del alcance | Motivo |
|---|---|
| Analizar llamadas telefónicas comunes desde una aplicación instalada por el usuario | En Android, el audio de una llamada telefónica está reservado a aplicaciones del sistema (Android Developers, s. f.-a, s. f.-b). Un producto real tendría que integrarse con el fabricante (capítulo 4) |
| Biometría de voz y detección de voces clonadas | Es otro problema, con otras técnicas y otros datos |
| Rasgos acústicos (tono, estrés en la voz) para detectar fraude | El audio se usa para transcribir. El análisis del tono queda como mejora futura |
| Reputación del número y detección de números falsificados | Ya existen soluciones para eso, y no ven el contenido de la llamada |
| Medir cuánto cambia la detección entre una transcripción manual y la automática sobre las mismas llamadas | Requería grabar y transcribir a mano todo el corpus. El reconocimiento de voz se midió por separado |
| Evaluar de forma sistemática si el motivo del aviso corresponde a lo que se dijo en la llamada | Los motivos se leyeron en los casos analizados, sin un protocolo de revisión (capítulo 9) |
| Prueba con usuarios | No se midió si el aviso cambia la conducta de la persona |
| Aplicación para el público, otros idiomas, análisis de mensajes y servicios en la nube | Fuera del tiempo y del objetivo del trabajo |

## 2.6. Criterio de éxito

El trabajo es exitoso si responde las preguntas con un procedimiento honesto y reproducible, entrega un recorrido
demostrable de punta a punta y documenta sus límites.

El equipo fijó una meta de referencia: avisar en el 80 % a 85 % de las estafas, con 10 % a 15 % de falsas alarmas,
contando todas las estafas, incluso las que terminan antes de que aparezca un pedido. No es un umbral de aprobación.
Se busca el mejor resultado posible sin ajustar el sistema para alcanzar esa cifra, y el resultado se informa aunque
no la alcance. Además, se pide que el detector no avise por una frase suelta (por ejemplo, «pasame el código») en una
conversación que no tiene nada que ver con una estafa.

---

# Capítulo 3. Marco teórico

Una llamada puede empezar como una consulta bancaria y terminar con una transferencia. Para quien recibe la llamada,
entre esos dos momentos hay una decisión que todavía puede evitar el daño. Para un detector, el desafío consiste en
reconocer el riesgo con lo que se dijo hasta ese instante. La calidad de la transcripción, el contexto disponible y el
momento del aviso condicionan esa posibilidad.

## 3.1. Ingeniería social y vishing

La ingeniería social busca inducir a una persona a revelar información o a actuar en contra de sus intereses mediante
la persuasión o el engaño. Cuando el contacto ocurre por voz, se habla de *vishing* (*voice phishing*).
Triantafyllopoulos et al. (2025) identificaron la escasez de datos públicos de llamadas como una limitación para
investigar su detección y plantearon que la intervención debe considerarse desde el diseño del detector.

Durante una llamada, la apariencia de autoridad puede establecerse antes de que aparezca un pedido explícito. Si
quien llama se presenta como personal del banco, atribuye el contacto a un movimiento sospechoso e insiste en que
la persona permanezca en línea, la sucesión de intervenciones aporta evidencia sobre la intención. Se distinguen tres
elementos de interés. Las **maniobras** son recursos de persuasión, como la suplantación, la urgencia o el
aislamiento. El **pedido de alto riesgo** es la acción que se intenta inducir, como revelar un código de
verificación o autorizar una transferencia. El **cumplimiento** ocurre cuando la persona realiza la acción
solicitada.

Esta distinción orienta la evaluación. Una llamada legítima puede mencionar un código al explicar un procedimiento.
El sentido cambia si el interlocutor le pide a la persona que lo dicte. La evidencia previa al pedido también importa,
porque puede permitir un aviso con más tiempo para actuar. Algunas llamadas fraudulentas terminan sin un pedido
explícito. Se incluyen al medir la detección, aunque en ellas no pueda calcularse la anticipación respecto del pedido.

## 3.2. Modalidades en la Argentina

Las fuentes oficiales argentinas describen varias familias de vishing. La Tabla 3.1 las resume con el pedido típico de
cada una y la fuente que la documenta.

*Tabla 3.1. Familias de vishing documentadas por fuentes argentinas.*

| Familia | Pedido típico | Fuente |
|---|---|---|
| Falso empleado del banco | Código recibido por SMS, clave, transferencia «a una cuenta segura» | BCRA (s. f.-a) |
| Cambio de clave guiado | Cambiar la clave o habilitar un dispositivo siguiendo instrucciones por teléfono | Ministerio de Seguridad de la Nación (s. f.) |
| Falso soporte técnico | Usuario y contraseña, o compartir la pantalla | BCRA (s. f.-a); Banco Galicia (s. f.) |
| Código de WhatsApp | Dictar el código de activación de la cuenta | Gobierno de la Nación Argentina (2022) |
| Falso organismo previsional | Datos personales y bancarios para «cobrar un beneficio» | ANSES (s. f.) |
| Falso premio | Datos personales o de la tarjeta para «retirar el premio» | BCRA (s. f.-b) |
| Familiar en apuros | Una transferencia urgente | Ministerio Público Fiscal de la Nación (s. f.) |
| Falso cambio de billetes | Entregar dinero en efectivo a un supuesto empleado | Ministerio Público Fiscal de la Nación (s. f.) |

La tabla muestra que un mismo pedido puede aparecer bajo identidades distintas. Una transferencia puede surgir tanto
en una falsa gestión bancaria como en una supuesta emergencia familiar. Estas fuentes documentan modalidades y
recomendaciones de prevención. La frecuencia de cada modalidad y el desarrollo de las conversaciones quedan fuera
de lo que permiten establecer.

## 3.3. Reconocimiento automático del habla

Un sistema de reconocimiento automático del habla (ASR, por *automatic speech recognition*) convierte audio en texto.
Para este trabajo importan tres aspectos.

**Transcripción continua o por segmentos.** Un modelo de transcripción continua (*streaming*) entrega texto mientras
la persona habla. Según el sistema, las hipótesis parciales pueden revisarse cuando llega más audio. La
transcripción por segmentos comienza cuando se cierra un fragmento, por ejemplo, al detectar una pausa. En ese caso,
se dispone del fragmento completo al iniciar el reconocimiento, a costa de esperar hasta su cierre. El transductor
con predicción de duración descrito por Xu et al. (2023) estima qué unidad de texto emitir y cuántos pasos avanzar
en el audio. Whisper, en su formulación original, procesa ventanas de audio de duración fija (Radford et al., 2023).

**Detección de actividad de voz.** Para delimitar los fragmentos hay que decidir qué es voz y qué es silencio o
ruido. La forma más simple es un umbral de energía: si la energía de la señal queda por debajo de un valor durante un
tiempo, el fragmento terminó. Un detector de actividad de voz (VAD, por *voice activity detection*) entrenado con
redes neuronales distingue mejor la voz del ruido de fondo, aunque puede partir las frases en lugares inconvenientes.

**La tasa de error por palabra no alcanza.** La medida estándar de calidad es la tasa de error por palabra (WER, por
*word error rate*): la cantidad de palabras sustituidas, eliminadas e insertadas, dividida por la cantidad de palabras
de la referencia. El WER trata a todos los errores por igual, pero su efecto sobre un sistema posterior no es igual.
Balagopalan et al. (2019) muestran que las eliminaciones dañan al clasificador posterior más que las sustituciones y
las inserciones, y Zhou et al. (2022) cuantifican cómo los errores de transcripción desvían el significado en la
detección de intenciones. Para un detector de vishing, perder la palabra «código» o una cifra dictada pesa mucho más
que escribir mal un artículo. Por eso, además del WER, conviene mirar si se conservan los términos críticos.

## 3.4. Clasificación de texto

Decidir si una conversación transcripta es una estafa es un problema de clasificación de texto. Las técnicas
disponibles van de lo más simple a lo más general.

**Reglas de palabras clave.** Una lista de términos («código», «clave», «transferí») que disparan una alerta cuando
aparecen. Son rápidas, transparentes y no necesitan datos de entrenamiento. Su límite es conocido: no distinguen
mencionar de pedir, así que avisan también en las conversaciones legítimas que usan esas palabras.

**Clasificadores supervisados.** Aprenden de conversaciones etiquetadas como legítimas o fraudulentas. Una forma de
representar cada transcripción es mediante la frecuencia del término ponderada por la frecuencia inversa del
documento (TF-IDF, por *term frequency–inverse document frequency*). El peso combina cuántas veces aparece un
término en esa transcripción y en cuántas transcripciones del corpus aparece. Por ejemplo, si «hola» aparece en
casi todas las llamadas y «verificación» en unas pocas, la segunda palabra recibe más peso a igual frecuencia
local (Manning et al., 2008).

Con esos pesos se construye un vector que un clasificador, por ejemplo uno lineal, puede usar para estimar la clase.
Cuando se ponderan palabras aisladas, el vector conserva el vocabulario y pierde su orden. Así, frases como «puede
compartir el código» y «no puede compartir el código» pueden quedar muy cerca en esa representación, pese a sus
sentidos opuestos.

**Codificadores preentrenados.** Los modelos de la familia Transformer (Vaswani et al., 2017) que se entrenan para
representar texto, como BERT (Devlin et al., 2019) y RoBERTa (Liu et al., 2019), producen representaciones que
capturan el contexto de cada palabra. Sobre esas representaciones se entrena un clasificador con pocos ejemplos, o se
ajusta el modelo completo. Para el español existen variantes como RoBERTuito, entrenada con texto de redes sociales
(Pérez et al., 2022).

**Clasificación sin ejemplos (*zero-shot*).** Un modelo entrenado para decidir si un texto implica a otro puede
clasificar sin ejemplos de la tarea: se le pregunta si la conversación implica una frase como «esta llamada es una
estafa» (Yin et al., 2019). Una variante usa modelos que puntúan qué tan relacionados están dos textos. Estas técnicas
miden afinidad entre textos, y la afinidad temática no es lo mismo que la intención.

**Modelos de lenguaje generativos.** Un modelo de lenguaje general recibe una instrucción en lenguaje natural (el
*prompt*) con la conversación y responde con la clasificación. No necesita entrenamiento para la tarea, puede razonar
sobre la conversación completa y puede dar el motivo de su decisión. Su costo es mucho mayor que el de las técnicas
anteriores. La sección siguiente describe sus propiedades.

## 3.5. Modelos de lenguaje y su ejecución en el dispositivo

Un modelo de lenguaje generativo predice la unidad de texto que sigue a una secuencia. Esa unidad, llamada *token*,
puede ser una palabra, parte de ella o un signo de puntuación. Un modelo de lenguaje pequeño (SLM, por *small
language model*) tiene menos parámetros que los modelos de mayor escala. Esa diferencia facilita la ejecución local,
aunque también importan la memoria del dispositivo, la longitud del texto de entrada y el formato de los pesos.
Gemma 4 incluye variantes diseñadas para equipos con recursos limitados (Gemma Team, Google DeepMind, 2026).

**Cuantización.** Consiste en representar los pesos del modelo con menos bits por valor, por ejemplo, con 4 bits
en lugar de 16. Así se reduce la memoria necesaria para almacenar los pesos. Su efecto sobre la latencia depende
del hardware y de cómo se ejecutan las operaciones. El efecto sobre la calidad debe medirse para la tarea y el
modelo elegidos (Dettmers et al., 2023).

**Procesamiento de la entrada y generación de la respuesta.** El cálculo inicial puede procesar en paralelo los
tokens ya disponibles. Para producir una respuesta, cada nuevo token depende de los anteriores. En una llamada,
generar un motivo en cada consulta puede aumentar el tiempo que tarda el detector en volver a estar disponible
para evaluar el turno siguiente.

**Caché del prefijo.** El modelo puede guardar parte de los cálculos hechos sobre una secuencia y reutilizarlos
si la consulta siguiente comienza con los mismos tokens. En este caso, el inicio compartido puede incluir la
instrucción y la parte de la conversación transcripta hasta la consulta anterior. La actualización procesa los
tokens nuevos y consulta los estados ya guardados (Hugging Face, s. f.).

**Sensibilidad a la instrucción.** Con una instrucción y un formato de salida definido, un modelo general clasifica sin
entrenamiento. Pero la calidad depende de cómo se escribe la instrucción: cambios chicos de redacción o de formato
mueven el resultado (Sclar et al., 2024), y una evaluación con una sola instrucción puede llevar a conclusiones que no
se sostienen con otra (Mizrahi et al., 2024). Ajustar la instrucción mirando los errores en un conjunto de casos
tiende a sobreajustarla a esos casos.

**Salida estructurada.** Se le puede pedir al modelo que responda en un formato fijo, por ejemplo un objeto JSON con
campos definidos. Eso permite leer la respuesta de manera automática. El orden de los campos importa: el modelo
escribe en orden, y lo que escribe primero condiciona lo que escribe después.

**Puntaje y calibración.** Si se le pide al modelo un riesgo entre 0 y 1, el resultado es un número generado
como texto. Para interpretarlo como probabilidad haría falta comprobar, por ejemplo, que entre las llamadas con un
puntaje cercano a 0,8 aproximadamente ocho de cada diez fueran fraudulentas. Una alternativa es leer directamente
la probabilidad que el modelo asigna a un token de respuesta, como «sí» o «no». Esa probabilidad describe una
preferencia del modelo por una respuesta y también requiere validación para usarla como estimación del riesgo
(Xiong et al., 2024).

**Ajuste fino.** El ajuste fino especializa un modelo preentrenado mediante ejemplos de una tarea. La adaptación de
bajo rango (LoRA, por *low-rank adaptation*) mantiene fijos los pesos originales y entrena matrices pequeñas que
modifican la salida de algunas capas. Esto reduce la cantidad de parámetros que deben actualizarse durante el
entrenamiento. QLoRA reduce además el consumo de memoria al mantener cuantizados los pesos del modelo base durante
ese proceso (Hu et al., 2022; Dettmers et al., 2023).

Sim y Kim (2025) ajustaron con LoRA una variante en coreano de Llama 3 de 8 mil millones de parámetros. El modelo
puntuó bloques de transcripción con criterios explícitos de vishing y combinó esos puntajes para clasificar cada
llamada. Los autores incluyeron llamadas legítimas difíciles para comprobar si el clasificador distinguía el engaño
de conversaciones que se le parecen. La decisión se evaluó sobre la llamada completa.

Ren et al. (2026), en el preprint *Open-Jev Judgments on CallScreenBench*, estudiaron una alternativa incremental.
Ajustaron Qwen3-4B con LoRA para estimar el riesgo después de cada turno del llamante. El modelo calcula un puntaje
para cada una de las dos clases en un solo paso. Los autores usaron un conjunto de validación para calibrar esos
puntajes y aproximarlos a probabilidades. Así evitaron tener que generar y leer una respuesta de texto en cada
consulta. Frente a una variante generativa del mismo modelo, la mediana de latencia por decisión fue 4,9 veces menor
en una GPU de escritorio. Las llamadas eran sintéticas y los autores informaron que vieron resultados del conjunto de
prueba antes de cerrar la configuración.

Para este proyecto, el antecedente plantea una forma de estudiar si un modelo ajustado puede producir un puntaje útil
al final de cada turno. Queda por medir su calibración en español, su anticipación respecto del pedido y su costo en
un teléfono. El detector evaluado en este trabajo usó Gemma 4 E2B sin ajuste fino. La posible extensión se retoma
en el capítulo 11.

## 3.6. Clasificación temprana

Una clasificación puede acertar y, aun así, llegar después de que la persona haya cumplido el pedido. La
**clasificación temprana** evalúa si es posible decidir con la parte de la llamada observada hasta el momento.
Esperar puede aportar evidencia para distinguir una estafa de una conversación legítima, pero reduce el tiempo
disponible para intervenir.

Losada y Crestani (2016) y Losada et al. (2017) propusieron una medida de error para la detección temprana de
riesgo en textos (ERDE, por *early risk detection error*). La medida penaliza los errores y el retraso, expresado
en cantidad de mensajes leídos. Mori et al. (2018) midieron la precocidad en series temporales como fracción de la
serie observada. La cantidad de turnos desde el inicio de una llamada incluye saludos y otros tramos en los que
todavía puede faltar evidencia de la estafa. La fracción observada, por su parte, requiere conocer la duración total.

En este trabajo se mide la anticipación respecto de dos hechos observables en la conversación, el primer pedido
riesgoso y el primer cumplimiento. Así se puede distinguir un aviso que llega antes de que la persona reciba el
pedido de otro que llega después del pedido pero aún le deja margen para actuar. El capítulo 6 define ambas medidas.

Hay antecedentes directos de esta formulación. Shen et al. (2025) estudian la detección de estafas telefónicas en
tiempo real con un modelo de lenguaje que evalúa la conversación a medida que avanza, y muestran el compromiso entre
detectar más y avisar a tiempo: permitir una respuesta de «incierto» sube la precisión pero atrasa el aviso. Otros
sistemas puntúan cada oración y suavizan los puntajes en el tiempo antes de compararlos con un umbral (SentinelEdge,
2026).

## 3.7. Falsas alarmas y tasa base

Axelsson (2000) mostró, para la detección de intrusiones informáticas, que cuando el evento a detectar es raro las
falsas alarmas son lo que limita la utilidad de un detector. Williams (2021) formaliza cómo la precisión depende de la
prevalencia: si la tasa de falsas alarmas es mayor que cero, la precisión tiende a cero cuando la prevalencia tiende a
cero.

La precisión esperada para una prevalencia *p*, con una proporción *r* de estafas avisadas y una tasa *f* de falsas
alarmas, es:

> precisión(*p*) = *p* · *r* / (*p* · *r* + (1 − *p*) · *f*)

La consecuencia es directa. La precisión que se mide en un corpus con tantas estafas como llamadas legítimas no se
traslada al uso cotidiano, donde la enorme mayoría de las llamadas son legítimas. Por eso conviene informar por
separado la detección y las falsas alarmas, y la precisión solo para prevalencias supuestas.

Una llamada legítima también puede recibir varias consultas al detector. Si las consultas fueran independientes y
cada una tuviera una probabilidad constante *q* de producir una falsa alarma, la probabilidad de recibir al menos una
en *N* consultas sería 1 − (1 − *q*)<sup><em>N</em></sup>. Con un 1 % por consulta y 80 consultas, ese ejemplo da
aproximadamente un 55 % por llamada. En el caso real, las consultas comparten gran parte de la transcripción y pueden
estar correlacionadas. El ejemplo ilustra por qué se mide la proporción de llamadas legítimas que recibieron al menos
un aviso.

## 3.8. Datos para detectar vishing

Los conjuntos de datos públicos de llamadas de estafa son escasos (Triantafyllopoulos et al., 2025). Los que existen
tienen límites para este problema: están en otros idiomas, tienen solo estafas o solo llamadas legítimas, son
sintéticos, o no tienen marcado el momento del pedido. La Tabla 3.2 resume algunos.

*Tabla 3.2. Conjuntos públicos relacionados y sus límites.*

| Conjunto | Contenido | Límite para este trabajo |
|---|---|---|
| KorCCVi (selfcontrol7, s. f.) | Transcripciones automáticas de estafas reales en coreano, publicadas por el regulador financiero de Corea | Solo estafas; otro idioma y otras modalidades |
| Honeypot de Traister et al. (2026) | Llamadas reales de estafa y spam atendidas por un agente automático, en inglés | Sin llamadas legítimas ni audio en la parte pública |
| TeleAntiFraud-28k (2025) | Pares de audio y texto de llamadas de fraude y normales, en chino | Otro idioma y otras modalidades |
| CallCenterEN (AIxBlock, s. f.) | Transcripciones reales de centros de atención, en inglés | Solo legítimas; parte de las llamadas de venta no son legítimas |
| ES-Port (Vicomtech, 2018) | Transcripciones de soporte técnico de una operadora española | Solo legítimas; español de España |
| scam-dialogue (BothBosu, s. f.) | Diálogos sintéticos de estafa y legítimos, en inglés | Sintético y en otro idioma |

La disponibilidad de transcripciones públicas permite contrastar resultados con otros conjuntos. Las diferencias de
idioma, clase y anotación limitan qué se puede medir directamente. Por ejemplo, un conjunto integrado solo por estafas
permite examinar la detección, pero por sí solo no permite estimar las falsas alarmas.

**Datos sintéticos.** Ante la falta de datos reales, una opción es generar conversaciones con modelos de lenguaje. Es
útil para cubrir escenarios y controlar las condiciones, pero tiene un riesgo documentado. Traister et al. (2026)
muestran que modelos que separan perfectamente estafas sintéticas caen a un F1 de entre 0,02 y 0,40 en llamadas
reales, y recomiendan particiones separadas por llamante. Las conversaciones generadas pueden delatar su clase por la
forma (quién inicia la llamada, el largo, el estilo) y no solo por el contenido.

**Reutilizar el conjunto de prueba.** Dwork et al. (2015) muestran que, si se toman decisiones mirando el conjunto de
prueba, sus resultados dejan de ser una estimación válida del rendimiento. Elegir una instrucción, un umbral o un
modelo mirando los casos con los que después se evalúa sobreestima el resultado. De ahí la práctica de separar un
conjunto de desarrollo, sobre el que se decide, de un conjunto reservado que se mira una sola vez.

## 3.9. Sistemas existentes

Las herramientas contra el vishing pueden actuar antes de atender, durante la conversación o sobre el software que
interfiere con la llamada. La Tabla 3.3 organiza los antecedentes según la información que usan para intervenir.

*Tabla 3.3. Antecedentes de protección contra el vishing y señales que analizan.*

| Sistema | Información que analiza | Intervención o alcance informado |
|---|---|---|
| Ventinel (D. Kim et al., 2025) | Cambios de pantalla, contactos y desvíos asociados con aplicaciones maliciosas | Detecta actividad de esas aplicaciones en Android |
| HearMeOut (J. Kim et al., 2022) | Comportamiento de aplicaciones Android | Detecta funciones asociadas con fraudes telefónicos |
| VishGPT (Ampel et al., 2026) | Contenido de la conversación | Detector académico evaluado en conjuntos de prueba |
| Shen et al. (2025) | Transcripción disponible a medida que avanza la llamada | Evalúa la detección durante la conversación |
| Google Scam Detection (Google, s. f.; Google, 2025) | Contenido de la llamada | Procesamiento local y alerta en teléfonos Pixel compatibles |
| Samsung (Samsung Electronics, 2025) | Contenido de la llamada | Procesamiento local y dos niveles de aviso en equipos compatibles |
| Kauto (s. f.-a, s. f.-b) | Número denunciado en la versión inicial anunciada y contenido de la llamada en el piloto | Aviso antes de atender por número o intervención durante la llamada, según la modalidad |

Ventinel y HearMeOut buscan actividad atribuible a aplicaciones maliciosas. Son antecedentes de protección del
teléfono, mientras que los enfoques conversacionales toman como evidencia lo que se dice durante una llamada. En
VishGPT, Ampel et al. (2026) informaron una medida F1 de 87,74 % en su evaluación. Ese resultado caracteriza el
desempeño en sus conjuntos de prueba. Para juzgar la viabilidad de un detector local también hacen falta mediciones
de latencia y memoria en el equipo que ejecuta la inferencia.

### Google Scam Detection y Samsung

La función de Google analiza el contenido de la llamada en el teléfono. Cuando estima que hay riesgo, avisa mediante
una notificación, sonido y vibración. Requiere activación previa y emite un tono audible para informar a ambos
interlocutores de que está habilitada. Google indica que el audio y la transcripción se procesan en el dispositivo
sin conservarse ni enviarse fuera de él. La disponibilidad depende del equipo, del país y de la tarjeta SIM. La
documentación consultada al 29 de noviembre de 2026 no incluye a la Argentina (Google, s. f.; Google, 2025).
Samsung también documentó una función integrada en la aplicación Teléfono de equipos Galaxy compatibles, con dos
niveles de aviso durante la llamada (Samsung Electronics, 2025).

La solicitud de patente *In-call scam detection* describe opciones de diseño que podrían acompañar una alerta,
como un motivo basado en lo que se dijo o preguntas que ayuden a verificar la identidad del interlocutor
(Farafonova et al., 2024). La documentación del producto describe los avisos que recibe el usuario. La solicitud
se usa como fuente de alternativas técnicas para entender esas decisiones.

### Kauto

Kauto es un desarrollo uruguayo orientado especialmente a la protección de personas mayores. En su piloto de
detección en vivo, la persona atiende con el altavoz y la aplicación analiza llamadas de números que no están en
sus contactos. La conversación se transcribe y el sistema actualiza la estimación de riesgo a medida que avanza.
Además de advertir a quien atiende, la propuesta contempla avisar por WhatsApp o por teléfono a un familiar designado
para que pueda intervenir (Kauto, s. f.-a; Universidad ORT Uruguay, 2026).

Al 29 de noviembre de 2026, el sitio del proyecto describía la escucha de la conversación como una función en
piloto. Para la primera versión de Google Play anunciaba una consulta del número entrante contra una lista de
reportes, con aviso antes de atender. Esta distinción determina qué fraude podría detectarse en cada modalidad.
La lista depende de reportes previos. El análisis de la conversación puede formar una estimación con lo que se dice
en ese momento, incluso si el número carece de reportes (Kauto, s. f.-a).

El piloto de Kauto y este trabajo comparten el análisis incremental y la intención de advertir durante una
llamada. Difieren en la captura, el procesamiento y el destinatario del aviso. Kauto usa el altavoz y declara el
uso de Deepgram para transcribir y de Anthropic para analizar. Su política indica que el audio se descarta y que,
en llamadas sospechosas, el número, la categoría y fragmentos con datos sensibles ocultos pueden conservarse
durante un máximo de 90 días. Este trabajo evalúa una arquitectura de procesamiento local,
sin enviar el contenido a proveedores y con aviso a la persona que atiende. También registra cuándo aparece ese
aviso respecto del pedido y del cumplimiento. La documentación pública consultada sobre Kauto no ofrece resultados
con esas referencias temporales que permitan comparar el desempeño de ambos enfoques (Kauto, s. f.-a, s. f.-b).

## 3.10. Privacidad y marco normativo

Analizar una llamada supone procesar lo que dicen ambos interlocutores. La Ley 25.326 establece principios de
pertinencia y finalidad de los datos (art. 4), condiciones para el consentimiento y el deber de informar
(arts. 5 y 6), obligaciones de seguridad y confidencialidad (arts. 9 y 10) y reglas para la cesión (art. 11).
En el diseño evaluado, el reconocimiento y la detección se realizan en el dispositivo. El audio se procesa de
forma transitoria y la transcripción se descarta al finalizar la llamada. Esto reduce los datos conservados
y evita que el detector necesite enviar el contenido a un tercero.

El Código Penal también regula el acceso y la interceptación indebidos de comunicaciones y el entorpecimiento de
las telecomunicaciones (Ley 11.179, arts. 153, 153 bis y 197). La ejecución local aborda la exposición de los datos.
Las obligaciones de informar a los participantes y las condiciones de un eventual despliegue requieren su propio
análisis. Una medida de transparencia documentada es el tono audible que Google utiliza al comenzar la llamada y
con intervalos mientras la función permanece activa (Google, s. f.).

El acceso al audio de una llamada convencional está restringido en Android y en iOS. Android reserva el acceso
directo al flujo telefónico para aplicaciones privilegiadas con el permiso correspondiente (Android Developers,
s. f.-a, s. f.-b). En iOS, CallKit coordina la interfaz de llamada y las sesiones de audio. La aplicación Teléfono
mantiene el control del flujo de una llamada celular, y Apple indica que una aplicación de terceros carece de una
interfaz pública para acceder al audio en vivo de una llamada que no gestiona (Apple Developer Technical Support,
2026). Estas restricciones importan para interpretar el alcance experimental. La captura acústica con altavoz y
una llamada por internet controlada pueden facilitar pruebas, pero usan entradas distintas del acceso directo al
flujo telefónico de la aplicación del sistema.

## 3.11. El espacio que aborda este trabajo

Los antecedentes muestran que es posible analizar una llamada mientras ocurre y que hay distintos modos de
intervenir ante el riesgo. El aporte de este trabajo se concentra en la evaluación de un detector incremental con
inferencia local para conversaciones en español, que incluyen escenarios argentinos. La Tabla 3.4 relaciona las
dimensiones de esa evaluación con las preguntas que dejan los antecedentes.

*Tabla 3.4. Dimensiones del aporte experimental.*

| Dimensión | Aporte del trabajo |
|---|---|
| Conversación en curso | Se evalúa el riesgo a medida que se incorpora cada intervención de quien llama |
| Procesamiento local | Se mide el costo de los componentes en teléfonos y se documentan las condiciones de cada prueba |
| Anticipación del aviso | Se registra su posición respecto del primer pedido riesgoso y del cumplimiento, cuando esos eventos aparecen |
| Falsas alarmas | Se informa la proporción de llamadas legítimas que recibieron un aviso |
| Datos | Se documenta un corpus en español con marcas de pedido y cumplimiento |

Esta formulación permite evaluar dos condiciones para que un aviso resulte útil. Debe llegar cuando la persona
todavía puede actuar y debe evitar interrumpir sistemáticamente las conversaciones legítimas. La metodología
del capítulo 6 define cómo se mide cada condición.

---

# Capítulo 7. Etapas del proyecto

Este capítulo cuenta, una sola vez y en orden, cómo se llegó al sistema que describe el capítulo 4. El proyecto pasó por
ocho etapas, y en cada una cambió la pregunta que había que responder. Cada etapa se presenta con el mismo formato: el
objetivo, lo que se probó, lo que cambió, lo que se mantuvo y lo que se descartó. Acá aparece solo la cifra mínima para
entender cada cambio; las mediciones completas, lado a lado, están en el capítulo 8, y la evaluación final, en el 9.

La Figura 7.1 ubica las etapas en el tiempo.

```mermaid
gantt
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Explorar
    1. Investigación y prefactibilidad        :2026-09-02, 2026-09-23
    2. Laboratorio inicial                    :2026-09-24, 2026-10-12
    section Construir
    3. Primeros componentes y línea base      :2026-10-13, 2026-10-21
    4. Corpus nuevo y elección del modelo     :2026-10-21, 2026-10-31
    5. Voz real y demostración                :2026-10-26, 2026-11-03
    section Revisar y medir
    6. Revisión crítica y configuración final :2026-11-04, 2026-11-18
    7. Mediciones en teléfono                 :2026-11-06, 2026-11-21
    8. Evaluación final y exploración         :2026-11-19, 2026-11-23
```

*Figura 7.1. Etapas del proyecto. Algunas se superponen: la voz real se trabajó mientras se elegía el modelo, y las
mediciones en teléfono acompañaron la revisión de la configuración.*

## 7.1. Investigación y prefactibilidad

**Objetivo.** Acotar el problema antes de construir: qué se quiere detectar, para quién, con qué datos y dentro de qué
límites técnicos y legales.

**Qué se hizo.** Se formuló el problema y se relevaron las modalidades de vishing documentadas por fuentes oficiales
argentinas, que dieron un primer catálogo de escenarios: cada estafa con una contraparte legítima de vocabulario
parecido. Se revisó la literatura y los productos existentes (capítulo 3). Se estudió qué modelos de reconocimiento de
voz y de lenguaje podían correr en un teléfono, y se fijaron criterios de prefactibilidad para la memoria y para la
demora por turno. Se analizó cómo crece la probabilidad de una falsa alarma cuando una llamada larga se revisa muchas
veces, y qué exige la normativa argentina de datos personales.

**Qué quedó definido.** Tres decisiones de esta etapa se mantuvieron hasta el final:

- El procesamiento es local. La conversación no sale del equipo.
- La base experimental es la reproducción de audio grabado como si fuera una llamada en vivo, porque es lo único que
  permite repetir una medición. El detector nunca ve texto que todavía no se dijo.
- La llamada telefónica común queda fuera: el sistema operativo no le entrega ese audio a una aplicación instalada por
  el usuario.

**Qué se descartó.** La detección de voces clonadas, la biometría y la reputación del número, que son otros problemas
(capítulo 2).

## 7.2. Laboratorio inicial

**Objetivo.** Probar si el problema se resuelve como una clasificación de texto, con modelos livianos.

**Qué se probó.** Reglas de palabras clave; un clasificador clásico sobre frecuencias de palabras; un codificador
preentrenado en español (RoBERTuito) con un clasificador encima; y una cascada, en la que el codificador decide los
casos claros y deriva los dudosos a un modelo de lenguaje chico (Llama 3.2 de mil millones de parámetros).

**Qué cambió.** La cascada empeoró al codificador solo: leyendo la llamada turno por turno acertó menos, con las mismas
falsas alarmas, y el modelo chico tardó varios segundos por turno (sección 8.2). El resultado mostró dos cosas. Sumar un
modelo a un clasificador no lo mejora si el modelo recibe solo la parte dudosa. Y lo que distingue una estafa no está en
una frase, sino en hacia dónde va la conversación. El diseño pasó a un modelo de lenguaje que lee toda la transcripción
disponible cada vez que llega una línea nueva.

**Qué se mantuvo.** Las reglas de palabras clave, como la referencia simple contra la que se compara todo lo demás,
hasta la evaluación final. El codificador volvió más adelante con otro papel, el de filtro previo (sección 7.4).

**Qué se descartó.** El clasificador clásico y la cascada.

## 7.3. Primeros componentes y línea base

**Objetivo.** Saber qué tamaño de modelo hace falta, cuánto cuesta y si los resultados se sostienen de una máquina a
otra.

**Qué se probó.**

- **Las reglas como línea base.** Detectaron casi todas las estafas, pero avisaron en más de la mitad de las llamadas
  legítimas: no distinguen mencionar un código de pedirlo.
- **Una misma familia de modelos en tres tamaños** (Qwen 3.5), sobre 53 conversaciones cortas. Más grande no fue mejor.
  El más chico inventaba pedidos que nadie había hecho. El más grande avisaba por sospecha, y con eso avisaba también en
  la mayoría de las legítimas. El intermedio avisaba por la razón correcta, pero tarde y en menos estafas (sección 8.3).
- **La misma prueba sin placa gráfica.** Ningún tamaño respondió a tiempo.
- **La reproducción en otra máquina.** Las decisiones coincidieron en casi todos los casos; los tiempos, no.
- **La primera integración con audio.** Voz sintética, reconocimiento de voz, detector y aviso, de punta a punta.

**Qué cambió.** Apareció la palanca principal para bajar la demora: que el entorno de ejecución reutilice lo que ya leyó
de la conversación, en vez de procesarla entera en cada línea (caché del prefijo, sección 8.8). También apareció un dato
incómodo que acompañó todo el proyecto: la misma configuración, corrida dos veces con la misma semilla, no dio
exactamente el mismo resultado (sección 8.9).

**Qué se mantuvo.** El recorrido completo como forma de probar: cada componente nuevo se integró y se midió dentro de
él.

**Qué se descartó.** La ejecución sin aceleración como objetivo, y la idea de que alcanzaba con elegir un modelo más
grande.

## 7.4. Corpus nuevo y elección del modelo

**Objetivo.** Elegir el modelo con más datos y bajar el costo de consultarlo en cada línea.

**Qué se probó.**

- **Un corpus más grande.** A las 53 conversaciones se sumaron 297 generadas con asistencia de un modelo, con estafas
  que terminan antes del pedido y llamadas legítimas con pedidos razonables. De ellas, 200 se apartaron como test
  (capítulo 6).
- **Un prompt corregido mirando los errores.** Sobre las 53 conversaciones que se habían mirado, bajó mucho las falsas
  alarmas. Sobre el corpus nuevo, con el mismo modelo, perdió cerca de dos tercios de las estafas que detectaba el
  prompt original (sección 8.5).
- **Combinar detectores.** Se evaluaron cientos de combinaciones de reglas, modelo, umbrales y persistencia. Ninguna
  logró a la vez avisar casi todas las estafas y casi ninguna llamada legítima.
- **Un filtro previo.** Para no consultar al modelo en cada línea se entrenó un clasificador liviano, sobre el
  codificador de la etapa 2, que mira cada línea y despierta al modelo solo ante algo sensible.
- **Diez modelos, con y sin filtro,** sobre veinte conversaciones. La mejor combinación fue Gemma 4 E2B con el filtro:
  avisó todas las estafas, sin falsas alarmas y con menos de la mitad de las consultas (secciones 8.3 y 8.4).
- **Pedirle menos salida al modelo.** Escribir solo el riesgo fue varias veces más rápido que escribir la respuesta
  completa (sección 8.6).
- **Modelos que puntúan la afinidad entre dos textos,** usados como detector sin entrenamiento. Midieron el tema de la
  conversación y no la intención de quien llama (sección 8.2).

**Qué cambió.** Se eligió Gemma 4 E2B. Y el prompt corregido dejó la lección de método más importante del proyecto: fue
el primer sobreajuste. Un cambio decidido mirando los resultados no se sostuvo en datos nuevos. De ahí sale la práctica
de escribir la regla de decisión antes de correr cada experimento (capítulo 6).

**Qué se mantuvo.** El test apartado, sin mirar. La idea de pedir menos salida, que volvió en las etapas 6 y 7.

**Qué se descartó.** El prompt corregido, la combinación de detectores y los modelos de afinidad entre textos. El filtro
previo quedó adoptado en esta etapa y salió en la 6.

## 7.5. Voz real y demostración

**Objetivo.** Que el recorrido funcione con voz de personas, en una llamada de verdad.

**Qué se probó.**

- **El reconocedor de voz elegido con voz sintética** (Zipformer, que transcribe mientras se habla). Con voz real
  transcribió mal.
- **Parakeet,** que transcribe por frases, con dos formas de cortar la frase: un detector de actividad de voz (Silero),
  o la energía del audio con Silero solo como filtro de lo que no es voz. La segunda dio menos errores y no partió las
  frases (sección 8.1).
- **La captura del audio.** El prototipo toma por separado el micrófono de la persona y el audio de la otra parte en una
  videollamada. Cada voz llega por su canal, sin necesidad de separar hablantes.
- **Nueve llamadas guionadas con dos voces.** El recorrido funcionó de punta a punta, con aviso en las estafas y sin
  aviso en las legítimas. La consulta al modelo tardó varios segundos en la computadora de la demostración.
- **El mismo modelo de lenguaje como reconocedor de voz,** para tener un componente menos. Transcribió peor que
  Parakeet, perdió cifras dictadas y fue mucho más lento (sección 8.1).

**Qué cambió.** El reconocedor de voz. Y una segunda lección de método, que se repitió en la etapa 8: lo que se mide con
datos sintéticos no anticipa lo que pasa con datos reales.

**Qué se mantuvo.** Parakeet con corte por energía y filtro Silero es el reconocedor del sistema final. La captura por
canal es la de la demostración.

**Qué se descartó.** Zipformer, el corte solo con el detector de actividad de voz y el modelo de lenguaje como
reconocedor. Que el modelo escuche el audio directamente no se midió, y queda como mejora futura (capítulo 11).

En esta etapa se perdió el audio original de las nueve llamadas, y con él la posibilidad de repetir esas mediciones
(sección 7.10).

## 7.6. Revisión crítica y configuración final

**Objetivo.** Comprobar si la configuración elegida con veinte conversaciones se sostenía con todas las de desarrollo, y
fijar lo que se iba a evaluar.

No se sostuvo. Sobre 150 conversaciones avisó menos estafas y dio más falsas alarmas que en la matriz de la etapa 4,
lejos de la meta de referencia (capítulo 2). La revisión que siguió desarmó varias cosas que se daban por buenas.

**Qué se probó y qué se encontró.**

- **Repetir.** La misma configuración, corrida dos veces, movió uno o dos casos. Desde entonces, una diferencia de ese
  tamaño se trató como ruido (sección 8.9).
- **Retocar el prompt.** Tres versiones nuevas casi no movieron el resultado. Entre catorce condiciones, qué
  conversación era explicó la mayor parte de la variación, y qué prompt se usaba, casi nada (sección 8.5).
- **Por qué el filtro previo bajaba las falsas alarmas.** Al revisarlas una por una se vio que casi todas desaparecían
  porque el filtro no había despertado al modelo ante una línea sensible. Era un punto ciego, no un filtrado. El filtro
  se había entrenado para distinguir estafas de llamadas legítimas, y lo que hacía falta era una compuerta que dejara
  pasar todo lo sensible, también en las legítimas. Además, la pista que le pasaba al modelo le hacía perder estafas
  (sección 8.4).
- **Leer la probabilidad que el modelo le asigna a la respuesta,** para tener un puntaje continuo en vez de un número
  escrito. No detectó más que el número escrito (sección 8.6).
- **Acotar el alcance.** En desarrollo, la mayoría de las falsas alarmas caía en llamadas que había iniciado la propia
  persona, donde es normal que le pidan datos. El detector pasó a activarse solo en llamadas entrantes de números no
  agendados, como los productos comparables, y se escribieron llamadas legítimas nuevas para ese alcance, con un grupo
  aparte para el test (capítulo 6).
- **Cortar la salida.** El modelo escribe solo el riesgo. El motivo se pide en una segunda consulta, únicamente cuando
  hay aviso (sección 8.6).
- **Cambiar la pregunta del prompt.** En lugar de preguntar si hay un pedido peligroso, el prompt pregunta por la
  intención de quien llama: hacia dónde lleva la conversación. Con eso el aviso empezó a llegar antes del pedido, y
  aparecieron las estafas que terminan sin pedir nada, que un detector de pedidos no puede ver (sección 8.5).
- **Consultar menos.** El modelo se consulta al cerrar cada turno de la otra persona, y no en cada línea (sección 8.7).
- **Una revisión con criterio de producto.** Se escribió cuándo le sirve un aviso a la persona, se revisaron una por una
  las llamadas legítimas de desarrollo y se compararon tres variantes del prompt de intención.

**Qué cambió.** Casi todo el detector: el filtro previo salió, cambió el alcance, cambió la pregunta del prompt, se
cortó la salida y cambió el momento de la consulta. La configuración quedó fijada antes de mirar el test.

En la revisión de producto, ninguna de las tres variantes superó la regla escrita antes de correr, que dejaba la
configuración como estaba. Aun así se adoptó una de ellas, la que suma los consejos oficiales de bancos y organismos,
después de ver los resultados de desarrollo, donde detectaba lo mismo. Es la única decisión del detector tomada por
fuera de la regla, y se declara como amenaza a la validez (capítulo 9).

> **Estado: propuesta sin discutir.** El alcance de entrantes de números no agendados y la práctica de escribir las
> reglas antes de correr se usaron en la evaluación final, pero no están aceptados formalmente por el equipo.

**Qué se mantuvo.** Gemma 4 E2B, el reconocedor de voz, el aviso único por llamada y el test sin mirar.

**Qué se descartó.** El filtro previo, la pista al modelo, la lectura de la probabilidad y un campo adicional para
marcar el pedido crítico, que bajaba las falsas alarmas pero hacía llegar tarde varios avisos. El rediseño del filtro
como compuerta de lo sensible y el ajuste fino del modelo quedan como mejoras futuras (capítulo 11).

## 7.7. Mediciones en teléfono

**Objetivo.** Saber si el detector entra en un teléfono y responde a tiempo.

**Qué se probó.**

- **La configuración de la etapa 4 en un teléfono de gama media** (Samsung Galaxy A56), sin aceleración por placa
  gráfica. Con la respuesta completa del modelo, cada actualización tardó varios segundos: demasiado para una
  conversación.
- **La configuración fijada, en el mismo teléfono.** Con la salida cortada, la demora bajó a menos de la mitad, todavía
  por encima del criterio de prefactibilidad. Mostrar el aviso sin esperar el motivo adelantó varios segundos el primer
  aviso.
- **Otros ajustes del entorno de ejecución** (hilos, tamaño de lote, caché). Aceleraban, pero cambiaban el riesgo en
  algunas líneas.
- **La configuración final en un teléfono de gama alta** (iPhone 15 Pro Max), con aceleración. Respondió en menos de un
  segundo por turno, también con el reconocimiento de voz corriendo a la vez, y los dos entraron en memoria.
- **Generar solo el número.** Si el comienzo de la respuesta ya está escrito y el modelo completa solo el número del
  riesgo, la demora baja a poco más de la mitad. En las conversaciones de desarrollo, ningún aviso cambió.

Las mediciones están en la sección 8.8, y las de la configuración final, en el capítulo 9.

**Qué cambió.** La primera medición en teléfono fue la que obligó a rediseñar la salida del modelo en la etapa 6. La
referencia de hardware pasó de la gama media a la gama alta. Y el entorno de ejecución pasó a tratarse como parte de la
configuración: con el mismo entorno el riesgo se repite, y cualquier cambio en él lo mueve (sección 8.9).

**Qué se mantuvo.** El modelo y el prompt: lo que se aceleró fue la forma de consultarlo.

**Qué se descartó.** Los ajustes del entorno que cambiaban el riesgo.

Lo que no se midió: el recorrido completo en un teléfono, con la transcripción del reconocedor como entrada del detector
y con audio de una llamada. En el iPhone los dos componentes corrieron a la vez, pero el detector leyó el texto
original.

## 7.8. Evaluación final y exploración posterior

**Objetivo.** Medir una sola vez la configuración fijada, sobre conversaciones que no intervinieron en ninguna elección,
y compararla con llamadas reales.

**Qué se hizo.** Antes de correr se sumaron dos conjuntos externos de llamadas reales, traducidas: estafas de Corea y
llamadas legítimas de call center de Estados Unidos (capítulo 6). La evaluación corrió una vez, con el código y la
configuración fijados de antemano, sobre el test reservado y sobre los dos conjuntos reales. En los mismos casos se
corrieron las dos referencias simples: las reglas de palabras clave y el prompt anterior, el que pregunta por el pedido.

**Qué se encontró.** Lo que se había medido en desarrollo se sostuvo en el test: el detector avisó a tiempo en dos de
cada tres estafas, y también avisó todas las estafas reales. Lo que desarrollo no podía mostrar apareció en las llamadas
legítimas reales, donde avisó en casi dos de cada tres, contra algo más de una de cada cuatro en las legítimas
generadas. Las conversaciones generadas sobreestimaban cuánto acierta el detector con las llamadas legítimas. Los
resultados completos y su discusión están en el capítulo 9.

**Exploración posterior.** Después de la evaluación se probaron trece candidatos sobre los conjuntos reales, entre
prompts nuevos y políticas de aviso, con la regla escrita antes. Ninguno bajó las falsas alarmas reales sin perder
estafas: cambiar el prompt movió cuánto avisa el detector, no a quién. La misma configuración, corrida con las
conversaciones en otro orden, movió hasta seis casos de una cifra. También se probó sumar al modelo una regla que mira
solo si la otra persona pide dictar un código, transferir o instalar algo; subió los avisos a tiempo sin sumar falsas
alarmas, pero se escribió después de leer los fallos del test. Nada de esto cambió la configuración ni reemplaza a la
evaluación final (capítulo 9).

> **Estado: propuesta sin discutir.** La regla de pedido crítico y la lectura de los fallos de la evaluación final no
> se discutieron en equipo.

> **Estado: propuesta sin discutir.** Después de la evaluación se corrió también una comparación exploratoria con un
> modelo remoto, sobre conversaciones de desarrollo (sección 8.10). El alcance vigente lo excluye incluso como
> referencia: el equipo tiene que resolverlo antes de cerrar este párrafo.

**Qué se mantuvo.** La configuración evaluada es la del sistema final. El único cambio posterior es el de la etapa 7: en
el teléfono, el modelo genera solo el número.

## 7.9. Cómo evolucionó la configuración

La Tabla 7.1 resume qué cambió en cada componente entre la primera versión que funcionó y la final.

| Componente | Primera versión | Versión final | Por qué cambió |
|---|---|---|---|
| Familia de detector | Clasificador de texto, con una cascada hacia un modelo chico | Un modelo de lenguaje que lee toda la conversación disponible | La cascada empeoró al clasificador solo: la señal está en el rumbo de la conversación (etapa 2) |
| Modelo | Qwen 3.5, en tres tamaños | Gemma 4 E2B | Fue el mejor de diez modelos, y más grande no fue mejor (etapas 3 y 4) |
| Filtro previo | Un clasificador liviano que despierta al modelo | Sin filtro | Lo que parecía filtrado era un punto ciego (etapa 6) |
| Pregunta del prompt | ¿Hay un pedido peligroso? | ¿Cuál es la intención de quien llama?, con el alcance y los consejos oficiales | El detector de pedidos avisa en el pedido y no ve las estafas sin pedido (etapa 6) |
| Salida del modelo | Riesgo, alerta, motivo y evidencia en cada consulta | Solo el riesgo; el motivo, en otra consulta y solo al avisar | La respuesta completa no entraba en tiempo en el teléfono (etapas 6 y 7) |
| Cuándo se consulta | En cada línea | Al cerrar cada turno de la otra persona | Menos consultas, sin perder avisos (etapa 6) |
| Regla de aviso | La primera respuesta que marca alerta | Un solo aviso, la primera vez que el riesgo llega al umbral | Sale de cortar la salida: el campo de alerta ya no se genera (etapa 6) |
| Alcance | Cualquier llamada | Entrantes de números no agendados | Las llamadas que inicia la persona daban la mayoría de las falsas alarmas (etapa 6) |
| Reconocimiento de voz | Zipformer, mientras se habla | Parakeet por frases, con corte por energía y filtro Silero | El primero falló con voz real (etapa 5) |
| Captura de audio | Reproducción de audio grabado | Reproducción para medir; captura por canal sobre una videollamada para la demostración | Hacía falta una llamada en vivo con las dos voces separadas (etapa 5) |
| Hardware de referencia | Teléfono de gama media | Teléfono de gama alta | En la gama media la demora no entra en el criterio (etapa 7) |

*Tabla 7.1. Evolución de la configuración, por componente.*

Lo que no cambió desde la etapa 1: el procesamiento local, el detector que solo ve lo dicho hasta cada momento, el aviso
único por llamada, las reglas de palabras clave como referencia y la reproducción de audio grabado como base para medir.

## 7.10. Riesgos principales

La Tabla 7.2 reúne los riesgos que más pesaron, lo que se hizo con cada uno y cómo terminó.

| Riesgo | Qué se hizo | Cómo terminó |
|---|---|---|
| Que un corpus generado no represente las llamadas reales | Llamadas legítimas difíciles en el corpus; dos conjuntos reales externos en la evaluación final | Ocurrió. Las llamadas generadas resultaron más fáciles que las reales. Es el límite principal del trabajo (capítulo 9) |
| Que las falsas alarmas vuelvan inútil el aviso | Acotar el alcance; revisar las legítimas una por una; probar otros prompts | Ocurrió en las llamadas reales y no se corrigió cambiando el prompt. Condiciona cómo puede presentarse el aviso |
| Ajustar el sistema a los datos con los que se lo evalúa | Test apartado y mirado una sola vez; reglas de decisión escritas antes de correr | Controlado en el test. En desarrollo ocurrió una vez, con el prompt corregido (etapa 4), y de ahí salió la práctica |
| Que el modelo sea demasiado pesado para un teléfono | Cortar la salida, consultar por turno, generar solo el número, medir en dos teléfonos | Ocurrió en la gama media. En la gama alta la demora entra en el criterio. Falta el recorrido completo en un teléfono |
| Que el reconocimiento de voz falle con voz real | Medir con voces y ruido reales, y mirar los términos críticos además del error global | Ocurrió con el primer reconocedor, que se reemplazó. El efecto del reconocedor sobre la detección no se midió |
| Evaluar sin una referencia humana revisada | Marcas de pedido y cumplimiento por conversación; una revisión humana a ciegas, que quedó incompleta | Ocurrió. La evaluación final corrió con marcas sin revisión humana completa ni medida de acuerdo |
| Que una mejora aparente sea ruido | Repetir cada candidata; tratar una diferencia de dos casos como ruido | Controlado desde la etapa 6. Varias comparaciones anteriores estaban dentro de ese margen |
| Perder grabaciones con voz real | Audio fuera del repositorio, con resguardo | Ocurrió: se perdió el audio original de las nueve llamadas. Se agregó al procedimiento una copia al terminar cada corrida |
| Que la demostración falle en vivo | Una llamada de ejemplo reproducida en tiempo real como alternativa, y un video | Mitigado |

*Tabla 7.2. Riesgos principales y su desenlace.*

> **Corregir:** confirmar si la demostración se ensayó en la sala y con la computadora que se va a usar en la defensa.

---

# Referencias

> **Nota de edición.** Estilo APA 7.ª edición, en orden alfabético. Se suman entradas a medida que se redactan los
> capítulos; cada entrada lleva al lado los capítulos que la citan. Las marcadas con † tienen datos incompletos
> (autores o publicación) y hay que completarlas desde la fuente original antes de la entrega. Las fuentes web llevan
> la fecha de consulta registrada en el repositorio. Esta nota y los capítulos entre corchetes se borran en la versión
> final.

Administración Nacional de la Seguridad Social. (s. f.). *ANSES nunca solicita datos personales, claves o información
bancaria*. Recuperado el 23 de septiembre de 2026, de
https://www.anses.gob.ar/noticias/anses-nunca-solicita-datos-personales-claves-o-informacion-bancaria-0 [1, 3]

† AIxBlock. (s. f.). *92k real-world call center scripts (English)* [Conjunto de datos]. Hugging Face.
https://huggingface.co/datasets/AIxBlock/92k-real-world-call-center-scripts-english [3]

Ampel, B., Samtani, S., & Chen, H. (2026). Automatically detecting voice phishing: A large audio model approach
(VishGPT). *MIS Quarterly, 50*(2). https://aisel.aisnet.org/misq/vol50/iss2/9/ [1, 3]

Android Developers. (s. f.-a). *MediaRecorder.AudioSource*. https://developer.android.com/reference/android/media/MediaRecorder.AudioSource [2, 3]

Android Developers. (s. f.-b). *Sharing audio input*. https://developer.android.com/media/platform/sharing-audio-input [2, 3]

Apple Developer Technical Support. (2026, agosto). *Is there any supported API for a third party app to access live
audio from a call it isn't itself carrying?* [Respuesta en foro]. Apple Developer Forums.
https://developer.apple.com/forums/thread/841340 [3]

Axelsson, S. (2000). The base-rate fallacy and the difficulty of intrusion detection. *ACM Transactions on
Information and System Security, 3*(3), 186–205. https://doi.org/10.1145/357830.357849 [3]

Balagopalan, A., Shkaruta, K., & Novikova, J. (2019). *Impact of ASR on Alzheimer's disease detection: All errors are
equal, but deletions are more equal than others* [Preprint]. arXiv. https://arxiv.org/abs/1904.01684 [3]

Banco Central de la República Argentina. (s. f.-a). *Cómo prevenir estafas virtuales*. Recuperado el 23 de septiembre
de 2026, de https://www.bcra.gob.ar/como-prevenir-estafas-virtuales/ [1, 3]

Banco Central de la República Argentina. (s. f.-b). *Recomendaciones en el Día Internacional de la Seguridad de la
Información*. Recuperado el 23 de septiembre de 2026, de
https://www.bcra.gob.ar/noticias/recomendaciones-en-el-dia-internacional-de-la-seguridad-de-la-informacion/ [3]

Banco Galicia. (s. f.). *Alerta por estafa de pantalla compartida*. Recuperado el 17 de septiembre de 2026, de
https://www.galicia.ar/personas/educacion-financiera/alerta-por-estafa-de-pantalla-compartida [3]

† BothBosu. (s. f.). *scam-dialogue* [Conjunto de datos]. Hugging Face.
https://huggingface.co/datasets/BothBosu/scam-dialogue [3]

Dettmers, T., Pagnoni, A., Holtzman, A., & Zettlemoyer, L. (2023). QLoRA: Efficient finetuning of quantized LLMs. En
*Advances in Neural Information Processing Systems 36*. https://arxiv.org/abs/2305.14314 [3]

Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for
language understanding. En *Proceedings of the 2019 Conference of the North American Chapter of the Association for
Computational Linguistics* (pp. 4171–4186). https://doi.org/10.18653/v1/N19-1423 [3]

Dwork, C., Feldman, V., Hardt, M., Pitassi, T., Reingold, O., & Roth, A. (2015). The reusable holdout: Preserving
validity in adaptive data analysis. *Science, 349*(6248), 636–638. https://doi.org/10.1126/science.aaa9375 [3]

Farafonova, L., & Kafka, S. (2024, 13 de noviembre). Safer with Google: New intelligent, real-time protections on
Android to keep you safe. *Google Online Security Blog*.
https://security.googleblog.com/2024/11/new-real-time-protections-on-Android.html [1, 3]

Farafonova, L., Geng, Y., Abdullah, U., & Chiou, R. (2024). *In-call scam detection* (Publicación de solicitud de
patente de EE. UU. N.º US 2024/0388655 A1). Google LLC. https://patents.google.com/patent/US20240388655A1/en [1, 3]

Gemma Team, Google DeepMind. (2026). *Gemma 4 model card*. Recuperado el 6 de noviembre de 2026, de
https://ai.google.dev/gemma/docs/core/model_card_4 [3]

Gobierno de la Nación Argentina. (2022). *Recomendaciones para evitar fraudes en WhatsApp*.
https://www.argentina.gob.ar/sites/default/files/2022/07/recomendaciones_evitar_fraudes_whatsapp.pdf [1, 3]

Google. (s. f.). *Use Scam Detection*. Ayuda de la app Teléfono. Recuperado el 29 de noviembre de 2026, de
https://support.google.com/phoneapp/answer/15654065 [1, 3]

Google. (2025, 4 de marzo). New AI-powered scam detection features to help protect you on Android. *The Keyword*.
https://blog.google/security/new-ai-powered-scam-detection-features/ [1, 3]

† GSMA. (2025). *Case study: Real-time on-device vishing detection and anti-deepvoice protection*.
https://www.gsma.com/solutions-and-impact/technologies/security/scams/wp-content/uploads/2025/08/Case-Study_Real-time-On-device-Vishing-Detection-and-Anti-DeepVoice-Protection-v2.pdf [1]

Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., & Chen, W. (2022). LoRA: Low-rank
adaptation of large language models. En *International Conference on Learning Representations*.
https://arxiv.org/abs/2106.09685 [3]

Hugging Face. (s. f.). *Cache strategies*. Transformers. Recuperado el 29 de noviembre de 2026, de
https://huggingface.co/docs/transformers/en/kv_cache [3]

Kauto. (s. f.-a). *Kauto*. Recuperado el 29 de noviembre de 2026, de https://kauto.app/ [3]

Kauto. (s. f.-b). *Política de privacidad*. Recuperado el 29 de noviembre de 2026, de
https://kauto.app/privacidad [3]

Kim, D., O, S., Ban, Y., Park, J., Joo, K., & Cho, H. (2025). Ventinel: Automated detection of Android vishing apps
using optical character recognition. *Future Internet, 17*(1), Artículo 24. https://doi.org/10.3390/fi17010024 [3]

Kim, J., Kim, J., Wi, S., Kim, Y., & Son, S. (2022). HearMeOut: Detecting voice phishing activities in Android. En
*Proceedings of the 20th Annual International Conference on Mobile Systems, Applications and Services* (pp. 422–435).
ACM. https://doi.org/10.1145/3498361.3538939 [3]

Ley 11.179. (1921). *Código Penal de la Nación Argentina* (arts. 153, 153 bis y 197). Boletín Oficial de la República
Argentina. [3]

Ley 25.326. (2000). *Protección de los datos personales*. Boletín Oficial de la República Argentina. [3]

Liu, Y., Ott, M., Goyal, N., Du, J., Joshi, M., Chen, D., Levy, O., Lewis, M., Zettlemoyer, L., & Stoyanov, V. (2019).
*RoBERTa: A robustly optimized BERT pretraining approach* [Preprint]. arXiv. https://arxiv.org/abs/1907.11692 [3]

Losada, D. E., & Crestani, F. (2016). A test collection for research on depression and language use. En
*Experimental IR meets multilinguality, multimodality, and interaction: CLEF 2016*. Springer.
https://doi.org/10.1007/978-3-319-44564-9_3 [3]

Losada, D. E., Crestani, F., & Parapar, J. (2017). eRISK 2017: CLEF lab on early risk prediction on the internet:
Experimental foundations. En *Experimental IR meets multilinguality, multimodality, and interaction: CLEF 2017*.
Springer. https://doi.org/10.1007/978-3-319-65813-1_30 [3]

Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to information retrieval*. Cambridge University Press.
https://nlp.stanford.edu/IR-book/html/htmledition/tf-idf-weighting-1.html [3]

Ministerio de Seguridad de la Nación. (s. f.). *Recomendaciones para evitar estafas en internet*. Recuperado el 17 de
septiembre de 2026, de https://www.argentina.gob.ar/seguridad/ciberdelito/recomendaciones-para-evitar-estafas-en-internet [3]

Ministerio Público Fiscal de la Nación. (s. f.). *La Unidad Fiscal Especializada en Investigación Criminal Compleja
advierte sobre estafas telefónicas a personas mayores*. Recuperado el 23 de septiembre de 2026, de
https://www.fiscales.gob.ar/procuracion-general/la-unidad-fiscal-especializada-en-investigacion-criminal-compleja-advierte-sobre-estafas-telefonicas-a-personas-mayores/ [1, 3]

Mizrahi, M., Kaplan, G., Malkin, D., Dror, R., Shahaf, D., & Stanovsky, G. (2024). State of what art? A call for
multi-prompt LLM evaluation. *Transactions of the Association for Computational Linguistics, 12*.
https://arxiv.org/abs/2401.00595 [3]

Mori, U., Mendiburu, A., Dasgupta, S., & Lozano, J. A. (2018). Early classification of time series by simultaneously
optimizing the accuracy and earliness. *IEEE Transactions on Neural Networks and Learning Systems, 29*(10), 4569–4578.
https://doi.org/10.1109/TNNLS.2017.2764939 [3]

Pérez, J. M., Furman, D. A., Alonso Alemany, L., & Luque, F. M. (2022). RoBERTuito: A pre-trained language model for
social media text in Spanish. En *Proceedings of the Thirteenth Language Resources and Evaluation Conference*.
European Language Resources Association. https://aclanthology.org/2022.lrec-1.785 [3]

Radford, A., Kim, J. W., Xu, T., Brockman, G., McLeavey, C., & Sutskever, I. (2023). Robust speech recognition via
large-scale weak supervision. En *Proceedings of the 40th International Conference on Machine Learning*. PMLR.
https://arxiv.org/abs/2212.04356 [3]

Ren, S., Zewde, K., Shen, X., Zhou, Y., Ng, D., Raj, A., Duong, T., Zhang, Y., & Tiangratanakul, N. (2026).
*Open-Jev judgments on CallScreenBench: Calibrated one-pass scam screening with a small language model* (versión 2)
[Preprint]. arXiv. https://arxiv.org/abs/2609.23959v2 [3]

Samsung Electronics. (2025, 21 de agosto). *삼성전자 갤럭시 스마트폰, AI로 '보이스피싱', '스팸' 한 번에 차단* [Los teléfonos
Samsung Galaxy bloquean con IA el vishing y el spam]. Samsung Newsroom Korea.
https://news.samsung.com/kr/삼성전자-갤럭시-스마트폰-ai로-보이스피싱-스팸-한 [3]

Sclar, M., Choi, Y., Tsvetkov, Y., & Suhr, A. (2024). Quantifying language models' sensitivity to spurious features in
prompt design or: How I learned to start worrying about prompt formatting. En *International Conference on Learning
Representations*. https://arxiv.org/abs/2310.11324 [3]

† selfcontrol7. (s. f.). *Korean Voice Phishing Detection (KorCCVi v2)* [Conjunto de datos; transcripciones, no
redistribuibles]. GitHub. https://github.com/selfcontrol7/Korean_Voice_Phishing_Detection [3]

† SentinelEdge. (2026). En *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing:
System Demonstrations*. https://aclanthology.org/2026.emnlp-demos.60/ [3]

† Shen et al. (2025). *«It warned me just at the right moment»* [Preprint]. arXiv. https://arxiv.org/abs/2502.03964 [1, 3]

Sim, J. Y., & Kim, S. H. (2025). *Detecting voice phishing with precision: Fine-tuning small language models*
[Preprint]. arXiv. https://doi.org/10.48550/arXiv.2506.06180 [1, 3]

† SK Telecom. (s. f.). [Servicio de detección de vishing en el teléfono]. SK Telecom Newsroom.
https://news.sktelecom.com/221425 [1]

† TeleAntiFraud-28k. (2025). [Preprint]. arXiv. https://arxiv.org/abs/2503.24115 [3]

Traister, E., Ng, D. T., Zhang, S., Guo, H., Duong, T., Wu, T., Zhou, Y., Shen, X., Wu, J., & Ren, S. (2026). *A
corpus of real scam- and spam-call conversations from an active voice-agent honeypot* [Preprint]. arXiv.
https://doi.org/10.48550/arXiv.2609.29528 [3]

† Triantafyllopoulos, A., et al. (2025). Vishing: Detecting social engineering in spoken communication. *Computer
Speech & Language*. https://doi.org/10.1016/j.csl.2025.101802 [1, 3]

Universidad ORT Uruguay. (2026, 26 de octubre). *Crearon una aplicación con IA para prevenir estafas y ganaron una
hackatón*. Facultad de Ingeniería.
https://fi.ort.edu.uy/novedades/crearon-una-aplicacion-con-ia-para-prevenir-estafas-y-ganaron-una-hackaton [3]

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017).
Attention is all you need. En *Advances in Neural Information Processing Systems 30*. https://arxiv.org/abs/1706.03762 [3]

Vicomtech. (2018). *ES-Port corpus* [Conjunto de datos, CC BY-SA 3.0 ES]. GitHub.
https://github.com/Vicomtech/esport-corpus [3]

Williams, C. K. I. (2021). The effect of class imbalance on precision-recall curves. *Neural Computation, 33*(4),
853–857. https://doi.org/10.1162/neco_a_01362 [3]

Xiong, M., Hu, Z., Lu, X., Li, Y., Fu, J., He, J., & Hooi, B. (2024). Can LLMs express their uncertainty? An empirical
evaluation of confidence elicitation in LLMs. En *International Conference on Learning Representations*.
https://arxiv.org/abs/2306.13063 [3]

Xu, H., Jia, F., Majumdar, S., Huang, H., Watanabe, S., & Ginsburg, B. (2023). Efficient sequence transduction by
jointly predicting tokens and durations. En *Proceedings of the 40th International Conference on Machine Learning*.
PMLR. https://arxiv.org/abs/2304.06795 [3]

† Yin, W., Hay, J., & Roth, D. (2019). Benchmarking zero-shot text classification: Datasets, evaluation and entailment
approach. En *Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th
International Joint Conference on Natural Language Processing*. https://arxiv.org/abs/1909.00161 [3]

Zhou, P., Chong, D., Wang, H., & Zeng, Q. (2022). *Calibrate and refine! A novel and agile framework for ASR-error
robust intent detection* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2205.11008 [3]

