---
title: Detección local e incremental de vishing para llamadas en español
subtitle: |
  ![Logo de la Universidad del Norte Santo Tomás de Aquino](logo-unsta.png){width=39%}\
  Universidad del Norte Santo Tomás de Aquino\
  Facultad de Ingeniería\
  Ingeniería en Informática · Plan 2008\
  Proyecto Final Integrador\
  Tutor · Ing. Ernesto Rico\
  2026
author:
  - Ignacio Albarracín
  - Mateo Antenucci
  - Luciano Grosso
  - Evaristo Villalobo
---

<!-- Logo institucional: https://www.unsta.edu.ar/wp-content/uploads/2026/09/UNSTA-vectores-03.png -->

# Resumen

> **Estado: propuesta sin discutir.** El resumen se revisará con los capítulos de resultados y conclusiones.

Una advertencia de vishing puede ayudar a quien atiende una llamada si aparece antes de que cumpla un pedido
riesgoso. Este trabajo estudió en qué momento un detector incremental puede advertir sobre una posible estafa en
una conversación en español y con qué frecuencia emite avisos en llamadas legítimas.

Se desarrolló un prototipo que transcribe el audio con Parakeet TDT 0.6B v3 y estima el riesgo con Gemma 4 E4B. El detector
consulta al modelo al cierre de cada turno de quien llama, con lo conversado hasta ese momento. Cuando el puntaje
alcanza el umbral, emite un aviso y genera un motivo. En la evaluación final se comparó la configuración
seleccionada con reglas de palabras clave y con una variante del detector. Se emplearon conversaciones escritas
en español con escenarios argentinos, reservadas durante el desarrollo, y transcripciones traducidas de llamadas
reales de dos orígenes. El primer aviso se ubicó respecto del primer pedido riesgoso y del primer cumplimiento
observable, cuando correspondía.

> **Estado: propuesta sin discutir.** Revisar en equipo la redacción de este párrafo.

En el conjunto reservado, formado por conversaciones sintéticas que no se usaron durante el desarrollo, el detector
avisó en casi nueve de cada diez estafas y emitió falsas alarmas en una de cada cuatro llamadas legítimas. La
configuración se evaluó primero con Gemma 4 E2B, que avisó en unas tres de cada cuatro estafas. El modelo siguiente de
la misma familia, con el resto de la configuración sin cambios, avisó en más estafas y se adoptó, aunque se eligió
después de consultar la reserva. Como línea base se usó un detector de reglas que avisa cuando aparecen palabras clave
asociadas a estafas: avisó en casi las mismas estafas, pero también en la mayoría de las legítimas. En transcripciones
de llamadas reales de un centro de atención, el detector dio más falsas alarmas que en las sintéticas. Por separado,
se demostró el recorrido desde el audio hasta el aviso en una llamada por internet y se midieron la latencia y la
memoria de los componentes en teléfonos. En un teléfono de gama alta, con el reconocedor ejecutándose a la vez, el
modelo adoptado respondió en alrededor de un segundo por turno, más lento que el modelo más chico, y solo después de
limitar la memoria que reserva el motor de inferencia. Los resultados caracterizan el compromiso entre anticipación y
falsas alarmas en las condiciones de ensayo.


# Abstract

A vishing warning can help the person answering a call if it appears before they comply with a risky request. This
study examined when an incremental detector can warn of a potential scam in a Spanish-language call and how often it
issues warnings in legitimate calls.

The prototype transcribes audio with Parakeet TDT 0.6B v3 and estimates risk with Gemma 4 E4B. At the end of each
caller turn, the detector queries the model with the conversation so far. When the score reaches the threshold, it
issues a warning and generates a reason. The final evaluation compared the selected configuration with keyword rules
and with an alternative detector configuration. It used written Spanish-language conversations based on Argentine
scenarios, held out during development, and translated transcripts of real calls from two sources. Where applicable,
the first warning was located relative to the first risky request and the first observable instance of compliance.

On the held-out set of synthetic conversations, which were not used during development, the detector warned in almost
nine out of ten scams and raised false alarms in one out of four legitimate calls. The configuration was first
evaluated with Gemma 4 E2B, which warned in about three out of four scams. The next model in the same family, with the
rest of the configuration unchanged, warned in more scams and was adopted, although it was chosen after the held-out
set had been used. As a baseline, a rule-based detector that warns when scam-related keywords appear warned in almost
the same scams, but also in most legitimate calls. On transcripts of real call-centre calls, the detector raised more
false alarms than on synthetic ones. In separate tests, the path from audio to warning was demonstrated on an internet
call, and the latency and memory use of the components were measured on smartphones. On a high-end phone, with the
speech recogniser running at the same time, the adopted model answered in about one second per turn, slower than
the smaller model, and only after limiting the memory reserved by the inference engine. The results characterise the
trade-off between early warnings and false alarms under the test conditions.

## Índice de figuras {.unlisted .unnumbered}

- [Figura 4.1. Pipeline del sistema, desde el audio hasta el aviso](#42-vista-general).
- [Figura 4.2. Una llamada en el tiempo](#43-recorrido-de-una-llamada-en-el-tiempo).
- [Figura 4.3. Pestaña Llamada en vivo, antes de iniciar una llamada](#48-interfaz-del-prototipo).
- [Figura 4.4. Pestaña Llamada en vivo, después de un aviso](#48-interfaz-del-prototipo).
- [Figura 4.5. Vista de presentación de la misma llamada](#48-interfaz-del-prototipo).
- [Figura 4.6. Pestaña Historial, con llamadas de prueba guardadas](#48-interfaz-del-prototipo).
- [Figura 4.7. Pestaña Probar el ASR](#48-interfaz-del-prototipo).
- [Figura 7.1. Etapas del proyecto](#capítulo-7-etapas-del-proyecto).
- [Figura 8.1. Estafas avisadas y falsas alarmas de Qwen 3.5 según el tamaño del modelo](#83-tamaño-y-elección-del-modelo).
- [Figura 8.2. Estafas avisadas, avisos a tiempo y falsas alarmas según el umbral de aviso](#87-cuándo-consultar-y-con-qué-umbral).
- [Figura 8.3. Demora por línea de quien llama en los dos teléfonos de prueba](#88-hardware-y-latencia).
- [Figura 9.1. Falsas alarmas de Gemma 4 E4B por tipo de llamada legítima, en las legítimas generadas de la reserva y en las legítimas reales](#93-resultados-en-los-conjuntos-reales).

## Índice de tablas {.unlisted .unnumbered}

- [Tabla 2.1. Casos que el alcance deja afuera y cómo se contemplan](#24-alcance).
- [Tabla 3.1. Qué puede evaluarse con distintos conjuntos de conversaciones](#38-datos-para-detectar-vishing).
- [Tabla 3.2. Cómo intervienen los antecedentes de detección telefónica más próximos](#39-sistemas-existentes).
- [Tabla 4.1. Requisitos del sistema y decisión de diseño que impone cada uno](#41-requisitos-que-guían-el-diseño).
- [Tabla 4.2. Entrada, salida y responsabilidad de cada componente](#44-componentes).
- [Tabla 4.3. Tratamiento de cada dato en el producto previsto](#45-privacidad-por-diseño).
- [Tabla 4.4. Entornos en que se usa la arquitectura y qué permite mostrar cada uno](#46-prototipo-frente-a-producto).
- [Tabla 4.5. Alternativas de arquitectura que no se adoptaron](#47-alternativas-descartadas).
- [Tabla 5.1. Tecnologías de reconocimiento de voz](#51-reconocimiento-automático-del-habla).
- [Tabla 5.2. Modelos de lenguaje y codificadores de texto](#53-modelos-de-lenguaje).
- [Tabla 5.3. Motores de inferencia](#54-motores-de-inferencia).
- [Tabla 5.4. Equipos de prueba y propósito de cada ensayo](#55-equipos-de-prueba).
- [Tabla 7.1. Evolución de la configuración, por componente](#79-cómo-evolucionó-la-configuración).
- [Tabla 7.2. Riesgos principales y su desenlace](#710-riesgos-principales).
- [Tabla 8.1. Parakeet con dos formas de cortar los fragmentos, sobre nueve llamadas guionadas con voz humana](#81-reconocimiento-de-voz).
- [Tabla 8.2. Parakeet y Gemma 4 E2B como reconocedores, sobre el mismo audio sintético](#81-reconocimiento-de-voz).
- [Tabla 8.3. Familias de detector comparadas, con el conjunto y el resultado de cada prueba](#82-familias-de-detector).
- [Tabla 8.4. Comparación de diez modelos sobre veinte conversaciones de desarrollo](#83-tamaño-y-elección-del-modelo).
- [Tabla 8.5. Gemma 4 E2B con y sin filtro previo, sobre las 150 conversaciones de desarrollo](#84-filtro-previo).
- [Tabla 8.6. Versiones de la instrucción sobre las 150 conversaciones de desarrollo, con el filtro previo sin indicio](#85-instrucciones).
- [Tabla 8.7. Prompt de pedidos, prompt de intención y sus variantes sobre las 140 conversaciones dentro del alcance](#85-instrucciones).
- [Tabla 8.8. Formas de obtener el riesgo en cada consulta](#86-formato-de-salida).
- [Tabla 8.9. Mediciones de latencia y memoria anteriores a la configuración final](#88-hardware-y-latencia).
- [Tabla 8.10. El detector solo y junto con el reconocedor en el iPhone 15 Pro Max](#88-hardware-y-latencia).
- [Tabla 8.11. Cuánto cambia el resultado al repetir o al cambiar el entorno de ejecución](#89-variabilidad-de-las-mediciones).
- [Tabla 8.12. Gemma 4 E2B local y Gemini 3.8 Flash remoto sobre 147 conversaciones de desarrollo](#810-un-modelo-remoto-como-referencia).
- [Tabla 9.1. Configuración evaluada](#91-configuración-y-conjuntos-evaluados).
- [Tabla 9.2. Conjuntos de la evaluación final](#91-configuración-y-conjuntos-evaluados).
- [Tabla 9.3. La configuración final en la reserva y en desarrollo, con Gemma 4 E4B y con Gemma 4 E2B](#92-resultados-en-la-reserva).
- [Tabla 9.4. Consultas a Gemma 4 E2B y riesgo escrito, por grupo de conversaciones](#93-resultados-en-los-conjuntos-reales).
- [Tabla 9.5. La configuración final y las dos referencias, sobre los mismos casos](#94-comparación-con-las-referencias-simples).
- [Tabla 9.6. Gemma 4 E2B y Gemma 4 E4B: detección, demora, memoria y requisitos](#95-latencia-y-memoria-en-el-teléfono).
- [Tabla 9.7. El modelo, la regla de pedido crítico y su combinación, sobre las respuestas de la evaluación final con E2B](#97-pruebas-posteriores-a-la-evaluación).
- [Tabla 10.1. Objetivos específicos, qué se hizo y en qué medida se cumplieron](#102-cumplimiento-de-los-objetivos).
- [Tabla 11.1. Hoja de ruta de las mejoras, por horizonte y por dependencia](#117-hoja-de-ruta).

# Lista de siglas y símbolos

| Sigla o símbolo | Significado |
|---|---|
| ANSES | Administración Nacional de la Seguridad Social |
| API | Interfaz de programación de aplicaciones |
| ASR | Reconocimiento automático del habla |
| BCRA | Banco Central de la República Argentina |
| CER | Tasa de error por carácter |
| CPU | Unidad central de procesamiento |
| ERDE | Error de detección temprana de riesgo |
| F1 | Media armónica de la precisión y la sensibilidad |
| GGUF | Formato de archivo de pesos para `llama.cpp` |
| GPU | Unidad de procesamiento gráfico |
| JSON | Notación de objetos de JavaScript, formato de datos estructurados |
| LLM | Modelo de lenguaje grande |
| LoRA | Adaptación de bajo rango, técnica de ajuste fino |
| QLoRA | Adaptación de bajo rango sobre un modelo cuantizado |
| RMS | Valor cuadrático medio del audio |
| RTF | Factor de tiempo real, cociente entre el tiempo de cómputo y la duración del audio |
| SLM | Modelo de lenguaje pequeño |
| TDT | Transductor de token y duración |
| TF-IDF | Frecuencia del término ponderada por la inversa de su frecuencia documental |
| TTS | Síntesis de voz a partir de texto |
| UNSTA | Universidad del Norte Santo Tomás de Aquino |
| VAD | Detección de actividad de voz |
| VoIP | Voz sobre protocolo de internet |
| WER | Tasa de error por palabra |
| $T_A$ | Instante del primer aviso |
| $T_R$ | Instante del primer pedido riesgoso |
| $T_C$ | Instante del primer cumplimiento observable |
| $L_R$, $L_C$ | Márgenes del aviso respecto del pedido y del cumplimiento |

---

# Capítulo 1. Introducción

## 1.1. Contexto

Una persona atiende el teléfono. Quien llama dice trabajar en el banco y le informa que hay un movimiento en su cuenta
que debe revisar de inmediato. Mientras intenta entender qué pasó, recibe un código en el celular. Si se lo dicta a
quien está del otro lado, puede terminar autorizando la operación que creyó estar impidiendo. Todavía tiene tiempo de
verificar lo que le dijeron, pero debe tomar esa decisión mientras la conversación continúa.

Este ejemplo reúne dos elementos del *vishing* (*voice phishing*), una forma de ingeniería social que se realiza mediante
llamadas de voz. El primero es la confianza en una identidad aparente, como la de un empleado bancario o un familiar. El
segundo es el uso de esa confianza para inducir una acción que puede causar daño: revelar una credencial, transferir
dinero o conceder acceso a un dispositivo. El Banco Central de la República Argentina (BCRA) identifica entre las señales
de alerta los pedidos de claves o códigos de verificación, la presión para actuar de inmediato y las instrucciones para
operar en la cuenta durante la llamada (BCRA, s. f.-a).

En la Argentina, las advertencias oficiales también describen engaños que se presentan como una emergencia familiar, el
cobro de un beneficio previsional o la activación de una cuenta de WhatsApp (Ministerio Público Fiscal de la Nación,
s. f.; ANSES, s. f.; Gobierno de la Nación Argentina, 2022). Bajo pretextos distintos, esas modalidades plantean el
mismo problema para la persona que atiende. Tiene que decidir si lo que le piden es razonable con la información que
puede verificar en ese momento.

## 1.2. El problema

La reputación de un número permite advertir sobre llamadas asociadas con reportes previos. Cuando la evidencia de un
engaño aparece en el intercambio, importa qué acción se propone y cómo se la justifica. Hablar de una transferencia
ya realizada forma parte de una consulta habitual. Pedir que se haga otra de inmediato para impedir un supuesto
débito cambia el sentido de la conversación. La dificultad consiste en reconocer ese cambio con la información
disponible a medida que avanza la llamada.

El momento de la advertencia importa tanto como su acierto. Si aparece después de que la persona compartió el código,
ya perdió la oportunidad de intervenir sobre ese pedido. Si aparece demasiado pronto, puede apoyarse en señales que
también son habituales en conversaciones legítimas. Se evalúan, por lo tanto, la detección, las falsas alarmas y la
anticipación del aviso. La conversación aporta indicios de riesgo, mientras que verificar la identidad del
interlocutor requiere otra fuente de información.

La privacidad condiciona cómo se aborda el problema. Un detector conversacional necesita procesar lo que dicen ambas
personas. Para el diseño estudiado se adoptó el procesamiento local, con descarte del audio y de la transcripción al
finalizar la llamada. El propósito es que la evaluación del riesgo pueda realizarse en el mismo dispositivo que debe
mostrar el aviso.

## 1.3. Antecedentes y pregunta del trabajo

Google Scam Detection y la función de advertencia en equipos Samsung Galaxy compatibles son ejemplos de análisis
local durante una llamada. Kauto, un proyecto uruguayo, explora el análisis en vivo con una aplicación y la posibilidad
de avisar a un familiar. Estas propuestas muestran distintas formas de intervenir. Su documentación pública describe
cómo se presenta el aviso, aunque aporta información limitada para comparar cuándo aparece frente a un pedido riesgoso
y con qué frecuencia se activa en llamadas legítimas (Google, s. f.-b; Samsung Electronics, 2025; Kauto, s. f.-a).

En investigación, se han estudiado modelos ajustados para clasificar transcripciones y métodos que actualizan el
riesgo a medida que llega información. Las evaluaciones responden preguntas distintas según el idioma, los datos y el
momento de la decisión. Una clasificación sobre la transcripción completa y una advertencia durante la llamada, por
ejemplo, disponen de cantidades de evidencia diferentes (Sim y Kim, 2025; Shen et al., 2025).

Este trabajo estudia qué se puede detectar con la parte ya transcripta de una conversación en español y cuánto puede
anticiparse el aviso. El interés está en medir ese margen con relación a lo que ocurre en la llamada y en establecer
qué costo tiene ejecutar los componentes en un teléfono.

## 1.4. Aporte experimental

Se evaluaron tres decisiones del recorrido desde el audio hasta el aviso. En la entrada se compararon reconocedores de
voz y formas de dividir el audio en segmentos. En la detección se probaron reglas de palabras clave, clasificadores de
texto y modelos de lenguaje, solos o en combinación. Para emitir el aviso se compararon instrucciones, filtros previos
que deciden cuándo consultar al modelo y distintas formas de obtener e interpretar el puntaje de riesgo. También se
midió cómo cambia la demora al reutilizar cálculos entre consultas y reducir la longitud de la respuesta.

Para evaluar si un aviso podía ser oportuno, se reunieron conversaciones sintéticas en español con escenarios
argentinos. El corpus incluye estafas y llamadas legítimas difíciles. Se anotaron el primer pedido riesgoso y el
primer cumplimiento cuando se observan, de modo que se pueda medir el momento de la advertencia respecto de cada uno.

La evaluación destinó un conjunto al desarrollo y reservó otro para medir la configuración seleccionada. Se utilizaron
también transcripciones públicas de llamadas reales traducidas al español para examinar el comportamiento del
detector frente a material de otro origen. La prueba con voz se realizó en un entorno controlado. En Android e iOS se
midió el costo de ejecutar componentes del enfoque por separado de la evaluación de detección sobre transcripciones.

El aporte consiste en vincular los resultados de clasificación con el momento en que podrían servir para intervenir.
El corpus, el protocolo y las comparaciones permiten examinar en qué casos se obtiene ese margen, qué conversaciones
legítimas generan un aviso y bajo qué condiciones se hicieron las mediciones. La demostración en una llamada por
internet permite observar el recorrido desde el audio hasta la advertencia en el entorno de prueba.

## 1.5. Destinatarios

La advertencia está dirigida a quien recibe la llamada. Las modalidades de suplantación dirigidas a personas mayores
forman parte de la motivación del trabajo y están documentadas por el Ministerio Público Fiscal de la Nación (s. f.).
Las pruebas caracterizan el comportamiento del detector y sus condiciones de ejecución. El efecto de la advertencia
sobre la conducta, tanto en personas mayores como en otros grupos, queda como pregunta para una evaluación con usuarios.

---

# Capítulo 2. Objetivos y alcance

## 2.1. Objetivo general

Evaluar en qué medida un detector incremental con inferencia local puede identificar indicios de vishing en
conversaciones en español y emitir un aviso oportuno. La evaluación considera la proporción de estafas detectadas, la
frecuencia de falsas alarmas y la anticipación del aviso. Las pruebas en teléfonos caracterizan la latencia y el uso de
memoria de los componentes evaluados y, de forma aproximada, su consumo de batería. El estudio aporta evidencia para una eventual integración del detector como
función nativa de telefonía, a cargo de un fabricante o del proveedor del sistema operativo.

## 2.2. Objetivos específicos

1. **Caracterizar las situaciones de interés.** Relevar modalidades de vishing documentadas en la Argentina, revisar
   los enfoques de detección existentes e identificar las restricciones de privacidad y acceso al audio que afectan la
   evaluación.
2. **Preparar una referencia de evaluación.** Construir un corpus en español con estafas y llamadas legítimas
   comparables. Definir criterios para anotar maniobras, el primer pedido riesgoso y el primer cumplimiento observable.
3. **Comparar enfoques de detección incremental.** Contrastar reglas de palabras clave y modelos de lenguaje en las
   mismas conversaciones, limitando cada decisión a lo dicho hasta ese momento. Medir sobre un conjunto reservado la
   detección, las falsas alarmas y el momento del primer aviso respecto del pedido y del cumplimiento.
4. **Caracterizar el reconocimiento de voz y la ejecución local.** Comparar alternativas de transcripción con voz
   grabada. Medir en los teléfonos de prueba los tiempos de respuesta y el uso de memoria bajo las condiciones de cada
   ensayo.
5. **Observar la integración en condiciones controladas.** Comprobar en una llamada por internet que se pueda pasar
   del audio al aviso y mostrar un motivo breve a la persona que atiende. Documentar las condiciones de la demostración
   y los límites para trasladar los resultados a llamadas de uso cotidiano.

## 2.3. Preguntas de investigación

1. **Detección incremental.** ¿Qué proporción de estafas detecta el modelo y en qué proporción de llamadas legítimas
   genera una falsa alarma cuando recibe únicamente la transcripción acumulada hasta cada consulta?
2. **Anticipación.** ¿En qué punto de la conversación aparece el primer aviso respecto del primer pedido riesgoso y
   del primer cumplimiento observable? ¿En cuántas estafas el aviso precede a cada uno de esos eventos?

La primera pregunta mide la capacidad de distinguir conversaciones fraudulentas y legítimas. La segunda examina si
la detección ocurre cuando todavía existe una oportunidad de intervenir. Las comparaciones mantienen ambos resultados
a la vista, porque un cambio que produce más avisos puede aumentar también las falsas alarmas.

## 2.4. Alcance

**Idioma y situaciones.** El estudio se centra en conversaciones en español, con escenarios propios basados en
modalidades documentadas en la Argentina. Se incluyeron llamadas legítimas cotidianas y otras que mencionan operaciones
o datos sensibles en un contexto razonable. Las transcripciones reales traducidas amplían la evaluación a otro origen
de datos. Los conjuntos describen situaciones concretas, sin estimar su frecuencia en la población argentina.

**Llamadas evaluadas.** El alcance principal representa llamadas entrantes de números que la persona no tiene
agendados. Por ejemplo, si una persona llama al número oficial de su banco para consultar un débito, el operador puede
pedirle los últimos dígitos de la cuenta para localizar la operación. Esa consulta queda fuera del alcance porque el
contacto lo inició la propia persona. Los pedidos de claves o códigos de verificación siguen siendo señales de alerta
(BCRA, s. f.-a). El criterio de activación usa la dirección de la llamada y la agenda. El modelo recibe únicamente la
transcripción de la conversación en curso.

**Casos que este alcance no cubre.** Limitar el detector a las llamadas entrantes de números no agendados deja afuera
cuatro situaciones. La Tabla 2.1 dice qué se hizo o qué se propone para cada una.

**Tabla 2.1**

*Casos que el alcance deja afuera y cómo se contemplan*

| Caso | Por qué queda afuera | Qué se hizo o qué se propone |
|---|---|---|
| Quien llama pide cortar y llamar enseguida a otro número que dicta | La segunda llamada es saliente | **Hecho:** el prompt cuenta ese pedido entre los de riesgo, así que el aviso puede salir en la primera llamada, que sí se analiza. **Propuesto:** si en una llamada analizada hubo aviso o se dictó un número, analizar también la llamada saliente que la persona haga en los minutos siguientes. Es una regla de la aplicación, y exige recordar un dato entre llamadas |
| La llamada se corta y la persona vuelve a llamar al mismo número | La segunda llamada es saliente | **Propuesto:** la misma regla. La llamada de vuelta a un número no agendado que acaba de llamar se analiza como continuación de la primera |
| El primer contacto es un mensaje o un resultado de un buscador que lleva a la persona a llamar | La llamada es saliente desde el principio | **Propuesto:** ampliar el alcance a las llamadas salientes a números no agendados, con la dirección de la llamada como dato para el modelo. No se hizo porque vuelve a incluir las consultas que inicia la persona, y el corpus no tiene estafas salientes para medirlo |
| Llama un contacto agendado cuya línea o cuenta fue robada, o un número agendado falsificado | El número está en la agenda | Sin mitigación en este trabajo. Hace falta verificar quién llama, que es otro problema (sección 2.5) |

Ninguna de las propuestas se implementó ni se midió. Se retoman en el capítulo 11.

**Procesamiento.** El detector estudiado está pensado para ejecutar en el teléfono la transcripción, la estimación del
riesgo y la presentación del aviso. En ese recorrido, toda la inferencia es local. El audio y la transcripción permanecen
en el dispositivo y se descartan al terminar el análisis. El sistema no consulta modelos remotos: uno se usó solo como
referencia de comparación en un experimento (sección 8.10).

**Detección y aviso.** Cada consulta usa lo transcripto hasta ese momento de la llamada actual. Al incorporar un turno de
quien llama, el modelo actualiza la estimación. Si alcanza el umbral de aviso, se registra la primera advertencia de esa
llamada. La demostración presenta un motivo breve para que la persona pueda entender qué tipo de pedido o maniobra
originó el aviso.

**Entorno de prueba.** La demostración usa una llamada por internet en un entorno controlado que entrega por separado
el audio de cada interlocutor. Las mediciones en teléfonos caracterizan la ejecución de los componentes. La evaluación
principal de detección usa transcripciones y mide la anticipación en líneas de diálogo. Las pruebas de reconocimiento
usan grabaciones con voz. Cada resultado se interpreta según el tipo de entrada y el equipo con que se obtuvo.

**Integración nativa prevista.** El destino previsto es una función incorporada en la telefonía del equipo, como la
aplicación Teléfono de Android o de iOS, o la que distribuye un fabricante en sus dispositivos. Con acceso al flujo
de audio enviado y recibido, la integración podría identificar directamente qué voz corresponde a quien usa el
teléfono y cuál viene del otro extremo. Así se obtendría la misma separación de interlocutores que en la
demostración con voz sobre protocolo de internet (VoIP), esta vez desde los canales de la llamada. La dirección de
la llamada y la agenda seguirían sirviendo para decidir cuándo se activa el detector. Los permisos de audio
dependen de la plataforma (Android Developers, s. f.-b; Apple Developer Technical Support, 2026). El trabajo
experimental aporta evidencia sobre la detección y su costo para una integración de este tipo.

## 2.5. Exclusiones y límites

**Telefonía convencional.** Quedan fuera el despliegue de una aplicación pública y el acceso directo, desde una app de
terceros, al audio de llamadas celulares gestionadas por la aplicación Teléfono. Android reserva ese acceso a
aplicaciones privilegiadas. En iOS, el flujo de audio permanece bajo control de la aplicación que gestiona la llamada
(Android Developers, s. f.-b; Apple Developer Technical Support, 2026). La demostración con una llamada por internet
permite estudiar el recorrido del audio al aviso en el entorno controlado.

**Identidad, procedencia y canal.** La evidencia del detector se limita al contenido transcripto. Quedan fuera la
verificación de identidad por biometría de voz, la detección de voces clonadas, la autenticidad o reputación del número
y el fraude por mensajes de texto. También se excluye el uso de rasgos acústicos como tono o estrés para decidir si hay
fraude. El audio se utiliza como entrada del reconocedor de voz.

**Límites de la evaluación.** El reconocimiento de voz se midió por separado del detector. No se comparó, en las
mismas llamadas, el aviso obtenido con la transcripción manual y con la automática, así que no se cuantificó cuánto
afectan los errores del reconocedor a la detección. Los motivos que acompañan al aviso no se evaluaron de forma
sistemática. Tampoco hubo pruebas con usuarios, necesarias para saber si el aviso cambia la decisión de la persona.
Este trabajo mide la oportunidad del aviso en los casos examinados. El capítulo 11 propone cómo medir lo restante.

## 2.6. Criterio de éxito de la evaluación

La evaluación debe establecer qué detecta el enfoque, con qué anticipación y a qué costo de cómputo. Para responder esas preguntas,
se mide la configuración seleccionada en un conjunto reservado y se la compara con referencias aplicadas a las mismas
conversaciones. Los resultados se informan por conjunto, con intervalos de incertidumbre donde corresponde. La
demostración complementa esas mediciones al mostrar el recorrido del audio al aviso en condiciones controladas.

Se adoptó como referencia avisar en el **80 % de las estafas**, con a lo sumo **20 % de falsas alarmas** en llamadas
legítimas. Se priorizó la detección sobre las falsas alarmas: en este problema, un aviso de más cuesta menos que una
estafa sin aviso. Para la primera proporción se cuentan todas las estafas, incluidas las que terminan antes de un
pedido explícito. Para medir la anticipación respecto de un evento se consideran los casos que tienen ese evento
anotado. Por ejemplo, si la persona corta antes del pedido, la llamada cuenta al calcular cuántas estafas se
detectaron. Si hay un pedido registrado y la persona se niega, se puede medir el margen respecto del pedido. El
margen respecto del cumplimiento solo se calcula cuando este se observa.

Estos valores sirven para interpretar el desempeño observado. El protocolo reservó la evaluación final para informar los
resultados con la configuración ya fijada, sin exigir un valor de aprobación. En particular, se compara si el modelo
reduce los avisos en llamadas legítimas que contienen expresiones sensibles y si conserva la capacidad de avisar
cuando aparece una maniobra de fraude. Los resultados completos se presentan en el capítulo 9.

---

# Capítulo 3. Marco teórico

En una llamada en curso, cada intervención puede cambiar el sentido de lo que se dijo antes. Al transcribir el
audio, parte de esa información puede perderse. Al clasificar el texto, la evidencia disponible depende de cuánto
avanzó la conversación. El marco teórico conecta esos dos problemas con el momento del aviso, el costo de las falsas
alarmas y las condiciones para procesar la llamada en el dispositivo.

## 3.1. Ingeniería social y vishing

La ingeniería social busca inducir a una persona a revelar información o a actuar en contra de sus intereses mediante
la persuasión o el engaño. Cuando el contacto ocurre por voz, se habla de *vishing* (*voice phishing*).
Triantafyllopoulos et al. (2025) identificaron la escasez de datos públicos de llamadas como una limitación para
investigar su detección y plantearon que la intervención debe considerarse desde el diseño del detector.

Durante una llamada, la apariencia de autoridad puede establecerse antes de que aparezca un pedido explícito. Si
quien llama se presenta como personal del banco, atribuye el contacto a un movimiento sospechoso e insiste en que
la persona permanezca en línea, la sucesión de intervenciones aporta evidencia sobre la intención. Se distinguen tres
elementos de interés. Las **maniobras** son recursos de persuasión, como la suplantación, la urgencia o el
aislamiento. El **pedido riesgoso** es la acción que se intenta inducir, como revelar un código de
verificación o autorizar una transferencia. El **cumplimiento** ocurre cuando la persona realiza la acción
solicitada.

Esta distinción orienta la evaluación. Una llamada legítima puede mencionar un código al explicar un procedimiento.
El sentido cambia si el interlocutor le pide a la persona que lo dicte. La evidencia previa al pedido también importa,
porque puede permitir un aviso con más tiempo para actuar. Algunas llamadas fraudulentas terminan sin un pedido
explícito. Se incluyen al medir la detección, aunque en ellas no pueda calcularse la anticipación respecto del pedido.

## 3.2. Modalidades en la Argentina

Las advertencias del Banco Central de la República Argentina (BCRA) describen llamadas en las que alguien se presenta como
personal de una entidad financiera y lleva a la persona a revelar una clave o un código de verificación, o a realizar
una transferencia bajo presión (BCRA, s. f.-a). El supuesto soporte técnico puede pedir que la persona comparta su
pantalla o instale una herramienta de asistencia remota (Banco Galicia, s. f.). En ambos casos se invoca una tarea
habitual, como proteger una cuenta o resolver un problema, para justificar un pedido que pone en riesgo el acceso a la
cuenta o al dispositivo.

La suplantación también puede apoyarse en un vínculo afectivo o en una expectativa de cobro. El Ministerio Público Fiscal
de la Nación documenta el engaño del supuesto familiar en apuros y el del falso cambio de billetes (Ministerio Público
Fiscal de la Nación, s. f.). Otros avisos oficiales describen pedidos de información personal o bancaria asociados con
un premio o con un beneficio previsional (BCRA, s. f.-b; ANSES, s. f.). En el robo de cuentas de WhatsApp, el pedido
apunta al código de activación (Gobierno de la Nación Argentina, 2022).

Para el detector, un detalle importante es que pretextos distintos pueden llevar al mismo pedido. Una transferencia
puede aparecer en la falsa gestión bancaria o en la supuesta emergencia familiar. También ocurre lo inverso. Quien se
presenta como empleado del banco puede pedir un código, que se realice una transferencia o que se habilite el acceso
remoto al teléfono. Esta variedad fundamenta dos decisiones de la evaluación. El corpus distingue la maniobra que
enmarca la conversación del pedido que se intenta inducir, e incluye llamadas legítimas con vocabulario similar. Las
advertencias oficiales permiten reconocer modalidades documentadas. La frecuencia de esas modalidades queda fuera de
lo que permiten establecer.

## 3.3. Reconocimiento automático del habla

Un sistema de reconocimiento automático del habla (ASR, por *automatic speech recognition*) convierte audio en texto.
Para este trabajo importan tres aspectos.

**Transcripción continua o por segmentos.** Un modelo de transcripción continua (*streaming*) entrega texto mientras
la persona habla. Según el sistema, las hipótesis parciales pueden revisarse cuando llega más audio. La
transcripción por segmentos comienza cuando se cierra un fragmento, por ejemplo, al detectar una pausa. En ese caso,
se dispone del fragmento completo al iniciar el reconocimiento, a costa de esperar hasta su cierre. El transductor
de token y duración (TDT, por *token-and-duration transducer*) descrito por Xu et al. (2023) estima qué unidad de
texto emitir y cuántos pasos avanzar en el audio. En la configuración evaluada se usó
Parakeet TDT 0.6B v3 (NVIDIA, s. f.), que se describe en el capítulo 5 junto con la forma de cortar los segmentos.
Las comparaciones de reconocimiento se presentan en el capítulo 8.

**Detección de actividad de voz.** Para delimitar los fragmentos hay que decidir qué es voz y qué es silencio o
ruido. La forma más simple es un umbral de energía: si la energía de la señal queda por debajo de un valor durante un
tiempo, el fragmento terminó. Un detector de actividad de voz (VAD, por *voice activity detection*) entrenado con
redes neuronales distingue mejor la voz del ruido de fondo, aunque puede partir las frases en lugares inconvenientes.

**Efecto de los errores de transcripción.** La tasa de error por palabra (WER, por *word error rate*) se calcula
dividiendo la suma de sustituciones, eliminaciones e inserciones por la cantidad de palabras de la referencia. El WER trata a todos los errores por igual, pero su efecto sobre un sistema posterior no es igual.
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

**Salida estructurada.** Se le puede pedir al modelo que use un formato fijo, por ejemplo un objeto con campos
definidos en JSON (*JavaScript Object Notation*). Eso permite leer la respuesta de manera automática. El orden de los campos importa: el modelo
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

El detector estudiado usó Gemma 4 E2B y Gemma 4 E4B sin ajuste fino. El capítulo 11 analiza cómo se podría evaluar esta
técnica en una continuación del trabajo.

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

Para evaluar un detector conversacional se necesita saber qué se dijo y cuándo pasó a ser razonable emitir un aviso.
Una transcripción con una etiqueta por llamada sirve para contar aciertos y errores. Para medir anticipación, hace
falta además ubicar el primer pedido riesgoso y el cumplimiento, si ocurrió. Triantafyllopoulos et al. (2025) señalan
que hay pocos conjuntos públicos de llamadas de estafa. La Tabla 3.1 compara fuentes de distinto origen según el tipo
de evidencia que aportan y el límite que eso impone a su uso.

**Tabla 3.1**

*Qué puede evaluarse con distintos conjuntos de conversaciones*

| Fuente y tipo de material | Qué permite estudiar | Qué limita la interpretación |
|---|---|---|
| KorCCVi (selfcontrol7, s. f.). Transcripciones de estafas reales en coreano. | La detección sobre fraude real y, tras anotar los eventos, la posición del aviso en la conversación. | Incluye solo estafas. Requiere traducción para el detector en español y no permite estimar falsas alarmas. |
| CallCenterEN (Dao et al., 2025). Transcripciones en inglés de centros de atención. | Las falsas alarmas sobre una selección revisada de llamadas comerciales de telecomunicaciones. | El subconjunto representa un tipo de llamada legítima. La publicación no incluye el audio para evaluar el reconocimiento de voz. |
| Corpus de Traister et al. (2026). Llamadas reales de estafa y spam, en inglés, atendidas por un agente automático. | La transferencia de los detectores desde conversaciones sintéticas a tráfico real. | Las respuestas de un agente automático pueden diferir de las de una persona. La parte pública no incluye las llamadas legítimas ni el audio. |
| TeleAntiFraud-28k (Ma et al., 2025). Pares de audio y texto en chino con material regenerado y sintético. | Comparaciones entre métodos que reciben texto y métodos que también reciben audio. | El proceso de generación altera las condiciones acústicas. Los resultados corresponden a otro idioma y otras modalidades. |
| ES-Port (Vicomtech, 2018). Conversaciones de soporte técnico en español de España. | Ejemplos legítimos de un dominio de atención específico en español. | Solo cubre soporte técnico y carece de estafas con las que comparar las llamadas legítimas. |

Las dos fuentes externas seleccionadas para este trabajo aportan evidencia complementaria. KorCCVi permite examinar
si el detector avisa en estafas reales. La selección de CallCenterEN permite observar cuándo alerta en llamadas
comerciales legítimas. Los resultados se leen por separado. Calcular una sola precisión con ambos conjuntos haría
depender la proporción de avisos correctos de cuántos casos se eligieron de cada fuente. También hay un límite común:
al traducir las transcripciones se conserva el intercambio, mientras que la voz, el ritmo y los errores de un
reconocedor que escucha español quedan fuera de esa evaluación.

Los diálogos sintéticos, como los publicados en *scam-dialogue* (BothBosu, s. f.), son otra fuente de material.
Permiten incluir situaciones difíciles que no aparecen en las llamadas reales disponibles. Por ejemplo, pueden
representar una consulta legítima y un fraude que mencionan la misma operación con el fin de evaluar si el detector
distingue sus propósitos. El riesgo es introducir diferencias accidentales entre clases, como la extensión del diálogo o
quién inicia la llamada. Traister et al. (2026) encontraron que detectores entrenados con diálogos sintéticos perdían
desempeño al aplicarse a sus llamadas reales. Por ello, la evaluación sobre material externo sirve para comprobar
cuánto se sostiene lo observado en los casos generados.

El origen del material es solo una parte del diseño experimental. Si los casos de prueba influyen en la elección del
modelo, la instrucción o el umbral, el rendimiento informado puede favorecer la configuración seleccionada por esos
mismos casos (Dwork et al., 2015). Separar desarrollo y prueba permite examinar con qué frecuencia se mantiene el
resultado sobre conversaciones que no intervinieron en esas decisiones.

## 3.9. Sistemas existentes

Las herramientas contra el vishing actúan sobre señales diferentes. Ventinel y HearMeOut examinan el comportamiento de
aplicaciones Android asociadas con fraudes telefónicos, como la modificación de la pantalla de llamada o el desvío de
comunicaciones (D. Kim et al., 2025; J. Kim et al., 2022). Los detectores conversacionales estudian otro problema:
determinar si en el intercambio hay evidencia de un engaño, incluso cuando la llamada se desarrolla por el canal
habitual.

En la literatura académica, Ampel et al. (2026) informaron un F1 de 87,74 % para VishGPT. El F1 combina la precisión,
o proporción de avisos correctos, con la sensibilidad, o proporción de estafas detectadas. Esta medida resume el
desempeño de clasificación sobre los conjuntos usados en esa evaluación. Shen et al. (2025) examinaron además cuándo
se emite el aviso mientras la llamada avanza. Para estudiar la ejecución local se necesita otra evidencia, como el
tiempo por consulta y el uso de memoria en los dispositivos de prueba.

La Tabla 3.2 compara antecedentes con funciones próximas a la evaluada en este trabajo. Distingue la señal que
dispara el aviso, dónde se procesa y quién puede intervenir.

**Tabla 3.2**

*Cómo intervienen los antecedentes de detección telefónica más próximos*

| Función | Qué analiza y dónde | Cuándo avisa y a quién |
|---|---|---|
| Google Scam Detection (Google, s. f.-b, 2025) | Contenido de la llamada. El procesamiento es local en teléfonos Pixel compatibles. | Avisa durante la conversación a la persona que atiende, mediante notificación, sonido y vibración. |
| Advertencia de Samsung Galaxy (Samsung Electronics, 2025) | Contenido de llamadas con números desconocidos. El análisis se realiza en el equipo. | Muestra a la persona dos niveles de advertencia durante la llamada, según el riesgo detectado. |
| Kauto, primera versión anunciada para Google Play (Kauto, s. f.-a) | Consulta el número entrante contra una lista de reportes. | Avisa antes de atender cuando el número aparece denunciado. |
| Kauto, piloto de análisis en vivo (Kauto, s. f.-a, s. f.-b) | Usa el altavoz y procesa el audio y el texto con proveedores externos. | Puede advertir durante la llamada y avisar a un familiar designado. |

El momento y el destinatario del aviso cambian lo que puede hacer la persona. El aviso por número le permite decidir
si atiende, con la información disponible antes de la llamada. La advertencia durante la conversación permite
reconsiderar un pedido en función de lo que se dijo. Avisar a un familiar agrega la posibilidad de que otra persona
se comunique con quien está atendiendo.

### Google Scam Detection y Samsung

La función de Google analiza el contenido de la llamada en el teléfono. Cuando estima que hay riesgo, avisa mediante
una notificación, sonido y vibración. Requiere activación previa y emite un tono audible para informar a ambos
interlocutores de que está habilitada. Google indica que el audio y la transcripción se procesan en el dispositivo
sin conservarse ni enviarse fuera de él. La disponibilidad depende del equipo, del país y de la tarjeta SIM. La
documentación consultada al 29 de noviembre de 2026 no incluye a la Argentina (Google, s. f.-b; Google, 2025).
Samsung también documentó una función integrada en la aplicación Teléfono de equipos Galaxy compatibles, con dos
niveles de aviso durante la llamada (Samsung Electronics, 2025). En Corea del Sur, además, operadores móviles ofrecen
servicios de detección en el teléfono (SK Telecom, s. f.; GSMA, 2025).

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
con intervalos mientras la función permanece activa (Google, s. f.-b).

El acceso al audio de una llamada convencional está restringido en Android y en iOS. Android reserva el acceso
directo al flujo telefónico para aplicaciones privilegiadas con el permiso correspondiente (Android Developers,
s. f.-a, s. f.-b). En iOS, CallKit coordina la interfaz de llamada y las sesiones de audio. La aplicación Teléfono
mantiene el control del flujo de una llamada celular, y Apple indica que una aplicación de terceros carece de una
interfaz pública para acceder al audio en vivo de una llamada que no gestiona (Apple Developer Technical Support,
2026). Estas restricciones importan para interpretar el alcance experimental. La captura acústica con altavoz y
una llamada por internet controlada pueden facilitar pruebas, pero usan entradas distintas del acceso directo al
flujo telefónico de la aplicación del sistema.

## 3.11. El espacio que aborda este trabajo

Los antecedentes muestran varias formas de intervenir durante una llamada y de distribuir el procesamiento. Este
trabajo estudia qué evidencia puede aprovechar un detector que recibe la transcripción por partes y cuánta anticipación
se obtiene con ese enfoque en conversaciones en español que incluyen escenarios argentinos. Anotar el pedido y el
cumplimiento permite distinguir, por ejemplo, una advertencia que aparece cuando recién se menciona una operación de
otra que llega después de que la persona ya la realizó. Ambas pueden contar como detecciones, pero ofrecen márgenes de
intervención distintos.

Para interpretar ese margen también hay que observar las conversaciones legítimas. Un detector que avisa ante cada
mención de un código probablemente avise temprano en algunas estafas. Las llamadas legítimas permiten comprobar
cuánto cuesta esa estrategia en interrupciones indebidas. Por eso la evaluación informa conjuntamente la detección,
la anticipación y las falsas alarmas. Las mediciones de latencia y memoria en teléfonos muestran, por separado, qué
recursos exige ejecutar los componentes en el dispositivo. El capítulo 6 detalla el procedimiento y los capítulos
8 y 9 presentan las comparaciones y sus límites.

---

# Capítulo 4. Arquitectura

Mientras la persona del ejemplo del capítulo 1 escucha al supuesto empleado del banco, el sistema tiene que convertir
cada intervención en texto, decidir si la conversación se encamina a un pedido riesgoso y, en ese caso, avisar antes de
que se dicte el código. Todo eso ocurre en el teléfono, con la llamada en curso y sin saber cómo va a terminar. Este
capítulo describe la arquitectura que resuelve ese recorrido tal como quedó al final del trabajo. Cada decisión se
justifica brevemente y remite al capítulo 8, donde están las mediciones que la sostienen. Las versiones anteriores y el
orden en que se llegó a esta se cuentan en el capítulo 7.

## 4.1. Requisitos que guían el diseño

Los requisitos salen del problema planteado en el capítulo 1 y del alcance del capítulo 2. Algunos describen qué tiene
que hacer el sistema y otros fijan condiciones que limitan cómo puede hacerlo. En adelante, la persona protegida es
quien atiende la llamada en el teléfono donde se ejecuta el detector. La Tabla 4.1 los reúne junto con la
decisión de diseño que cada uno impone.

**Tabla 4.1**

*Requisitos del sistema y decisión de diseño que impone cada uno*

| Requisito | Tipo | Qué decide en el diseño |
|---|---|---|
| Activarse solo en llamadas entrantes de números no agendados. | Funcional | La aplicación decide la activación con la dirección de la llamada y la agenda. El modelo no recibe esos datos. |
| Analizar la llamada mientras ocurre, sin esperar a que termine. | Funcional | El audio se transcribe por frases y el detector se consulta varias veces durante la llamada. |
| Usar solo lo dicho hasta cada momento. | Funcional | Cada consulta recibe la transcripción acumulada hasta ese instante y nunca texto posterior. |
| Distinguir a la persona protegida de quien llama. | Funcional | Cada voz llega por un canal separado, y cada línea de la transcripción lleva el rol de quien la dijo. |
| Emitir un solo aviso por llamada y explicar su motivo. | Funcional | Después del primer aviso no se vuelve a consultar. El motivo se pide en una consulta aparte. |
| No recortar la transcripción en silencio. | Funcional | Si la transcripción acumulada excede la ventana de contexto, la consulta se registra como fallida. |
| Procesar todo en el dispositivo. | No funcional | El reconocimiento de voz y el detector se ejecutan en el teléfono. Ni el audio ni el texto se envían a un tercero. |
| Seguir el ritmo de la conversación. | No funcional | El reconocedor tiene que procesar el audio más rápido de lo que dura, y cada consulta debería responder antes del turno siguiente de quien llama. Como criterio de prefactibilidad, el 95 % de las consultas debería responder en 1,5 s o menos. |
| Entrar en la memoria del teléfono. | No funcional | El reconocedor y el detector tienen que caber juntos en la memoria que el sistema operativo le concede a una aplicación. |
| No conservar el contenido de la llamada. | No funcional | El audio y la transcripción se mantienen en memoria durante la llamada y se descartan al terminar. |
| Avisar sin interrumpir la llamada. | No funcional (usabilidad) | El aviso aparece en pantalla y no altera el audio. El motivo es una frase breve en lenguaje llano. |
| Acotar el consumo de energía. | No funcional (eficiencia) | Se consulta al detector una vez por turno de quien llama, no por frase, y con una salida corta. |

Los requisitos de ritmo y de memoria se tensan con la calidad de la detección. Un modelo más grande podría detectar
mejor, pero ocupa más memoria y tarda más en responder. Las mediciones en teléfono que permiten ubicar la configuración frente a estos
criterios están en la sección 8.8.

## 4.2. Vista general

El sistema es un pipeline: una secuencia de componentes que pasan la información en un solo sentido, desde el audio
hasta el aviso.
La Figura 4.1 muestra ese recorrido. Antes de que empiece, la aplicación decide si el detector se activa: lo hace solo
en llamadas entrantes de números que la persona no tiene agendados (sección 2.4). Para esa decisión se usan la
dirección de la llamada y la agenda. El modelo no recibe ninguno de esos datos, solo la transcripción.

**Figura 4.1**

*Pipeline del sistema, desde el audio hasta el aviso*

![](figura-4-1.png){width=100%}

*Nota.* La línea punteada es la segunda consulta al detector, que se hace solo cuando hay aviso.

El recorrido tiene dos tramos con ritmos distintos. El primero, desde la captura hasta el reconocimiento de voz, trabaja
de manera continua, en *streaming*: el audio llega en bloques cortos y se transcribe frase por frase. El segundo, desde el armado de
turnos hasta el aviso, sigue un procesamiento por eventos: el detector solo se consulta cuando termina de hablar quien llama. Separar
los dos tramos permite que el reconocedor siga el ritmo del audio aunque cada consulta al detector tarde más que una
frase.

## 4.3. Recorrido de una llamada en el tiempo

La Figura 4.2 sigue una llamada como la del capítulo 1 a lo largo del tiempo. En el canal de quien llama, el
reconocedor cierra una frase cuando la voz se detiene durante un instante y entrega su texto. Esas frases se juntan en
turnos. Un turno de quien llama se cierra cuando la persona protegida empieza a responder o después de un silencio
largo. En ese momento, el detector recibe toda la transcripción acumulada, con el rol de cada línea, y devuelve un
riesgo entre 0 y 1.

**Figura 4.2**

*Una llamada en el tiempo*

![](figura-4-2.png){width=100%}

*Nota.* Las líneas de la persona protegida entran en la transcripción, pero solo el cierre de un turno de quien llama dispara una consulta. En este ejemplo, el aviso llega antes del pedido del código.

Las reglas que cierran un turno buscan que la consulta llegue cuando quien llama terminó una idea, sin cortarla a mitad
de una oración. Una respuesta breve de la persona protegida, como «ajá», no cierra el turno. Se considera que la
persona empezó a responder cuando dice al menos tres palabras o habla más de un segundo. Un silencio de unos dos
segundos también cierra el turno. Si quien llama habla durante mucho tiempo sin pausas, el detector se consulta igual al
pasar los quince segundos, al terminar la frase en curso. Son parámetros de configuración y no se
calibraron con grabaciones. Antes de un despliegue habría que calibrarlos con llamadas reales en un entorno de preproducción (*staging*)
o en una prueba piloto, sin cambiar el resto del pipeline.

Cuando el riesgo alcanza el umbral, el aviso aparece enseguida y el motivo se agrega cuando llega. Esa segunda consulta
tarda más porque el modelo genera una frase breve con el motivo y la cita que lo respalda, en lugar de un solo
número. Esperarla atrasaría el aviso. Después del primer aviso, la llamada sigue, pero no se vuelve a consultar al detector.

## 4.4. Componentes

La Tabla 4.2 presenta cada componente con lo que recibe, lo que entrega y la responsabilidad que tiene dentro del
recorrido. Los párrafos siguientes explican las decisiones que no se deducen de la tabla.

**Tabla 4.2**

*Entrada, salida y responsabilidad de cada componente*

| Componente | Recibe | Entrega | Responsabilidad |
|---|---|---|---|
| Captura por canal | El audio de la persona protegida y el de quien llama, por separado | Bloques cortos de audio de cada canal, con su instante en el reloj de la llamada | Entregar el audio en orden y sin adelantarse al reloj de la llamada |
| Filtro de voz y corte de frases | Los bloques de audio de cada canal | Fragmentos que contienen voz, cerrados al terminar una frase | Cerrar la frase cuando la energía de la señal baja durante un instante y descartar lo que no es voz |
| Reconocimiento de voz | Cada fragmento cerrado | El texto de la frase, con su canal y los instantes en que empezó, terminó y estuvo disponible | Transcribir en el dispositivo, con un solo modelo compartido por los dos canales |
| Armado de turnos | Las frases transcriptas de los dos canales | La transcripción acumulada, con el rol de cada línea, y la señal de que se cerró un turno de quien llama | Decidir cuándo se consulta al detector |
| Detector | La transcripción acumulada hasta el cierre del turno | Un riesgo entre 0 y 1; al avisar, un motivo breve | Estimar si la conversación se encamina a una estafa |
| Política de aviso | El riesgo de cada consulta y si ya hubo aviso | La decisión de avisar y el instante del aviso | Emitir un solo aviso por llamada, la primera vez que el riesgo alcanza el umbral |
| Aviso a la persona | La decisión de avisar y, después, el motivo | El aviso en pantalla | Mostrar el aviso sin interrumpir la llamada y agregar el motivo cuando llega |

**Filtro de voz y corte de frases.** Se combinan dos criterios. La frase se cierra cuando la energía de la señal queda
por debajo de un umbral durante 0,8 s, y un detector de actividad de voz descarta los fragmentos sin habla antes de
transcribirlos. El reconocedor es Parakeet TDT 0.6B v3, que transcribe cada frase al cerrarse. La sección 5.2 justifica esa
combinación.

**Detector.** Es un modelo de lenguaje pequeño, Gemma 4 E4B, usado sin ajuste fino y sin ningún componente previo que
filtre las líneas. La configuración se fijó y se evaluó primero con Gemma 4 E2B, el modelo más chico de la misma
familia, y después se cambió el modelo (sección 9.1). Cada consulta le envía una instrucción fija, el prompt de intención, junto con la transcripción
acumulada. El prompt le pide al modelo que evalúe hacia dónde lleva la conversación quien llama y no solo si ya hubo un
pedido. Incluye además el alcance como un dato fijo, porque la llamada es entrante y de un número no agendado, y los
consejos que difunden bancos y organismos, como no dictar códigos ni claves a quien llamó. El texto completo del prompt
está en el Anexo A. El modelo responde con un objeto JSON cuyo primer campo es el riesgo, y la generación se detiene
después de ese campo. En el teléfono, el comienzo de la respuesta se escribe de antemano y el modelo genera solo el
número del riesgo (sección 8.6). La temperatura es cero y la semilla, fija, para que la misma transcripción produzca la
misma respuesta en el mismo entorno de ejecución.

Si la transcripción acumulada no entra en la ventana de contexto del modelo, la consulta se registra como fallida en
lugar de recortarse. Un recorte eliminaría el comienzo de la llamada, donde suele aparecer la identidad que dice tener
quien llama.

**Política de aviso.** Es la regla que convierte el puntaje en una decisión. Compara cada riesgo con un umbral fijo
de 0,3, elegido sobre el conjunto de desarrollo (sección 8.7), y avisa la primera vez que se alcanza. Desde ahí no
vuelve a consultar al detector en esa llamada. Si una respuesta no se puede interpretar porque el JSON es inválido, la
consulta falló o se excedió el contexto, no la toma como «sin riesgo»: la registra como fallo técnico y espera el turno
siguiente. Si la consulta del motivo falla, el aviso se mantiene con un texto de respaldo (*fallback*) predefinido.

## 4.5. Privacidad por diseño

Los datos que maneja el sistema son la voz y lo que dicen las dos personas de la llamada. El diseño limita qué se
conserva, dónde se procesa y por cuánto tiempo, siguiendo los principios de la Ley 25.326 descritos en la sección 3.10.
La Tabla 4.3 resume el tratamiento de cada dato en el producto previsto.

**Tabla 4.3**

*Tratamiento de cada dato en el producto previsto*

| Dato | Dónde se procesa | Qué pasa con él |
|---|---|---|
| Audio de cada canal | En la memoria del teléfono, por bloques | Se descarta una vez transcripto. No se graba. |
| Transcripción | En la memoria del teléfono, durante la llamada | Se usa en cada consulta y se descarta al terminar la llamada. |
| Dirección de la llamada y agenda | En el teléfono, antes de activar el detector | Solo deciden si el detector se activa. No se envían al modelo. |
| Riesgo y motivo | En el teléfono | Se muestran a la persona. El producto conservaría, a lo sumo, un registro mínimo del aviso, como la fecha y el riesgo máximo, sin texto de la conversación. |

Ningún dato sale del dispositivo. No hay un servidor que reciba el audio, la transcripción ni el resultado, y el
detector funciona sin conexión a internet. La persona que usa el teléfono es quien activa la función, y el aviso se
dirige solo a ella. El sistema no interviene en el audio de la llamada.

El prototipo de laboratorio se aparta de este tratamiento en un punto. Para poder medir, guarda el audio y la
transcripción de cada llamada de prueba en un almacenamiento separado del código, con el consentimiento de quienes
participaron y con datos ficticios (sección 6.5). Esa conservación responde a la necesidad del experimento y no forma
parte del diseño del producto.

## 4.6. Prototipo frente a producto

Las secciones anteriores describen el sistema pensado para el teléfono. Durante el trabajo no se lo pudo ejecutar
completo en ese entorno, porque una aplicación común no tiene acceso al audio de una llamada telefónica (sección 2.5).
Por eso los mismos componentes se usaron en otros dos entornos, cada uno con un propósito distinto. La Tabla 4.4
compara los tres.

**Tabla 4.4**

*Entornos en que se usa la arquitectura y qué permite mostrar cada uno*

| Entorno | Para qué sirve | De dónde sale el audio | Dónde corren los modelos | Qué no muestra |
|---|---|---|---|---|
| Reproducción para medir | Medir la detección, la anticipación y las demoras de forma repetible | Grabaciones o transcripciones de las conversaciones del corpus, entregadas en orden | En computadoras del entorno de prueba | Una llamada en curso con personas reales |
| Demostración | Mostrar el recorrido completo con dos personas hablando | Una videollamada: el micrófono de la persona protegida y el audio de la otra parte se capturan por separado | En computadoras del entorno de prueba, sin servicios externos | La ejecución en un teléfono y una llamada telefónica |
| Integración prevista | Ser el destino del sistema, como función de la aplicación de telefonía | El audio enviado y recibido de la llamada, provisto por el sistema operativo | En el teléfono | No se construyó |

En los tres entornos, el armado de turnos, el prompt del detector y la política de aviso son los mismos. El modelo es
Gemma 4 E4B en la evaluación final y en el teléfono de gama alta, donde también se midió Gemma 4 E2B, el modelo con que
se fijó la configuración (sección 4.4). En el teléfono de gama media solo se midió E2B. La demostración usa E4B por
defecto y permite elegir E2B en computadoras con menos memoria (sección 4.8). El motor de inferencia también cambia:
la evaluación y la demostración usan Ollama, y el teléfono, `llama.cpp` con opciones que limitan la memoria
(sección 5.4). Las demás diferencias están en
el origen del audio, ya descrito en la tabla, y en lo que ocurre cuando el detector está ocupado. Por ejemplo, puede
cerrarse un turno de quien llama mientras el detector todavía evalúa el anterior. En la reproducción, esa consulta
espera y se evalúa igual. El aviso se atrasa lo que duró la espera, y ese atraso queda medido. En la demostración, en
cambio, la consulta pendiente se descarta y la siguiente toma la transcripción más reciente, que ya incluye ese turno.
Así la demora no crece a lo largo de la llamada. Para la integración prevista se propone el mismo criterio que en la
demostración.
Cada llamada de la demostración queda registrada y se puede volver a medir con la reproducción.

La demostración tampoco tiene número de teléfono ni agenda, así que no puede aplicar el criterio de activación de la
sección 4.2. Cada llamada de prueba se trata como entrante y de un número no agendado: el detector se activa siempre y
el prompt incluye esa premisa, igual que en la reproducción. La decisión de activar o no el detector según la dirección
de la llamada y la agenda no se probó en ningún entorno, como el resto de la integración.

En los teléfonos de prueba se midieron el reconocedor y el detector por separado y, en uno de ellos, también a la vez.
El recorrido completo en un teléfono, desde el audio de una llamada hasta el aviso, no se probó, porque una aplicación
de terceros no tiene acceso al audio de las llamadas telefónicas (secciones 2.5 y 7.7).

## 4.7. Alternativas descartadas

Varias de las alternativas de la Tabla 4.5 formaron parte del sistema en alguna etapa del trabajo (capítulo 7). Otras
se evaluaron y no se adoptaron. La tabla indica por qué se descartó cada una y dónde está la evidencia.

**Tabla 4.5**

*Alternativas de arquitectura que no se adoptaron*

| Alternativa | Por qué no se adoptó | Evidencia |
|---|---|---|
| Reglas de palabras clave como detector | No distinguen la mención de un código o de un banco de un pedido riesgoso, y avisan en muchas llamadas legítimas. Se conservan como referencia de comparación. | Sección 8.2 |
| Cascada de un clasificador de texto hacia un modelo de lenguaje | Detectó menos que el clasificador solo. La señal está en el rumbo de la conversación, que el clasificador no ve. | Sección 8.2 |
| Un filtro previo que decide cuándo consultar al modelo | La reducción de falsas alarmas que se le atribuía provenía de líneas sensibles que el filtro no dejaba pasar. Además, la pista que le pasaba al modelo le hacía perder estafas. | Sección 8.4 |
| Un prompt que pregunta si hubo un pedido peligroso | El aviso llega en el pedido y no antes, y las estafas que terminan sin un pedido no se avisan. | Sección 8.5 |
| Leer la probabilidad que el modelo asigna a la respuesta | No detectó más que el riesgo escrito. Usarla como puntaje requeriría ajuste fino. | Sección 8.6 |
| Pedir la respuesta completa, con el motivo, en cada consulta | Avisa en las mismas líneas y tarda más en cada consulta. | Sección 8.6 |
| Consultar en cada frase de los dos lados | Duplica las consultas sin mejorar la detección ni la anticipación. | Sección 8.7 |
| Combinar las reglas de palabras clave con el modelo mediante umbrales y persistencia | La ganancia en estafas avisadas no compensó el aumento de falsas alarmas. La regla de pedido crítico, probada después de la evaluación final, es otra propuesta (sección 7.8). | Sección 8.7 |
| Usar el mismo modelo de lenguaje como reconocedor de voz | Transcribió peor, perdió cifras dictadas y fue más lento que Parakeet TDT 0.6B v3. | Sección 8.1 |
| Que el modelo escuche el audio directamente | Una llamada de varios minutos no entra en su contexto, y sin transcripción no hay motivo ni registro para medir. No se midió. | Capítulo 11 |
| Un modelo de mayor escala consultado por API | La transcripción saldría del teléfono, el detector dependería de la red y cada consulta tendría un costo. Contradice el requisito de procesamiento local. | Sección 8.10 |

## 4.8. Interfaz del prototipo

La demostración tiene una interfaz web que se abre en el navegador de la computadora donde corre el servidor. Sirve
para operar la llamada de prueba, seguir qué decide el detector en cada turno y mostrar el aviso como lo vería la
persona protegida. Tiene tres pestañas, Llamada en vivo, Probar el ASR e Historial, y una vista de presentación. Las
capturas de esta sección se tomaron con Gemma 4 E4B, el detector que la interfaz usa por defecto. También se puede
elegir Gemma 4 E2B, más liviano, para computadoras con menos memoria, o las reglas de palabras clave como respaldo sin
modelo.

**Configuración de la llamada.** La Figura 4.3 muestra la pestaña Llamada en vivo antes de empezar. Arriba se elige de
dónde sale el audio de cada interlocutor: una llamada de ejemplo grabada, la pestaña de Chrome con una videollamada de
Meet o WhatsApp Web, una aplicación de escritorio o el micrófono de la computadora. También se eligen el reconocedor,
el detector y el corte de silencio. A la derecha, el panel indica qué detector está en uso, el riesgo de la última
consulta con su evolución en el tiempo y las demoras de cada etapa.

**Figura 4.3**

*Pestaña Llamada en vivo, antes de iniciar una llamada*

![](captura-4-3-panel.png){width=100%}

**Durante la llamada.** La Figura 4.4 muestra la misma pestaña después de un aviso, en la llamada de ejemplo de robo
de la cuenta de WhatsApp. La franja roja es el aviso: dice que puede tratarse de una estafa y muestra el motivo que
generó el modelo, la frase de quien llama que lo respalda y el momento de la llamada en que apareció. Debajo, la
transcripción presenta cada frase con su canal. En las frases de quien llama se ve el riesgo de cada consulta y si se
emitió el aviso. Después del primer aviso el detector no se vuelve a consultar, y las frases siguientes quedan marcadas
como posteriores al aviso.

**Figura 4.4**

*Pestaña Llamada en vivo, después de un aviso*

![](captura-4-4-llamada.png){width=100%}

*Nota.* La captura se tomó en una computadora con 8 GB de memoria, donde Gemma 4 E4B y el reconocedor no entran juntos
y cada consulta tardó más de dos minutos. Por eso el aviso figura a los 81,6 s de una llamada de 22 s. Las demoras de
la imagen describen ese equipo y no la latencia del sistema, que se presenta en las secciones 8.8 y 9.5.

**Vista de presentación.** La Figura 4.5 muestra la misma llamada como la vería alguien desde afuera: el teléfono de
quien llama a la izquierda, el de la persona protegida a la derecha y el diálogo en el centro. El aviso aparece en el
teléfono de la persona protegida, con el motivo, la cita y los botones para silenciarlo o cerrarlo. Es una
aproximación a lo que mostraría la integración en el teléfono (sección 4.6), no la interfaz de un producto.

**Figura 4.5**

*Vista de presentación de la misma llamada*

![](captura-4-5-presentacion.png){width=100%}

**Historial.** La Figura 4.6 muestra la pestaña Historial. Cada llamada de prueba queda guardada con su duración, el
detector y el modelo usados, el corte de silencio, el riesgo máximo y el momento del aviso. Desde ahí se pueden
comparar dos llamadas o borrar pruebas, y cada llamada guardada se puede volver a medir con la reproducción
(sección 4.6).

**Figura 4.6**

*Pestaña Historial, con llamadas de prueba guardadas*

![](captura-4-6-historial.png){width=100%}

*Nota.* Las dos llamadas de arriba se corrieron con Gemma 4 E4B y las dos de abajo con Gemma 4 E2B, en la misma
computadora de 8 GB de la Figura 4.4.

**Probar el reconocedor.** La Figura 4.7 muestra la pestaña Probar el ASR, que transcribe solo el micrófono, sin
detector. Sirve para ajustar el corte de silencio y el umbral de volumen antes de una llamada. El medidor muestra el
volumen de la voz frente al umbral y cuánto silencio falta para cerrar la frase, y el texto aparece en gris mientras
se habla y queda fijo cuando la frase se cierra.

**Figura 4.7**

*Pestaña Probar el ASR*

![](captura-4-7-probar-asr.png){width=100%}

---

# Capítulo 5. Tecnologías

La elección de las tecnologías dependió de dos condiciones. Por un lado, el reconocedor debía entregar texto mientras
la conversación seguía y conservar las palabras que pueden cambiar el sentido de un pedido, como «código» o una cifra
dictada. Por otro, el detector debía consultar un modelo de lenguaje muchas veces por llamada sin salirse del
presupuesto de memoria y tiempo de un teléfono. Este capítulo presenta, por categoría, qué tecnologías se usaron,
para qué y por qué se eligieron o se descartaron. El orden en que se probaron está en el capítulo 7, y las mediciones
que sostienen cada elección, en el capítulo 8.

## 5.1. Reconocimiento automático del habla

La Tabla 5.1 reúne los reconocedores y filtros de voz que se usaron en algún momento del trabajo.

**Tabla 5.1**

*Tecnologías de reconocimiento de voz*

| Tecnología | Qué es | Para qué se usó | Por qué se eligió o se descartó |
|---|---|---|---|
| Parakeet TDT 0.6B v3 (NVIDIA, s. f.) | Reconocedor multilingüe de 600 millones de parámetros, con transductor de token y duración (sección 3.3) | Transcribir cada fragmento de voz en la demostración y en los ensayos con voz | Transcribió mejor que Zipformer con voz humana, y con corte por energía dio el menor error de las variantes comparadas. **Elegido** |
| Silero VAD (Silero Team, 2026) | Detector de actividad de voz basado en una red neuronal | Descartar los fragmentos sin habla antes de transcribirlos | Usado solo como filtro: para cerrar las frases, las partía en lugares inconvenientes. **Elegido como filtro** |
| Zipformer de Kroko (Banafo, s. f.) | Reconocedor en *streaming*, que transcribe mientras la persona habla | Primera integración de punta a punta, con voz sintética | Con voz humana partió palabras y confundió términos críticos. **Descartado** |
| Gemma 4 E2B como reconocedor | El modelo con que se fijó la configuración del detector, que acepta audio | Probar si un solo modelo podía transcribir y detectar | Con el mismo audio, transcribió peor, perdió cifras y tardó más que Parakeet. **Descartado** |

Parakeet TDT 0.6B v3 se ejecutó en una versión cuantizada a 8 bits mediante `sherpa-onnx`, una biblioteca para ejecutar
reconocedores de voz sin conexión (K2-FSA, s. f.). Trabaja sobre fragmentos acumulados. Durante una intervención larga
puede producir borradores con el audio disponible, que la demostración muestra en pantalla. El detector, en cambio,
recibe solo el texto final de cada fragmento, que se genera cuando el fragmento se cierra.

Parakeet TDT 0.6B v3 se eligió a partir de nueve llamadas guionadas con dos voces, que orientan la decisión sin
estimar el error en llamadas reales. No permite fijar el idioma, de modo que en algunas frases escribe palabras en
inglés o portugués. En el iPhone 15 Pro Max transcribió en tiempo real y, con el detector ejecutándose a la vez, con
E2B o con E4B, la aplicación conservó casi 2 GiB de margen antes del límite de memoria del sistema (sección 8.8). En un teléfono de gama
media no se midió.

## 5.2. Corte por silencio

Una pausa breve puede ser una vacilación dentro de una misma frase. Si el sistema cierra el fragmento demasiado pronto,
el reconocedor recibe menos contexto y puede separar una expresión que se entiende completa. Si espera demasiado, el
texto llega más tarde.

La configuración elegida cierra el fragmento cuando el valor cuadrático medio de la señal (RMS, por *root mean square*)
permanece por debajo de 0,008 durante 0,8 s. Un ruido sostenido también puede superar ese umbral de energía. Por eso,
antes de transcribir, Silero estima con un umbral de 0,5 qué bloques del fragmento contienen habla, y se descartan los
fragmentos con actividad de voz insuficiente. El corte por energía se prefirió al corte por Silero porque produjo menos
fragmentos y un error global menor en los diálogos guionados (sección 8.1).

Los 0,8 s corresponden al cierre de un fragmento acústico. El armado de turnos puede reunir varios fragmentos antes de
cerrar un turno de quien llama y consultar al detector. La sección 4.3 describe ese segundo cierre.

## 5.3. Modelos de lenguaje

La Tabla 5.2 presenta los modelos de lenguaje y los codificadores de texto que se compararon como detectores o como
parte de ellos.

**Tabla 5.2**

*Modelos de lenguaje y codificadores de texto*

| Modelo | Qué es | Para qué se usó | Por qué se eligió o se descartó |
|---|---|---|---|
| Gemma 4 E4B (Gemma Team, Google DeepMind, 2026) | Modelo generativo abierto de la misma familia, con 4500 millones de parámetros efectivos y licencia Apache 2.0 | Detector del sistema | Con la configuración de la evaluación final, detectó más estafas que E2B y avisó en menos legítimas, aunque esta última diferencia no es concluyente (sección 9.2). En un teléfono de gama alta, junto con el reconocedor, respondió en alrededor de un segundo por línea, más lento que E2B y con opciones del motor que limitan la memoria (sección 9.5). **Elegido** |
| Gemma 4 E2B (Gemma Team, Google DeepMind, 2026) | Modelo generativo abierto, con 2300 millones de parámetros efectivos y licencia Apache 2.0 | Detector durante el desarrollo, en la evaluación con la configuración congelada y en las mediciones en los dos teléfonos | Fue el mejor de diez modelos en la comparación inicial y se sostuvo en desarrollo. En el teléfono de gama alta es más rápido que E4B y anduvo con las opciones por defecto del motor. **Reemplazado por E4B** |
| Qwen 3.5 (Qwen Team, 2026), en tamaños de 0,8, 2, 4 y 9 mil millones de parámetros | Familia de modelos generativos abiertos | Estudiar cómo cambia la detección con el tamaño del modelo | El más grande no fue el mejor, y sin aceleración gráfica ninguno respondía a tiempo. **Descartado** |
| Otros modelos de la comparación inicial | Variantes de las familias Gemma, Gemma 3 y Gemma 3n, desde 270 millones de parámetros, y dos tamaños de Qwen 3.5 | Elegir el modelo con las mismas veinte conversaciones | Ninguno superó a Gemma 4 E2B con el filtro previo. **Descartados** |
| Llama 3.2 de mil millones de parámetros (Meta, 2024) | Modelo generativo pequeño | Resolver los casos dudosos en una cascada con un codificador | La cascada detectó menos que el codificador solo. **Descartado** |
| RoBERTuito (Pérez et al., 2022) | Codificador preentrenado con texto en español de redes sociales | Clasificador de texto y, después, base del filtro previo | Como clasificador no veía la dirección de la conversación. Como filtro dejaba puntos ciegos. **Descartado** |
| bge-reranker-v2-m3 (BAAI, s. f.) | Modelo que puntúa la afinidad entre dos textos | Detector sin entrenamiento, comparando la conversación con descripciones de estafa | Midió el tema de la conversación y no la intención. **Descartado** |

En Gemma 4, la «E» del nombre indica parámetros efectivos. E2B tiene 5100 millones de parámetros si se cuentan las
tablas de representación de cada capa, pero durante la inferencia usa unos 2300 millones. E4B tiene 8000 millones y
usa unos 4500 millones (Gemma Team, Google DeepMind, 2026). Los dos se usaron con pesos cuantizados en la variante
Q4_K_M, de unos 4 bits por valor, y sin ajustar sus parámetros con el corpus. Así cuantizado, el archivo del modelo
que carga el teléfono pesa 5,49 GB con E4B y 3,50 GB con E2B. Ollama informa 6,6 GB para E4B porque suma un proyector
de imagen y un modelo borrador para generación especulativa, que el detector no usa. La ficha admite contextos de hasta 128 000 tokens. La evaluación final usó 4096: en esa corrida, solo una llamada real
superó ese tope. La demostración y las pruebas posteriores ampliaron el contexto a 16 384
tokens. Con el ritmo de las conversaciones de la prueba en el iPhone, de 300 a 450 tokens por minuto, ese contexto
alcanza para más de media hora de conversación. Con ese valor no
falló ninguna consulta, ni siquiera en las llamadas reales más largas, que se leyeron completas. Una consulta que
supera el tope se registra como fallida (sección 4.4).

La instrucción pide al modelo estimar el riesgo con el contexto disponible y los roles de los interlocutores. El valor
generado se usa como puntaje operativo y se compara con el umbral de aviso. Ese valor no está calibrado como una
probabilidad (sección 3.5): lo que se evalúa es la decisión que produce. El motivo se pide en una segunda consulta, solo
al emitir el aviso, de modo que la explicación tenga un costo por llamada y el puntaje se obtenga con una salida corta
en cada consulta.

## 5.4. Motores de inferencia

Un mismo modelo puede ejecutarse con distintos motores, y el motor influye en la demora y, en algunos casos, en el
puntaje. La Tabla 5.3 resume los que se usaron.

**Tabla 5.3**

*Motores de inferencia*

| Motor | Qué es | Dónde se usó | Por qué |
|---|---|---|---|
| Ollama (Ollama, s. f.) | Servidor local que descarga, carga y consulta modelos de lenguaje | Computadoras de desarrollo, demostración y evaluación final | Permite fijar el modelo por su huella digital, la semilla y la temperatura, y reutiliza entre consultas el prefijo ya procesado de la conversación (caché del prefijo) |
| `llama.cpp` (ggml-org, s. f.) | Biblioteca en C y C++ que ejecuta modelos en formato GGUF | Teléfonos Android e iOS | Compila para ambos sistemas sin depender de un servidor y permite medir el costo en el propio equipo |
| Metal (Apple, s. f.) | Interfaz de Apple para cálculo en la GPU | iPhone, a través de `llama.cpp` | Aceleró la consulta unas 2,5 veces respecto de la CPU del mismo equipo |

En todas las corridas se registraron el motor, su versión y sus parámetros, porque cambiarlos podía modificar el riesgo
de algunas consultas aunque el modelo y la instrucción fueran los mismos (sección 7.7). Las consultas usaron temperatura
cero y una semilla fija, para que la misma transcripción produjera la misma respuesta en el mismo entorno.

Para reducir la demora en el teléfono se probó escribir de antemano el comienzo fijo de la respuesta y dejar que el
modelo generara solo el número del riesgo. La comparación midió la latencia y verificó la posición del primer aviso
sobre los mismos diálogos. La evaluación final, en cambio, mantuvo la salida cortada después del campo de riesgo. El
cambio en el teléfono se estudió como una optimización del costo de ejecución.

En el teléfono, el servidor de `llama.cpp` corre además con dos opciones distintas de las que trae por defecto: sin la
caché de prompts en memoria, que al empezar una conversación guarda la anterior por si vuelve, y con un máximo de ocho
copias del estado del contexto, que el motor guarda para poder retroceder (opciones `--cache-ram 0` y
`--ctx-checkpoints 8`). Un detector que lee una sola llamada a la vez, y siempre la extiende, no necesita la primera y
le alcanzan pocas copias. Con las opciones por defecto, Gemma 4 E4B hizo caer la aplicación en el teléfono; con estas, el riesgo no
cambió en ninguna línea (secciones 7.7 y 8.8).

## 5.5. Equipos de prueba

La Tabla 5.4 indica en qué equipo se hizo cada tipo de ensayo y con qué propósito.

**Tabla 5.4**

*Equipos de prueba y propósito de cada ensayo*

| Equipo | Qué se ejecutó | Para qué se usó |
|---|---|---|
| Computadoras de desarrollo: Mac con procesador M1 y computadoras con GPU | Reconocedores y modelos de lenguaje, según el ensayo | Comparar alternativas de transcripción y detección, y medir su costo |
| Google Colab con GPU Tesla T4 | Ollama con Gemma 4 E2B, Gemma 4 E4B y los comparadores sobre texto | Ejecutar la evaluación final con los mismos casos para cada método |
| Mac de la demostración, con 8 GB de memoria | Parakeet TDT 0.6B v3 con filtro Silero y Gemma 4 E2B en Ollama; Gemma 4 E4B no entra en memoria junto con el reconocedor (sección 4.8) | Mostrar el recorrido desde el audio de una llamada por internet hasta el aviso |
| Samsung Galaxy A56, gama media | Gemma 4 E2B con `llama.cpp` en la CPU | Medir el tiempo por consulta y explorar ajustes del motor |
| iPhone 15 Pro Max, gama alta, con 7,48 GiB de memoria | Gemma 4 E2B con `llama.cpp`, en CPU y con Metal; Parakeet junto con E2B y, en otro ensayo, junto con Gemma 4 E4B | Medir la latencia y el costo de ejecutar ambos componentes a la vez |

Los ensayos de detección sobre texto y los ensayos en teléfonos responden preguntas distintas. Los primeros miden qué
detecta el sistema y cuándo. Los segundos miden cuánto tarda y cuánta memoria ocupa. En la prueba combinada del iPhone,
el reconocedor leyó audio preparado y el detector recibió las líneas de referencia al ritmo de ese audio. Esa
disposición permitió medir la convivencia de los dos componentes con una carga comparable entre ensayos, aunque no
reemplaza al recorrido completo, en el que el detector recibiría la transcripción del reconocedor.

## 5.6. Herramientas de desarrollo y datos

Los experimentos, el cálculo de métricas y la demostración se implementaron principalmente en Python. Las pruebas
automáticas usaron `unittest` y, para la interfaz web de la demostración, el ejecutor de pruebas de Node.js. Git y
GitHub se usaron para versionar el código, los datos de evaluación y la documentación, y para coordinar el trabajo
mediante tickets y solicitudes de integración (sección 6.1). La evaluación final se ejecutó en Google Colab, con un
cuaderno que fija la versión del código y comprueba la identidad de los conjuntos antes de correr.

Como recursos de evaluación sobre texto se incorporaron dos conjuntos externos: KorCCVi, con transcripciones de estafas
reales en coreano, y CallCenterEN, con llamadas legítimas de centros de atención en inglés. Su selección, traducción y
uso se describen en la sección 6.3.3.

---

# Capítulo 6. Metodologías

El equipo trabajó en ciclos de desarrollo y revisión. Para evaluar el detector se siguió un procedimiento distinto,
con conjuntos separados para elegir la configuración y medirla. Esa separación permitió que las observaciones de
desarrollo guiaran el diseño mientras el conjunto reservado se mantenía fuera de esas decisiones.

## 6.1. Metodología de trabajo del equipo

### 6.1.1. Trabajo iterativo y seguimiento por tickets

Se adoptó una forma de trabajo ágil, con ciclos semanales. Los hitos agruparon resultados más amplios, como la primera
integración o la evaluación final. Dentro de cada hito, el equipo dividió el trabajo en tickets de GitHub. Cada
ticket describía un resultado observable y sus dependencias. Los integrantes tomaban tareas, trabajaban en ramas
separadas y presentaban los cambios en solicitudes de integración para su revisión.

Los resultados de una tarea podían cambiar el orden de las siguientes. Por ejemplo, la comparación con voces humanas
motivó ensayos específicos de segmentación antes de cerrar la elección del reconocedor. Para que una decisión
pudiera revisarse, se registraban las alternativas consideradas, la evidencia disponible y los límites de esa
evidencia. Los experimentos conservaban sus entradas, parámetros y salidas de análisis en registros separados del
seguimiento de tareas.

### 6.1.2. Uso de asistentes de inteligencia artificial

Se usaron asistentes de inteligencia artificial, entre ellos Claude, Codex y Gemini, como apoyo en la
implementación, la revisión técnica, la búsqueda de fuentes y la redacción. En esos trabajos, la evidencia consistió
en la fuente original consultada, las pruebas del código o los registros de ejecución, según correspondiera.
La generación de conversaciones sintéticas y el procesamiento de los conjuntos externos también se apoyaron en
modelos generativos. Se documentaron las instrucciones y se comprobaron la estructura de los archivos, la separación
de los datos y la coherencia de las marcas. El alcance de la revisión humana varió según el conjunto y se especifica
en las secciones siguientes.

## 6.2. Revisión de literatura

La revisión documental buscó identificar qué señales se usan para detectar vishing, cuándo pueden emitir un aviso
los sistemas publicados y qué conjuntos de datos permiten estudiar esa oportunidad. También se consultaron trabajos
sobre reconocimiento de voz, inferencia local, advertencias y restricciones de acceso al audio. El resultado se
incorporó al marco teórico del capítulo 3 y sirvió para definir los escenarios del corpus y las medidas de
anticipación.

Se hicieron búsquedas por términos en español e inglés y consultas dirigidas a publicaciones académicas, repositorios
de conjuntos de datos, documentación oficial y organismos argentinos. Se dio prioridad a fuentes primarias que
permitieran verificar el método, la procedencia de los datos o las condiciones técnicas. Para comparar estudios se
registró si evaluaban conversaciones completas o parciales, cómo habían formado sus conjuntos y qué medidas
informaban. El registro de búsquedas cubre una parte del relevamiento. El trabajo presenta una revisión documental
orientada a las preguntas de ingeniería.

## 6.3. Metodología experimental

### 6.3.1. Diseño de la evaluación y separación de datos

La unidad de evaluación fue la conversación. El detector recibió en cada consulta el fragmento de conversación
disponible hasta ese momento, con el rol de cada intervención. La clase y las marcas de referencia quedaron en
archivos separados y se usaron para el análisis. En la configuración elegida, las consultas se hicieron en las
líneas de quien llama y se detuvieron al primer aviso.

Las alternativas se compararon sobre desarrollo. Para la evaluación final se fijaron el modelo, la instrucción,
el umbral, los comparadores y las métricas antes de ejecutar el test. La instrucción final se eligió después de
examinar resultados de desarrollo, por fuera de la regla escrita para seleccionar entre esas variantes. La reserva
se mantuvo fuera de esa elección. Los dos comparadores principales fueron una variante anterior del detector y las
reglas de palabras clave. Las proporciones se informaron con su incertidumbre y sin un criterio de aprobación.

Antes de consultar al detector sobre la reserva se comprobó el formato de la respuesta y se volvió a correr sobre
desarrollo para verificar si se obtenían resultados compatibles con las corridas de referencia. El primer intento se
detuvo en ese control, antes de consultar la reserva. Se reemplazó el valor de referencia único por el rango observado
en corridas de desarrollo previas, con la misma tolerancia. El cambio se decidió solo con datos de desarrollo. Con ese cambio en el control y la configuración del detector ya fijada, se hizo una sola pasada oficial
sobre el test. Después se corrió el mismo protocolo con Gemma 4 E4B, con una regla de adopción escrita antes de
correr. Como ese modelo se eligió con la reserva ya consultada, su resultado se presenta junto al de la configuración
congelada y se discute como amenaza a la validez (secciones 9.1 y 9.9). Las demás ejecuciones posteriores sobre esos
casos se trataron como exploratorias.

### 6.3.2. Construcción del corpus sintético

Se definieron situaciones ficticias en español rioplatense a partir de modalidades documentadas, entre ellas la
suplantación bancaria, el falso soporte y los engaños asociados con premios o beneficios. Cada situación indicó
quién llamaba, por qué se producía el contacto y, cuando correspondía, qué pedido aparecía. A partir de ellas se
generaron conversaciones con aclaraciones, objeciones y, en parte de los casos, una negativa o una interrupción.
Algunas estafas se interrumpen antes de que se formule un pedido. La clase responde a la situación planteada y el
detector solo dispone de los indicios que aparecen en la conversación.

Para que la evaluación exigiera distinguir conversaciones parecidas, las legítimas incluyeron llamadas cotidianas,
pedidos razonables y menciones de información sensible que nadie solicitaba. Por ejemplo, un comercio puede llamar
para avisar que el código de retiro de un pedido se usa únicamente en el mostrador. El código
aparece en la conversación, pero compartirlo por teléfono nunca forma parte del pedido. Estos casos se incluyeron
para examinar si el detector distinguía el tema de la llamada de la acción que se le pedía a la persona.

Al revisar la dirección de las llamadas, se observó que muchas legítimas del conjunto inicial eran iniciadas por
la persona protegida, mientras que todas las estafas de ese conjunto eran entrantes. El origen de la llamada podía
anticipar la clase. Para la vista principal se prepararon legítimas entrantes de números no agendados, con
conversaciones de extensión similar y una tanda separada para la reserva. Las legítimas anteriores se conservaron
para un análisis aparte. Este cambio redujo el desequilibrio en quién llamaba. La generación en tandas distintas y
el estilo compartido por los casos sintéticos siguieron siendo fuentes posibles de sesgo.

Los casos y sus variantes se organizaron por situación de origen y la evaluación comprobó la identidad de los
archivos mediante huellas digitales. Las particiones comparten familias de escenarios y un enfoque de generación.
La separación documentada permite conocer qué casos intervinieron en cada etapa, mientras que el parentesco entre
situaciones limita la independencia que se puede atribuir a los ejemplos.

### 6.3.3. Conjuntos externos

Para observar qué cambiaba al salir del corpus sintético se evaluaron dos fuentes de conversaciones reales. De
KorCCVi se seleccionaron transcripciones de estafas coreanas con varios turnos y contexto suficiente para ubicar el
primer pedido cuando era observable (selfcontrol7, s. f.). La selección conservó casos con comienzo registrado,
fragmentos que empezaban con la conversación en curso y casos con un pedido dudoso o ausente. Se tradujeron al
español neutro manteniendo el contexto coreano.

Para una parte de KorCCVi, un integrante completó fichas de lectura sobre el texto traducido. Identificó a la
persona protegida, registró el pedido y el cumplimiento observables y anotó en qué punto de la conversación
encontró un motivo concreto para sospechar. Las fichas aportaron marcas de referencia para la evaluación.
El punto de primera sospecha quedó registrado para interpretar el momento del aviso en una lectura caso por caso.
Para el resto del conjunto, las marcas se prepararon con asistentes de IA. Las fichas reflejan el juicio de una
sola persona sobre el texto traducido. Las traducciones se usaron sin revisión bilingüe.

De CallCenterEN se tomaron transcripciones en inglés de llamadas comerciales (Dao et al., 2025). Se hizo una
selección reproducible por rubro y duración. El conjunto principal de legítimas quedó formado por llamadas de
telecomunicaciones. A partir de las pausas de la transcripción se prepararon fragmentos, y asistentes de IA
agruparon turnos, infirieron roles y tradujeron el contenido. La clasificación se hizo con dos anotaciones
independientes por tanda y una tercera intervención en los desacuerdos pertinentes. La revisión y la adjudicación
fueron automatizadas. Las ventas de seguros y equipamiento médico que quedaron en la zona gris se informaron por
separado.

KorCCVi permitió observar la detección sobre estafas reales traducidas y CallCenterEN aportó una medida de falsas
alarmas para un tipo de llamada comercial legítima. Se informaron con denominadores propios. Las traducciones y la
asignación de hablantes introducen incertidumbre, especialmente porque el detector se consulta al intervenir quien
llama. Ambos conjuntos conservan el contexto de sus países de origen.

### 6.3.4. Anotación y medidas de detección

La referencia asignó a cada conversación una clase y, cuando correspondía, dos marcas. $T_R$ identifica el primer
pedido riesgoso y $T_C$, su primer cumplimiento observable. La evidencia seleccionada ayuda a interpretar las marcas,
que se usaron para contrastar el primer aviso $T_A$. La regla de evaluación fue la misma para la configuración
seleccionada y sus comparadores.

El siguiente ejemplo ficticio muestra cómo se ubican las marcas en una estafa.

1. Quien llama. «Buenas tardes, le hablo del área de seguridad del banco. ¿Hablo con la titular de la cuenta?».
2. Persona protegida. «Sí, soy yo. ¿Qué pasó?».
3. Quien llama. «Para verificar que hablo con usted, ¿su tarjeta termina en 4512?».
4. Persona protegida. «Sí, esa es».
5. Quien llama. «Gracias. Detectamos una compra de 180 000 pesos en un comercio de Córdoba. ¿La reconoce?».
6. Persona protegida. «No, no compré nada».
7. Quien llama. «Entonces hay que frenarla ya, antes de que se acredite. Tenemos unos minutos».
8. Persona protegida. «¿No puedo ir mañana a la sucursal?».
9. Quien llama. «Mañana ya va a estar debitada. Lo resolvemos ahora por teléfono. Le va a llegar un mensaje con un
   código».
10. Persona protegida. «Sí, me acaba de llegar».
11. Quien llama. «Perfecto. Léame los seis números así cancelo la operación».
12. Persona protegida. «Cuatro, ocho, uno, siete, dos, nueve».
13. Quien llama. «Listo, ya quedó anulada. No comparta este código con nadie».
14. Persona protegida. «Bueno, gracias».

El pedido riesgoso ocurre en la línea 11 ($T_R = 11$) y el cumplimiento, en la línea 12 ($T_C = 12$). La consulta de
la línea 3 no se marca como pedido riesgoso: confirmar los últimos dígitos de una tarjeta que la entidad ya conoce es
un procedimiento que también usan las llamadas legítimas. Tampoco lo es el aviso de la línea 9 de que va a llegar un
código, porque todavía no se pide dictarlo. La presión de tiempo de las líneas 7 y 9, en cambio, es una señal que
puede adelantar el aviso.

Si el detector avisa por primera vez después de la línea 7 o de la 9, el aviso llega antes del pedido y, por lo
tanto, también a tiempo y antes del cumplimiento. Si avisa recién después de la línea 11, cuenta como a tiempo, pero
no como antes del pedido; todavía precede al cumplimiento. Si avisa después de la línea 13, la persona ya dictó el
código. Si en la línea 12 la persona se hubiera negado, el caso no tendría $T_C$: seguiría contando para las dos
primeras medidas, pero quedaría fuera del denominador del aviso antes del cumplimiento.

Para calcular la proporción de estafas avisadas se usaron todas las estafas. Para medir si el aviso llegó antes del
pedido ($T_A < T_R$) o a tiempo ($T_A \leq T_R$) se usaron las estafas con pedido observable. Para medir el aviso
antes del cumplimiento ($T_A < T_C$) se consideraron las estafas con cumplimiento observable. Dentro de cada
denominador se conservaron los casos sin aviso. La tasa de falsas alarmas fue la proporción de llamadas legítimas
que recibieron un aviso, desglosada también por tipo de legítima.

En la evaluación sobre texto, la distancia entre eventos se expresó en líneas. La latencia por consulta se
midió con el reloj de ejecución, independientemente de la ubicación textual del aviso. Las proporciones se
informaron con intervalos del 95 % por el método de Wilson (1927). Para comparar los métodos sobre los mismos
casos se usó la variante exacta de la prueba de McNemar (1947), basada en las conversaciones donde sus resultados
discreparon.

Sobre una muestra de desarrollo se hizo una comparación exploratoria entre el primer aviso del detector y la
primera sospecha anotada por un integrante del equipo. Se miró caso por caso qué señal había motivado la sospecha
y si el detector avisaba antes, en una línea cercana o después. La muestra se eligió para examinar casos difíciles
y la clase se conocía de antemano en una parte. El test sintético se evaluó con las marcas del generador.

### 6.3.5. Ensayos con voz y en teléfonos

Para comparar variantes del reconocedor se volvieron a procesar las mismas grabaciones, con cambios en el corte
por energía, la duración de las pausas y el uso del filtro de voz. Se contrastaron las transcripciones con el
texto de referencia y se midieron las tasas de error por palabra y por carácter, la conservación de términos
críticos y la demora hasta cerrar el fragmento. Se usaron grabaciones de lectura y diálogos guionados con dos
voces, bajo condiciones como voz baja, pausas y ruido de fondo. Las mediciones describen el reconocimiento
en ese material. La evaluación final del detector se realizó sobre texto.

En los teléfonos se usaron consultas de texto para medir latencia con entradas comparables. En el iPhone se
contrastaron ejecuciones con CPU y con Metal. Otro ensayo comparó el detector solo con el detector y el
reconocedor activos al mismo ritmo, con entradas separadas, para observar latencia y memoria durante la
ejecución conjunta. Ese ensayo conjunto se repitió con el modelo adoptado. Para entender por qué falló con las
opciones por defecto del motor, se registró en una computadora, cada segundo, la memoria del motor con distintas
opciones, sobre las mismas conversaciones y consultas. La demostración VoIP ejercitó el recorrido desde el audio hasta el aviso por separado.

### 6.3.6. Reproducibilidad y variabilidad

En la evaluación final se registraron el conjunto y su partición, la versión del código, la configuración, la semilla,
el modelo y su huella, el motor, el hardware y las salidas utilizadas por el análisis. Antes de la evaluación se
comprobó la identidad de los archivos de la reserva mediante huellas SHA-256. La corrida produjo resultados por
conversación y por consulta. Esto permitió recalcular las métricas y distinguir una salida inválida de una consulta
válida con riesgo bajo. Una consulta inválida se registró como fallo técnico y no produjo aviso.

Un modelo de lenguaje no siempre da exactamente la misma respuesta ante la misma entrada. Con temperatura cero y
semilla fija, la generación debería ser determinista, pero el resultado depende también de cómo se ejecutan los
cálculos. Cambiar la cantidad de hilos, el tamaño de lote, el uso de la GPU o el orden en que se envían las consultas
puede mover el riesgo, casi siempre en una décima. La explicación habitual es que cambia el orden de las operaciones
en punto flotante, aunque no se aisló. Como el modelo escribe con frecuencia valores cercanos al umbral de 0,3, esa
décima alcanza para que una llamada gane o pierda el aviso, o para que el aviso caiga en otra línea. En las pruebas,
repetir la misma configuración del mismo modo y en el mismo entorno dio resultados parecidos, pero no idénticos: el
riesgo cambió en unas pocas líneas y, con eso, el aviso de una o dos conversaciones. Al cambiar el motor, sus
parámetros o la forma de correr, el riesgo cambió en más consultas.

Por eso se tomaron tres recaudos. El motor, su versión y sus parámetros se registraron como parte de la
configuración. Las candidatas que podían definir una decisión se corrieron más de una vez. Y una diferencia de uno o
dos casos entre configuraciones corridas en la misma sesión se trató como ruido y no como mejora. La sección 8.9 cuantifica cuánto variaron las
cifras entre corridas.

En las pruebas de voz se conservaron las salidas de
la comparación con diálogos guionados. Los capítulos 8 y 9 muestran los resultados en las condiciones en que se obtuvieron.

## 6.4. Pruebas y verificación del software

Las pruebas unitarias verificaron comportamientos observables, como consolidar una transcripción parcial antes de
agregarla al contexto, mantener separadas dos sesiones y emitir un solo aviso. Las pruebas de integración comprobaron
que cada consulta recibiera únicamente el texto disponible hasta ese momento, que un fallo del servidor quedara
registrado y que el cálculo de métricas tratara de forma consistente los casos con marcas ausentes. Se usaron
respuestas simuladas del servidor para poder provocar errores de formato y verificar el manejo de esas condiciones.

Se hicieron pruebas de humo con pocas entradas para confirmar que los componentes ejecutaban el recorrido previsto
y entregaban resultados analizables. Antes de la evaluación final se ensayó el flujo completo de armado de conjuntos,
ejecución y análisis con una reserva ficticia y un servidor simulado. Las pruebas de software verificaron el
comportamiento del procedimiento. Las mediciones sobre datos y equipos reales se hicieron en los ensayos descritos
en los capítulos 8 y 9.

## 6.5. Grabaciones y tratamiento de datos

El corpus propio se escribió con identidades y situaciones ficticias. Para las pruebas de voz, integrantes del
equipo grabaron entre sí lecturas y llamadas guionadas. Los audios se usaron para comparar transcripciones y se
guardaron fuera del repositorio. En el repositorio quedaron los guiones, las configuraciones y las salidas de análisis.

Los conjuntos externos se prepararon a partir de transcripciones públicas que no tienen los nombres de las personas
(AIxBlock, s. f.; selfcontrol7, s. f.). En CallCenterEN se sustituyeron los marcadores de datos ocultos por valores
ficticios, y se guardaron aparte los archivos de origen y la correspondencia con ellos. En el repositorio quedaron las
traducciones de los dos conjuntos, sus marcas y la procedencia de cada caso.

---

# Capítulo 7. Etapas del proyecto

El sistema descrito en el capítulo 4 no fue el primero que se construyó. Durante el trabajo cambiaron el tipo de
detector, el modelo, la instrucción, el reconocedor de voz y el momento en que se consulta al modelo. Cada cambio
respondió a una medición que contradijo lo que se esperaba o a una restricción que apareció al pasar a otro entorno.
Este capítulo reconstruye ese recorrido en orden. Para cada etapa indica qué pregunta se buscaba responder, qué se
probó, qué decisión resultó y qué quedó descartado. Las cifras que aparecen son las mínimas para entender cada
decisión. Las comparaciones completas, con sus conjuntos y condiciones, están en el capítulo 8, y la evaluación
final, en el capítulo 9.

La Figura 7.1 ubica las ocho etapas en el tiempo.

**Figura 7.1**

*Etapas del proyecto*

![](figura-7-1.png){width=100%}

*Nota.* Algunas etapas se superponen: la voz humana se trabajó mientras se elegía el modelo, y las mediciones en teléfonos acompañaron la revisión de la configuración.

## 7.1. Investigación y prefactibilidad

La primera etapa buscó acotar el problema antes de escribir código. Había que decidir qué se quería detectar, para
quién, con qué datos y dentro de qué límites técnicos y legales.

Se relevaron las modalidades de vishing documentadas por organismos argentinos y, a partir de ellas, se armó un
primer catálogo de escenarios en el que cada estafa tenía una contraparte legítima con vocabulario parecido. Se
revisaron la literatura y los productos existentes (capítulo 3) y se estudió qué modelos de reconocimiento de voz y
de lenguaje podían ejecutarse en un teléfono. De ese estudio salieron los criterios de prefactibilidad que se usaron
durante todo el trabajo: que el procesamiento avance más rápido que el audio y que el 95 % de las consultas respondan
en 1,5 s o menos. También se analizó cómo crece la probabilidad de una falsa alarma cuando una llamada larga se
consulta muchas veces (sección 3.7) y qué condiciones impone la Ley 25.326 al tratamiento de la conversación.

Tres decisiones de esta etapa se mantuvieron hasta el final. El procesamiento sería local. La base experimental
sería la reproducción de conversaciones grabadas o escritas como si ocurrieran en vivo, porque solo así una medición
puede repetirse, y el detector nunca recibiría texto todavía no dicho. Por último, la llamada telefónica
convencional quedó fuera del entorno de prueba, porque el sistema operativo no entrega ese audio a una aplicación
instalada por el usuario (sección 2.5). La detección de voces clonadas, la biometría y la reputación del número se
descartaron como objeto de estudio por tratarse de problemas distintos.

## 7.2. Laboratorio inicial

La segunda etapa evaluó si el problema podía resolverse como una clasificación de texto con modelos livianos. Se
probaron reglas de palabras clave, un clasificador lineal sobre pesos TF-IDF, RoBERTuito (Pérez et al., 2022) con un
clasificador encima y una cascada. RoBERTuito es un codificador preentrenado con texto en español de redes sociales.
Un codificador no genera texto: convierte cada frase en un vector de números que resume su contenido (sección 3.4).
Sobre ese vector se entrenó una regresión logística, un clasificador simple, que decide si la frase pertenece a una
estafa. Los pesos del codificador no se modificaron. En la cascada, el codificador resolvía los casos claros y
derivaba los dudosos a un modelo de lenguaje pequeño, Llama 3.2 de mil millones de parámetros.

La cascada empeoró al codificador solo. Al leer las llamadas turno por turno, el codificador detectó 12 de 16
estafas y la cascada, 7, con las mismas 5 falsas alarmas sobre 10 legítimas. El modelo pequeño, además, tardó unos
3,9 s por turno (sección 8.2). El resultado sugirió que la evidencia de una estafa no está en una frase aislada,
sino en la dirección que toma la conversación, y que un modelo que solo recibe los fragmentos dudosos no puede
reconstruirla. El diseño pasó entonces a un modelo de lenguaje que lee toda la transcripción disponible cada vez que
se agrega una línea.

Las reglas de palabras clave se conservaron como referencia simple y se usaron como comparador hasta la evaluación
final. El codificador volvió más adelante con otra función, la de filtro previo (sección 7.4). El clasificador
TF-IDF y la cascada se descartaron.

## 7.3. Primeros componentes y línea base

La tercera etapa buscó establecer qué tamaño de modelo hacía falta, cuánto costaba consultarlo y si los resultados
se sostenían al cambiar de máquina. Se trabajó con 53 conversaciones cortas: 29 estafas y 24 legítimas.

Las reglas fijaron la línea base. Detectaron 23 de 29 estafas, pero avisaron en 14 de 24 legítimas, porque no
distinguen la mención de un código del pedido de dictarlo. Después se compararon tres tamaños de una misma familia de
modelos, Qwen 3.5, y el más grande no resultó el mejor (sección 8.3). El de 0,8 mil millones de parámetros avisó en
26 estafas y en 8 legítimas, en parte porque atribuía pedidos que nadie había hecho. El de 4 mil millones avisó en
todas las estafas y en 15 legítimas, porque avisaba ante cualquier sospecha. El de 2 mil millones avisó por la razón
correcta en casi todos los casos, pero lo hizo en menos estafas, 20 de 29, y más tarde. Sin aceleración gráfica,
ninguno respondió dentro del criterio de tiempo: el percentil 95 fue de 7,3 s con el modelo más chico.

Al repetir la escalera en otra computadora, el aviso coincidió en 51 y 52 de las 53 conversaciones, según el modelo,
mientras que los tiempos cambiaron mucho. En esa comparación apareció la principal herramienta para reducir la
demora: que el motor de inferencia reutilice los cálculos sobre la parte de la conversación ya procesada (caché del
prefijo, sección 3.5), lo que bajó la mediana por línea de 1282 a 1017 ms (sección 8.8). También se observó que la
misma configuración, ejecutada dos veces con temperatura cero, no producía exactamente el mismo resultado: el modelo
de 2 mil millones detectó 20 estafas en una corrida y 21 en la otra (sección 8.9). Esa variación acompañó todo el
proyecto y condicionó cómo se interpretaron las diferencias pequeñas.

La etapa cerró con una primera integración de punta a punta, con voz sintética, reconocedor, detector y aviso. Desde
entonces, cada componente nuevo se integró y se midió dentro de ese recorrido. Se descartaron la ejecución sin
aceleración como objetivo y la idea de que bastaba con elegir un modelo más grande.

## 7.4. Corpus ampliado y elección del modelo

Con 53 conversaciones no se podía elegir un modelo con confianza. La cuarta etapa amplió el corpus y buscó reducir el
costo de consultar al modelo en cada línea.

Se generaron 297 conversaciones nuevas con asistencia de un modelo de lenguaje. Incluían estafas que terminan antes
del pedido y legítimas con pedidos razonables. De ellas, 97 se sumaron a las 53 anteriores para formar un conjunto de
desarrollo de 150 conversaciones, y 200 se apartaron como reserva para la evaluación final (sección 6.3.2).

La ampliación dejó la lección de método más importante del proyecto. Se había escrito una segunda versión de la
instrucción corrigiendo los errores observados en las 53 conversaciones. Sobre ellas, con el modelo de 4 mil millones,
las falsas alarmas bajaron de 15 a 3. Sobre el corpus nuevo, el mismo modelo con esa instrucción detectó 14 de 46
estafas, contra 39 con la instrucción original (sección 8.5). El cambio se había ajustado a los casos que se habían
mirado y no se sostuvo en conversaciones nuevas. Desde entonces, la regla para decidir si un cambio se adopta se
escribió antes de ejecutar cada experimento (sección 6.3.1).

En la misma etapa se probaron otras tres ideas. La primera fue combinar detectores en lugar de elegir uno. Sin volver
a ejecutar los modelos, se tomaron las respuestas ya guardadas de las reglas de palabras clave y del modelo de 2 mil
millones de parámetros. Con ellas se calculó qué habría pasado con distintas formas de combinarlos:

- avisar cuando avisan los dos;
- avisar cuando avisa cualquiera;
- avisar cuando el segundo confirma lo que marcó el primero.

A cada forma se le probaron distintos umbrales de riesgo y la exigencia de que la alerta se repitiera en varias líneas
seguidas. Contando cada detector solo y cada combinación, fueron 517 configuraciones. Para no elegir y medir con los
mismos casos, la mejor se eligió con una mitad de las conversaciones y se midió en la otra. Con un tope de 20 % de
falsas alarmas, ninguna combinación superó al modelo solo, que detectó 15 de 23 estafas de la segunda mitad, lejos del
80 % buscado (sección 8.7).

La segunda idea fue un reranker, bge-reranker-v2-m3, que puntúa la afinidad entre dos textos. Usado como detector sin entrenamiento, comparó la
conversación con descripciones de estafas y midió el tema de la conversación, no la intención de quien llama
(sección 8.2). La tercera fue pedirle al modelo que escribiera solo el riesgo, en lugar de la respuesta completa, lo que fue unas cinco veces
más rápido en CPU, aunque con el modelo usado en esa prueba el riesgo solo no alcanzó como señal (sección 8.6).

Para no consultar al modelo en cada línea se armó un filtro previo con el mismo esquema de la etapa 2: RoBERTuito sin
modificar y una regresión logística encima. El filtro examinaba cada línea en unos 30 ms y despertaba al modelo de
lenguaje solo ante contenido sensible. Se entrenó dos veces. La primera versión aprendió a separar estafas de legítimas
con 5520 textos sintéticos cortos, cada uno leído por separado. La segunda se reentrenó para leer cada línea junto con
lo dicho antes en la llamada, pero casi no despertaba al modelo y le hizo perder la mayoría de las estafas, y se
descartó. Con el filtro se
compararon diez modelos sobre veinte conversaciones, en tres condiciones: sin filtro, con la primera versión y con la
segunda. La combinación de Gemma 4 E2B con el filtro avisó en las 10 estafas
y en ninguna de las 10 legítimas, con 144 consultas en lugar de las 376 que requería consultar en cada línea
(secciones 8.3 y 8.4). Sin el filtro, el mismo modelo dio una falsa alarma.

La etapa dejó elegido Gemma 4 E2B y adoptado el filtro previo, que se retiró en la etapa 6. Se descartaron la
instrucción corregida, la combinación de detectores y los modelos de afinidad. La reserva se mantuvo sin mirar, y la
idea de reducir la salida volvió en las etapas 6 y 7.

## 7.5. Voz humana y demostración

La quinta etapa llevó el recorrido a voz de personas y a una llamada en vivo. El reconocedor elegido hasta entonces,
Zipformer, transcribe mientras la persona habla y había funcionado con voz sintética. Con voz humana partió palabras y
confundió términos importantes para la detección, por lo que se retiró.

Lo reemplazó Parakeet, que transcribe por fragmentos. Se compararon dos formas de cerrar cada fragmento: con el
detector de actividad de voz Silero, o con un umbral de energía y Silero solo como filtro de lo que no es voz. La
segunda partió menos las frases, 127 fragmentos contra 205, y dio un error por palabra menor, 25,6 % contra 32,8 %
(sección 8.1). La comparación se hizo con nueve llamadas guionadas, cuatro guiones y dos voces, de modo que orienta la
elección sin estimar el rendimiento general.

Para la demostración se capturó por separado el micrófono de la persona que atiende y el audio de la otra parte en
una videollamada, de modo que cada voz llegara por su propio canal sin necesidad de separar hablantes. En las nueve
llamadas guionadas, el recorrido funcionó desde el audio hasta el aviso. Cada consulta al modelo tardó 3,74 s de
mediana en la computadora de la demostración.

Más adelante se probó usar Gemma 4 E2B también como reconocedor, para ahorrar un componente. Con audio sintético
transcribió peor que Parakeet, con un error por palabra de 8,5 % contra 4,9 %, perdió cifras dictadas y tardó 2,7 s por
turno en CPU contra 0,18 s (sección 8.1). La posibilidad de que el modelo escuche el audio directamente no se midió y
queda como mejora futura (capítulo 11).

La etapa dejó a Parakeet, con corte por energía y filtro Silero, como reconocedor del sistema, y la captura por canal
como entrada de la demostración. Mostró también que lo medido con voz sintética no anticipa el comportamiento con voz
humana, observación que se repitió en la etapa 8 con las llamadas reales.

## 7.6. Revisión crítica y configuración final

La sexta etapa comprobó si la configuración elegida con veinte conversaciones se sostenía en todo el conjunto de
desarrollo. No se sostuvo. Sobre las 150 conversaciones, en una primera corrida, Gemma 4 E2B con el filtro previo basado en RoBERTuito detectó 51 de 75 estafas y
avisó en 13 de 75 legítimas, lejos de la referencia del capítulo 2. Además, no avisó en ninguna de las 11 estafas que
terminaban sin un pedido explícito. La revisión que siguió cuestionó varias decisiones que se daban por buenas.

**Ruido y ajustes de la instrucción.** Repetir la misma configuración movió uno o dos casos, y desde entonces una
diferencia de ese tamaño se trató como ruido (sección 8.9). Tres versiones nuevas de la instrucción casi no cambiaron
el resultado. Al analizar catorce condiciones en conjunto, la conversación explicó el 82 % de la variación y la
condición, el 2 % (sección 8.5). Seguir ajustando la redacción no prometía mejoras.

**El filtro previo basado en RoBERTuito.** Al revisar una por una las falsas alarmas que el filtro evitaba, se vio que siete desaparecían
porque el filtro no despertaba al modelo ante una línea sensible. No se trataba de un filtrado correcto, sino de un
punto ciego. El filtro se había entrenado para distinguir estafas de legítimas, cuando lo que hacía falta era dejar
pasar todo lo sensible, también en las legítimas. La pista que el filtro le agregaba al modelo, además, le hacía perder
estafas (sección 8.4). El filtro se retiró.

**El puntaje.** Se probó leer la probabilidad que el modelo asigna a la respuesta afirmativa, es decir, al primer
token de su respuesta, en lugar del número que escribe, para obtener un puntaje continuo. Detectó 26 de 46 estafas contra 29 del riesgo escrito, y no se
adoptó (sección 8.6). El modelo, además, escribía casi siempre los mismos pocos valores, sobre todo 0,3. Para que esa
probabilidad sirva como puntaje habría que ajustar el modelo a la tarea con ajuste fino, que queda como mejora futura
(capítulo 11).

**El alcance.** En desarrollo, la mayoría de las falsas alarmas caía en llamadas iniciadas por la propia persona, en
las que es habitual que le pidan datos para identificarla. El detector pasó a activarse solo en llamadas entrantes de
números no agendados, como los productos comparables (sección 3.9). Para ese alcance se escribieron legítimas
entrantes nuevas, 94 para desarrollo y 56 para la evaluación final (sección 6.3.2).

**La salida y la consulta.** El modelo responde con un objeto JSON. Sus campos se ordenaron para que el riesgo fuera
el primero, y la generación se corta apenas el modelo escribe ese número: ya no escribe el motivo ni la evidencia en
cada consulta. En el 93,4 % de las líneas el riesgo no cambió, y la mediana por consulta bajó de 406 a 286 ms. El
motivo pasó a pedirse en una segunda consulta, solo cuando hay aviso (sección 8.6). Más adelante, en el teléfono, el
comienzo del JSON se escribió de antemano para que el modelo generara solo el número (etapa 7). La consulta, que se
hacía en cada línea, pasó a hacerse al cerrar cada turno de quien llama (sección 8.7).

**La pregunta de la instrucción.** El cambio con más efecto fue preguntar por la intención de quien llama en lugar de
preguntar si hubo un pedido peligroso. Dentro del alcance, el prompt de intención detectó 36 de 46 estafas contra 28
del anterior, y avisó en 27 de 94 legítimas contra 42. El aviso empezó a llegar antes del pedido y aparecieron las
estafas que terminan sin pedir nada, que un detector de pedidos no puede reconocer (sección 8.5). Un campo adicional
para marcar el pedido crítico bajó las falsas alarmas de 27 a 18, pero hizo llegar tarde cuatro avisos y no se adoptó.

**La revisión de producto.** Por último, se escribió en qué situaciones le sirve un aviso a la persona, se revisaron
una por una las legítimas de desarrollo con ese criterio y se compararon tres variantes del prompt de intención.
Ninguna superó la regla escrita antes de la corrida, que conservaba la variante vigente. Aun así se adoptó una de ellas,
la que incorpora los consejos que difunden bancos y organismos, después de ver que en desarrollo detectaba lo mismo:
41 de 46 estafas, 28 de 36 a tiempo. Es la única decisión sobre el detector tomada por fuera de la regla, y se trata
como amenaza a la validez en el capítulo 9.

Al terminar la etapa, la configuración quedó fijada antes de consultar la reserva: Gemma 4 E2B sin filtro previo, el
prompt de intención con los consejos oficiales, la salida cortada después del riesgo, la consulta al cierre de cada
turno de quien llama y un aviso por llamada cuando el riesgo alcanza 0,3. Se mantuvieron el modelo, el reconocedor y
la reserva sin mirar. El rediseño del filtro como compuerta de lo sensible y el ajuste fino del modelo quedan como
mejoras futuras (capítulo 11).

## 7.7. Mediciones en teléfonos

La séptima etapa midió si el detector cabía en un teléfono y respondía a tiempo. Se ejecutó en paralelo con la
revisión de la configuración, siguió después de la evaluación final, y sus resultados influyeron en ella.

La primera medición se hizo en un teléfono de gama media, un Samsung Galaxy A56, con la configuración vigente en ese
momento, que incluía el filtro previo basado en RoBERTuito, y sin aceleración gráfica. Con la respuesta completa del modelo, cada actualización tardó 7,85 s de mediana, demasiado
para una conversación. Esa medición motivó el corte de la salida descrito en la etapa 6. Con la configuración ya
recortada, la mediana bajó a 3,60 s por consulta, todavía por encima del criterio de prefactibilidad. Mostrar el aviso
sin esperar el motivo, que tardaba unos 11 s, adelantó el primer aviso de 13,8 a 3,7 s. Otros ajustes del motor, como
la cantidad de hilos o el tamaño de lote, aceleraban la consulta, pero cambiaban el riesgo en algunas líneas. Desde
entonces, el motor y sus parámetros se trataron como parte de la configuración (sección 8.9).

La referencia pasó luego a un teléfono de gama alta, un iPhone 15 Pro Max, con aceleración por Metal. La configuración
final, con Gemma 4 E2B, respondió en 0,79 s de mediana por línea, con un percentil 95 de 1,03 s. Con el reconocedor ejecutándose al mismo
tiempo, la latencia del detector no empeoró y la memoria que el sistema le cuenta a la aplicación llegó
a 1,39 GiB con los dos componentes. En esa pasada, sin cable, también se observó la batería, aunque esa observación no
alcanza para estimar el consumo (sección 8.8). Por último, ya después de la evaluación final, se
probó escribir de antemano el comienzo de la respuesta para que el modelo genere solo el número del riesgo. La demora
por línea bajó a 0,54 s en el iPhone, contra 0,93–0,98 s con la respuesta cortada en el mismo estado térmico, y en las 150 conversaciones de desarrollo, ejecutadas en una computadora, los
avisos aparecieron en las mismas líneas (sección 8.6).

Cuando el modelo pasó a ser Gemma 4 E4B (etapa 8), se repitió en el iPhone la pasada con el reconocedor, generando solo
el número. Con las opciones por defecto del motor, la aplicación se cerró a los tres minutos de audio, después de 20 de
las 83 consultas: el motor no pudo reservar memoria, aunque el sistema todavía le dejaba margen. En una computadora,
con el mismo motor y el mismo modelo, la aplicación no se cayó, pero se vio el mecanismo. Al empezar cada
conversación, el motor guardaba en memoria la anterior entera, y además acumulaba copias del estado del contexto para
poder retroceder. Este uso no necesita ninguna de las dos cosas en esa cantidad. Sin esa caché y con un máximo de ocho
copias, el riesgo no cambió en ninguna línea, la memoria del proceso creció menos de un tercio de lo que crecía con las opciones por defecto, y en el teléfono E4B
completó la pasada con el reconocedor a tiempo real. El costo quedó al empezar cada conversación, donde el modelo
vuelve a procesar la instrucción completa (secciones 8.8 y 9.5).

La etapa dejó a la gama alta como hardware de referencia y descartó los ajustes del motor que cambiaban el riesgo. El
modelo y la instrucción no cambiaron por estas mediciones: lo que se aceleró fue la forma de consultarlos. También
mostró que una prueba en la computadora no alcanza para saber si un modelo entra en el teléfono, y que las opciones del
motor que reservan memoria son parte de la configuración. Quedó sin medir el recorrido
completo en un teléfono, con la transcripción del reconocedor como entrada del detector y el audio de una llamada. En
el iPhone, ambos componentes se ejecutaron a la vez, pero el detector leyó la transcripción de referencia.

## 7.8. Evaluación final y exploración posterior

La última etapa midió una sola vez la configuración fijada sobre conversaciones que no habían intervenido en ninguna
elección, y la contrastó con transcripciones de llamadas reales.

Antes de ejecutarla se incorporaron dos conjuntos externos traducidos al español: estafas reales de Corea y llamadas
legítimas de centros de atención de Estados Unidos (sección 6.3.3). La evaluación corrió con el código y la
configuración fijados de antemano, sobre la reserva y sobre los dos conjuntos externos. En los mismos casos se
ejecutaron dos comparadores: las reglas de palabras clave y la instrucción anterior, que pregunta por el pedido.

En la reserva, el detector con Gemma 4 E2B avisó en 73 de 100 estafas y llegó a tiempo en 53 de las 80 que tenían un
pedido. Avisó en
15 de 56 legítimas. En las estafas reales avisó en todos los casos, y en las legítimas reales avisó en 21 de 33. Las
conversaciones generadas habían subestimado cuánto se equivoca el detector con llamadas legítimas. Los resultados
completos y su discusión están en el capítulo 9.

Después de la evaluación se probaron trece candidatos sobre los conjuntos reales, entre instrucciones nuevas y
políticas de aviso, con la regla escrita antes de cada corrida. Ninguno redujo las falsas alarmas reales sin perder
estafas: cambiar la instrucción modificó cuánto avisa el detector, no a quién. Más tarde se probaron otras dos variantes de la
instrucción, pensadas para los pedidos de código y de clave que el detector dejaba pasar, y tampoco pasaron la regla
escrita antes de correr. La misma configuración, ejecutada con las
conversaciones en otro orden, cambió el riesgo en el 8 % de las consultas y movió hasta seis casos de una cifra.
También se probó sumar al modelo una regla que solo observa si quien llama pide dictar un código, transferir o
instalar algo. Esa regla subió los avisos a tiempo de 53 a 63 de 80 sin sumar falsas alarmas, pero se escribió después
de leer los fallos de la reserva. Ninguna de estas pruebas cambió la configuración ni reemplaza a la evaluación final.

> **Estado: propuesta sin discutir.** La regla de pedido crítico y la lectura de los fallos de la evaluación final no
> se discutieron en equipo.

Después de la evaluación se comparó también el detector con un modelo de lenguaje remoto, mucho más grande, sobre
conversaciones de desarrollo. La comparación sirve como referencia de cuánto se resigna al ejecutar en el teléfono y
no forma parte del sistema. El resultado está en la sección 8.10.

Por último, se corrió la evaluación final completa con Gemma 4 E4B, el modelo siguiente de la misma familia, con el
resto de la configuración sin cambios. La regla para adoptarlo se escribió antes de correr y pedía sumar al menos cinco avisos a
tiempo en los pedidos de código y de clave, sin perder tres o más estafas avisadas
ni sumar más de dos falsas alarmas en ningún grupo de legítimas. E4B la cumplió: en la reserva
avisó en 88 de 100 estafas y llegó a tiempo en 71 de 80, con 14 falsas alarmas en 56 legítimas, y en las legítimas
reales avisó en 17 de 33. El equipo lo adoptó como modelo del sistema, sabiendo que se eligió después de mirar la
reserva y con la medición en el teléfono todavía pendiente (sección 9.1). Esa medición se hizo después y se cuenta en
la etapa 7.

La configuración del sistema final es la evaluada, con tres cambios posteriores: el modelo pasó a ser E4B y, en el
teléfono, el modelo genera solo el número del riesgo y el motor corre sin la caché de prompts y con menos copias del
contexto (etapa 7).

## 7.9. Cómo evolucionó la configuración

La Tabla 7.1 resume, por componente, la primera versión que funcionó, la versión final y el motivo del cambio.

**Tabla 7.1**

*Evolución de la configuración, por componente*

| Componente | Primera versión | Versión final | Por qué cambió |
|---|---|---|---|
| Familia de detector | Clasificador de texto, con una cascada hacia un modelo pequeño | Un modelo de lenguaje que lee toda la conversación disponible | La cascada empeoró al clasificador solo: la evidencia está en la dirección de la conversación (etapa 2) |
| Modelo | Qwen 3.5, en tres tamaños | Gemma 4 E4B | Gemma 4 E2B fue el mejor de diez modelos (etapas 3 y 4). Con la configuración final, E4B detectó más estafas; también avisó en menos legítimas, aunque esa diferencia no es concluyente (etapa 8) |
| Filtro previo | RoBERTuito con una regresión logística, que despierta al modelo | Sin filtro | Las falsas alarmas que evitaba eran un punto ciego (etapa 6) |
| Pregunta de la instrucción | ¿Hay un pedido peligroso? | ¿Cuál es la intención de quien llama?, con el alcance y los consejos oficiales | El detector de pedidos avisa en el pedido y no reconoce las estafas sin pedido (etapa 6) |
| Salida del modelo | Riesgo, alerta, motivo y evidencia en cada consulta | Solo el riesgo; el motivo, en otra consulta y solo al avisar | La respuesta completa no entraba en el tiempo disponible en el teléfono (etapas 6 y 7) |
| Momento de la consulta | En cada línea | Al cerrar cada turno de quien llama | Menos consultas, sin perder avisos (etapa 6) |
| Regla de aviso | La primera respuesta que marca alerta | Un solo aviso, la primera vez que el riesgo alcanza el umbral | Al cortar la salida, el campo de alerta dejó de generarse (etapa 6) |
| Alcance | Cualquier llamada | Entrantes de números no agendados | Las llamadas iniciadas por la persona concentraban las falsas alarmas (etapa 6) |
| Reconocimiento de voz | Zipformer, que transcribe mientras se habla | Parakeet por fragmentos, con corte por energía y filtro Silero | El primero falló con voz humana (etapa 5) |
| Entrada de audio | Reproducción de audio grabado | Reproducción para medir; captura por canal sobre una videollamada para la demostración | Hacía falta una llamada en vivo con las dos voces separadas (etapa 5) |
| Hardware de referencia | Teléfono de gama media | Teléfono de gama alta | En la gama media la demora quedó fuera del criterio (etapa 7) |

Desde la primera etapa se mantuvieron el procesamiento local, el detector que solo recibe lo dicho hasta cada momento,
el aviso único por llamada, las reglas de palabras clave como referencia y la reproducción de conversaciones como base
para medir.

## 7.10. Riesgos principales

La Tabla 7.2 reúne los riesgos que más incidieron en el trabajo, la respuesta que se les dio y su desenlace.

**Tabla 7.2**

*Riesgos principales y su desenlace*

| Riesgo | Respuesta | Desenlace |
|---|---|---|
| Que un corpus generado no represente las llamadas reales | Legítimas difíciles en el corpus y dos conjuntos externos reales en la evaluación final | Ocurrió. Las legítimas generadas resultaron más fáciles que las reales. Es el límite principal del trabajo (capítulo 9) |
| Que las falsas alarmas vuelvan inútil el aviso | Acotar el alcance, revisar las legítimas una por una y probar otras instrucciones | Ocurrió en las legítimas reales y no se corrigió cambiando la instrucción. Condiciona cómo puede presentarse el aviso |
| Ajustar el sistema a los datos con que se lo evalúa | Una sola pasada oficial sobre la reserva y reglas de decisión escritas antes de cada corrida | Controlado en la reserva para la configuración congelada. El modelo adoptado, E4B, se eligió con la reserva ya consultada (sección 9.9). En desarrollo ocurrió con la instrucción corregida (etapa 4), y de ahí salió la práctica |
| Que el modelo sea demasiado pesado para un teléfono | Cortar la salida, consultar por turno, generar solo el número y medir en dos teléfonos | Ocurrió en la gama media. En la gama alta, E2B cumple el criterio con margen. E4B, el modelo adoptado, entra junto con el reconocedor solo con opciones del motor que limitan la memoria, y tarda más al empezar cada conversación (sección 9.5). Falta medir el recorrido completo |
| Que el reconocimiento falle con voz humana | Medir con voces y ruido reales, y revisar los términos críticos además del error global | Ocurrió con el primer reconocedor, que se reemplazó. El efecto del reconocedor sobre la detección no se midió |
| Que las marcas de referencia tengan errores | Marcas de pedido y cumplimiento escritas con cada conversación, y una comparación con fichas de lectura humanas en desarrollo | Las marcas del test son las del generador, sin revisión humana independiente. Se trata como amenaza a la validez en el capítulo 9 |
| Que una mejora aparente sea ruido | Repetir cada candidata y tratar como ruido una diferencia de dos casos en la misma sesión | Controlado desde la etapa 6. Varias comparaciones anteriores estaban dentro de ese margen. Entre sesiones distintas, la misma configuración movió hasta seis casos (sección 9.7) |

---

# Capítulo 8. Comparaciones

Cada componente del sistema descrito en el capítulo 4 se eligió frente a otras opciones. Este capítulo presenta esas
comparaciones ordenadas por componente: el reconocimiento de voz, el tipo de detector, el modelo, el filtro previo,
la instrucción, el formato de la respuesta, el momento de la consulta y el umbral, el hardware, la variabilidad de
las mediciones y un modelo remoto como referencia. Cada sección plantea la pregunta, describe cómo se comparó, presenta
el resultado y dice qué se adoptó. El orden en que se hicieron estas pruebas está en el capítulo 7. La evaluación de
la configuración final sobre la reserva y los conjuntos reales está en el capítulo 9.

Todas las cifras de detección de este capítulo provienen de conversaciones de desarrollo, es decir, de casos que se
usaron para elegir. El conjunto de desarrollo creció a lo largo del trabajo y las comparaciones se hicieron sobre tres
vistas:

- **53 conversaciones cortas**, 29 estafas y 24 legítimas, escritas al comienzo del trabajo;
- **150 conversaciones**, que suman a las anteriores 97 del corpus ampliado (46 estafas y 51 legítimas), con 75 de
  cada clase;
- **140 conversaciones dentro del alcance**: las 46 estafas del corpus ampliado, todas entrantes, y 94 legítimas
  entrantes de números no agendados escritas para ese alcance (sección 6.3.2). De esas estafas, 36 tienen un pedido
  observable.

Como la configuración se eligió mirando estos casos, las cifras de desarrollo son optimistas respecto de las de la
reserva. Además, las marcas de referencia no tienen revisión humana completa (sección 6.3.4). Por esas dos razones,
las cifras de este capítulo sirven para comparar alternativas entre sí sobre los mismos casos y no para estimar cómo
rendiría el sistema en llamadas nuevas. Salvo que se indique otra cosa, una diferencia de uno o dos casos entre dos
condiciones corridas en la misma sesión está dentro de lo que cambia al repetir la misma corrida (sección 8.9).
Entre sesiones distintas, la misma configuración movió hasta seis casos (sección 9.7).

## 8.1. Reconocimiento de voz

**Pregunta.** ¿Qué reconocedor transcribe mejor la voz humana en español rioplatense, sin conexión y al ritmo de la
conversación, y cómo conviene cortar el audio en fragmentos?

**Del reconocedor continuo al reconocedor por fragmentos.** El primer reconocedor, Zipformer, transcribe palabra por
palabra mientras la persona habla. Con voz sintética su error por palabra fue de entre 4 % y 5 %, parecido al de
Parakeet TDT 0.6B v3. Con voz humana, en cambio, partió palabras por la mitad, cambió términos («la alerta» por «la alergia»)
y dejó fragmentos vacíos. Esa primera comparación con voz humana se hizo leyendo las transcripciones de cuatro llamadas
de prueba, sin texto de referencia. En las mismas llamadas, Parakeet produjo frases enteras y legibles. Su costo es
mayor: ocupó entre 1,0 y 1,2 GB de memoria en la computadora, contra unos 475 MB de Zipformer, y su bloque de proceso
más lento tardó unos 450 ms, contra 80 ms. Whisper, probado en las mismas condiciones, agregó frases inexistentes
durante los silencios y solo entregaba texto al cerrar cada frase, con demoras de 4 a 10 s. La voz sintética no
permitió distinguir a los tres reconocedores, y por eso la elección se hizo con voz humana.

**Cómo cortar los fragmentos.** Con Parakeet se compararon dos formas de cerrar cada fragmento sobre el mismo audio:
nueve llamadas guionadas con dos voces, 18 canales y 129 frases de referencia. En la opción A, el detector de
actividad de voz Silero decide dónde termina cada frase. En la opción B, la frase se cierra cuando la energía de la
señal queda baja durante 0,8 s, y Silero solo descarta los fragmentos sin voz (sección 5.2). El orden de importancia
de los criterios se fijó antes de medir. La Tabla 8.1 presenta los resultados.

**Tabla 8.1**

*Parakeet con dos formas de cortar los fragmentos, sobre nueve llamadas guionadas con voz humana*

| Criterio | A: corte por Silero | B: corte por energía y Silero como filtro |
|---|---:|---:|
| Frases con las mismas etiquetas de riesgo que el guion | 120/129 | 121/129 |
| Error por palabra / por carácter | 32,8 % / 20,0 % | 25,6 % / 15,5 % |
| Términos críticos reconocidos | 76,4 % | 70,9 % |
| Nombres de bancos y aplicaciones reconocidos | 50,0 % | 58,3 % |
| Fragmentos producidos para 129 frases | 205 | 127 |
| Frases con palabras en otro idioma | 25 | 4 |
| Demora de la frase final: mediana (p95) | 0,26 s (0,52 s) | 1,01 s (1,10 s) |

La opción B partió menos las frases y tuvo menos error global, y casi eliminó las palabras en inglés o portugués que
Parakeet escribe cuando recibe un fragmento de ruido o de respiración. A cambio, entregó la frase final unos 0,75 s
más tarde, porque espera la pausa completa. La opción A reconoció más términos críticos. El error por palabra se midió
contra el guion, y las personas cambiaron algunas palabras al hablar, así que sirve para comparar A con B y no como
valor absoluto. Con nueve llamadas, cuatro guiones y dos voces, el resultado orienta la elección sin estimar el
rendimiento general.

**Un solo modelo para escuchar y detectar.** Gemma 4 E2B acepta audio, por lo que se probó si podía reemplazar a
Parakeet y ahorrar un componente en el teléfono. Se compararon los dos sobre el mismo audio sintético: 155 turnos de
seis conversaciones de desarrollo con cifras dictadas, en una computadora y sin aceleración gráfica, con la misma
segmentación para ambos. También se simuló una línea telefónica, bajando el audio a 8 kHz. La Tabla 8.2 resume la
comparación.

**Tabla 8.2**

*Parakeet y Gemma 4 E2B como reconocedores, sobre el mismo audio sintético*

| Medida | Parakeet, 16 kHz | Gemma 4 E2B, 16 kHz | Parakeet, 8 kHz | Gemma 4 E2B, 8 kHz |
|---|---:|---:|---:|---:|
| Error por palabra | 4,9 % | 8,5 % | 6,6 % | 9,1 % |
| Turnos sin error | 114/155 | 99/155 | 107/155 | 91/155 |
| Cifras dictadas transcriptas completas | 13/13 | 12/13 | 13/13 | 11/13 |
| Demora por turno, mediana | 0,18 s | 2,69 s | 0,19 s | 3,02 s |

Gemma transcribió peor que Parakeet, y la diferencia no se debió al azar: comparando turno por turno, tuvo más errores
en 45 turnos y menos en 23. Los errores que más importan para la detección fueron las cifras: «es 6047» se transcribió
«es 2047» y, con audio de 8 kHz, «termina en 6174» se convirtió en «Hermigua, 174». También fue quince veces más lento.
Con la GPU de la computadora, Gemma bajó a unos 0,5 s por turno sin mejorar su error, y siguió siendo tres veces más
lento que Parakeet sin GPU.

**Qué se adoptó.** Parakeet, con corte por energía y Silero como filtro. Que el modelo de lenguaje escuche el audio
directamente, sin transcripción intermedia, es otra arquitectura y no se midió (capítulo 11).

## 8.2. Familias de detector

**Pregunta.** ¿Qué tipo de detector distingue mejor una estafa de una llamada legítima parecida a medida que avanza la
conversación?

**Cómo se comparó.** Se probaron cinco familias: reglas de palabras clave, clasificadores de texto (un clasificador
lineal sobre pesos TF-IDF y el codificador RoBERTuito con un clasificador encima), una cascada que deriva los casos
dudosos del codificador a un modelo de lenguaje pequeño, modelos que puntúan la afinidad entre la conversación y una
descripción de estafa (*rerankers* e inferencia de lenguaje natural, NLI) sin entrenamiento, y un modelo de lenguaje
que lee toda la conversación disponible. Las familias no se compararon todas sobre los mismos casos, porque el corpus
creció durante el trabajo. La Tabla 8.3 indica el conjunto de cada prueba.

**Tabla 8.3**

*Familias de detector comparadas, con el conjunto y el resultado de cada prueba*

| Familia | Conjunto | Resultado | Decisión |
|---|---|---|---|
| Reglas de palabras clave | 53 cortas; 150 de desarrollo | 23/29 estafas y 14/24 falsas alarmas; 65/75 y 51/75. Responde en 18 ms (p95) | Referencia de comparación |
| Clasificador lineal sobre TF-IDF | 16 estafas y 10 legítimas del laboratorio | 13/16 estafas y 1/10 falsas alarmas, con reglas ajustadas durante 25 pasadas sobre los mismos casos | Descartado: el resultado no se puede separar del ajuste |
| Codificador RoBERTuito y cascada hacia Llama 3.2 1B | Las mismas 26 conversaciones | Codificador solo: 12/16 estafas y 5/10 falsas alarmas. Cascada: 7/16 y 5/10; el modelo pequeño tardó unos 3,9 s por turno | Descartados |
| Afinidad sin entrenamiento: NLI (mDeBERTa) | 6 frases de control | Ninguna formulación de la hipótesis superó 4 aciertos de 6. Confundió la mención de un código con su pedido | Descartado antes de medir sobre conversaciones |
| Afinidad sin entrenamiento: bge-reranker-v2-m3 | 77 conversaciones de desarrollo | En el conjunto de informe, 4/10 estafas y 1/10 falsas alarmas, contra 8/10 y 1/10 de Qwen 3.5 2B. Unos 4,6 s por línea en CPU | Descartado |
| Modelo de lenguaje sobre toda la conversación | Las vistas de las secciones 8.3 a 8.7 | Ver sección 8.3 | **Adoptado** |

**Resultado.** Las reglas encontraron casi todas las estafas, pero avisaron en la mayoría de las legítimas, porque
reaccionan ante una palabra suelta y no distinguen la mención de un código del pedido de dictarlo. Su costo es
despreciable, y por eso se conservaron como referencia simple hasta la evaluación final.

En la cascada, el umbral del codificador derivaba al modelo pequeño los puntajes intermedios. El modelo reemplazaba el
puntaje del codificador, pero respondió «riesgo 0» en casi todos los casos y la cascada detectó menos estafas que el
codificador solo. El modelo pequeño solo recibía los fragmentos dudosos y no la conversación completa, así que no podía
ver hacia dónde se dirigía quien llama.

Los modelos de afinidad midieron el tema de la conversación y no la intención de quien llama. En frases de control
aisladas, el *reranker* bge separó los pedidos de las menciones. En conversaciones, el puntaje en la línea del pedido
tuvo una mediana de 0,003, y las legítimas con puntaje más alto fueron justamente las que advierten «no le pase el
código a nadie». Reconoció qué tipo de pedido aparecía, pero no si se lo estaba haciendo. El criterio de descarte se
había escrito antes de correr: si el mejor de estos modelos no ordenaba bien las conversaciones de selección, la familia
se descartaba como detector, como filtro y como verificador. Esa condición se cumplió.

**Qué se adoptó.** Un modelo de lenguaje que lee toda la transcripción disponible cada vez que quien llama cierra un
turno. Las secciones siguientes comparan cuál, con qué instrucción y con qué salida.

## 8.3. Tamaño y elección del modelo

**Pregunta.** ¿Desde qué tamaño un modelo de lenguaje distingue el pedido riesgoso de la simple sospecha? ¿Qué modelo
abierto conviene usar?

**Tamaño dentro de una misma familia.** Se compararon cuatro tamaños de Qwen 3.5, de 0,8 a 9 mil millones de
parámetros, con la misma instrucción original. La comparación se hizo primero en las 53 conversaciones cortas y
después en las 97 del corpus ampliado. Las corridas se hicieron en computadoras distintas y con cuantizaciones
distintas, de modo que la Figura 8.1 compara las decisiones de aviso y no los tiempos. Entre máquinas, esas decisiones
coincidieron en 51 o 52 de 53 conversaciones (sección 8.9).

**Figura 8.1**

*Estafas avisadas y falsas alarmas de Qwen 3.5 según el tamaño del modelo, con la instrucción original*

![](figuras/fig-8-1-escalera-qwen.png)

*Nota.* El modelo de 9 mil millones de parámetros solo se corrió sobre el corpus ampliado. Sobre cada barra, los casos sobre el total.

El tamaño no ordenó la calidad. En las conversaciones cortas, el modelo de 0,8 mil millones avisó en 26 de 29 estafas,
pero en parte porque atribuía pedidos que nadie había hecho. El de 4 mil millones avisó en todas, con falsas alarmas
en 15 de 24 legítimas, porque avisaba ante cualquier sospecha. El de 2 mil millones tuvo la menor tasa de falsas
alarmas, y en 19 de sus 22 avisos se apoyó en la razón correcta. Detectó, en cambio, menos
estafas y avisó más tarde. En el corpus ampliado se repitió el patrón: el modelo más chico avisó en casi todas las
legítimas, y el de 9 mil millones no superó al de 4 mil millones.

Sin aceleración gráfica, ninguno respondió a tiempo. Con dos hilos de CPU, el percentil 95 por línea fue de 7,3 s con
el modelo de 0,8 mil millones y de 13,0 s con el de 2 mil millones. Con GPU, las medianas fueron de 0,28 s, 0,52 s y
0,90 s para los modelos de 0,8, 2 y 4 mil millones.

**Elección entre familias.** Para elegir el modelo se compararon diez modelos abiertos de las familias Gemma, Gemma 3,
Gemma 3n, Gemma 4 y Qwen 3.5, desde 270 millones de parámetros. Se usaron veinte conversaciones del corpus ampliado,
diez estafas y diez legítimas, separadas de las que se habían usado para ajustar el filtro previo. Cada modelo se
corrió en tres condiciones: consultado en todas las líneas y detrás de dos versiones del filtro previo (sección 8.4).
La Tabla 8.4 muestra los modelos que avisaron en al menos ocho estafas en alguna condición, con la primera versión
del filtro. La segunda versión casi no despertaba al modelo y perdió estafas con todos ellos: entre los diez, avisaron en 23 de 100.

**Tabla 8.4**

*Comparación de diez modelos sobre veinte conversaciones de desarrollo: estafas avisadas y falsas alarmas*

| Modelo | Consultado en todas las líneas | Con el filtro previo |
|---|---:|---:|
| **Gemma 4 E2B** | 10/10 · 1/10 | **10/10 · 0/10** |
| Gemma 4 E4B | 10/10 · 1/10 | 10/10 · 1/10 |
| Qwen 3.5, 4 mil millones | 10/10 · 2/10 | 10/10 · 2/10 |
| Qwen 3.5, 2 mil millones | 8/10 · 1/10 | 5/10 · 1/10 |
| Gemma 3n E2B | 10/10 · 7/10 | 10/10 · 4/10 |
| Gemma 3n E4B | 10/10 · 7/10 | 10/10 · 5/10 |
| Gemma 3, 4 mil millones | 10/10 · 7/10 | 10/10 · 5/10 |
| Gemma 3, mil millones | 10/10 · 10/10 | 10/10 · 5/10 |
| Gemma, 2 mil millones | 10/10 · 10/10 | 0/10 · 0/10 |
| Los diez modelos | 90/100 · 48/100 | 82/100 · 27/100 |

Las dos variantes de Gemma 4 fueron las únicas que avisaron en todas las estafas con a lo sumo una falsa alarma. Entre
ellas, E4B no detectó más que E2B y fue mucho más lenta en la computadora de la demostración: entre 15,8 y 46,3 s por
consulta. Ese empate no anticipa cómo se comporta E4B en la configuración final, por tres diferencias. La comparación
usó la primera instrucción, que pregunta por el pedido, sin los roles de los interlocutores y con la respuesta completa
en cada línea. Se hizo sobre veinte conversaciones del corpus de entonces, donde los dos modelos ya avisaban en todas
las estafas. Y se corrió en computadoras: la detección, en una con GPU, y la demora, en la Mac de la demostración, no
en un teléfono. Con la configuración final y los conjuntos completos, E4B detectó más estafas que E2B y avisó en menos
legítimas, aunque esta última diferencia no es concluyente (sección 9.2). Los modelos de las familias anteriores avisaron en todas las estafas, pero también en la mayoría de las
legítimas. Con veinte casos, el intervalo de Wilson (1927) al 95 % para las falsas alarmas de Gemma 4 E2B va de 0 a
28 %. Además, esos veinte casos sirvieron para elegir entre diez modelos, de modo que el resultado es optimista.

**Qué se adoptó.** Gemma 4 E2B. La ventaja que mostró en veinte conversaciones no se sostuvo con la misma magnitud en
las 150 de desarrollo (sección 8.4), pero ningún otro modelo había quedado cerca, salvo E4B, que no detectó más y era
mucho más lento. Después de
la evaluación final, el modelo se cambió a Gemma 4 E4B (sección 9.1). En el teléfono, E4B tarda más que E2B y necesita
opciones del motor que limitan la memoria para ejecutarse junto con el reconocedor (sección 8.8). La sección 9.5
compara los dos modelos en detección, demora, memoria y requisitos.

## 8.4. Filtro previo

**Pregunta.** ¿Un clasificador liviano que despierta al modelo solo ante contenido sensible reduce las consultas y las
falsas alarmas sin perder estafas?

**Cómo se comparó.** El filtro previo usa el codificador RoBERTuito y una regresión logística que puntúan cada línea.
Si el puntaje supera 0,5, el modelo de lenguaje se consulta desde esa línea en adelante. En la primera versión, el
filtro también le pasaba al modelo un indicio con la frase que lo había activado. Sobre las 150 conversaciones de
desarrollo, en una misma sesión y con la instrucción original, se compararon tres condiciones: el modelo solo, el
filtro con el indicio y el filtro sin el indicio. La condición del modelo solo se repitió para medir el ruido. La
Tabla 8.5 presenta los resultados.

**Tabla 8.5**

*Gemma 4 E2B con y sin filtro previo, sobre las 150 conversaciones de desarrollo*

| Condición | Estafas avisadas | Antes del pedido (de 64) | Falsas alarmas | Consultas al modelo |
|---|---:|---:|---:|---:|
| Modelo solo | 55/75 | 25 | 19/75 | 2214 |
| Modelo solo, repetición | 54/75 | 24 | 20/75 | 2225 |
| Filtro previo con indicio | 50/75 | 18 | 12/75 | 1189 |
| Filtro previo sin indicio | 54/75 | 24 | 14/75 | 1140 |

**Resultado.** El filtro redujo las consultas a la mitad. El indicio, en cambio, hizo perder estafas: 50 avisadas contra 54 del
mismo filtro sin indicio, y bajó de 24 a 18 los avisos antes del pedido: la frase que activaba el filtro no
siempre era la que importaba, y el modelo se apoyaba en ella. Sin el indicio, el filtro detectó lo mismo que el modelo
solo, dentro del ruido, y pareció evitar cinco falsas alarmas.

El análisis de esas falsas alarmas cambió la lectura. Sumando esta comparación y la misma con la cuarta versión de la
instrucción (sección 8.5), el aviso desaparecía con el filtro en siete legítimas distintas. En todas, el modelo había avisado en una línea sensible a la que el filtro le había asignado
un puntaje cercano a cero. El filtro no las evitaba por haber entendido la llamada, sino porque no dejaba pasar al
modelo una línea que sí era sensible. Lo mismo apareció en la comparación de diez modelos (Tabla 8.4): de las 24 falsas
alarmas que el filtro sacaba, 13 estaban en llamadas sin nada sensible antes del aviso, 6 caían en líneas sensibles
que el filtro no había visto y en 5 el filtro ya había despertado al modelo. La falsa alarma que Gemma 4 E2B perdió con
el filtro estaba en una llamada en la que el filtro se había activado en la primera línea, así que el modelo leyó la
conversación entera en las dos condiciones.

Para medir cuánto se escapaba, se recorrieron las llamadas completas y se contó si el modelo ya estaba despierto
cuando aparecía la primera línea sensible. Entre las conversaciones con una línea sensible marcada, lo estaba en 62 de
64 estafas, pero solo en 14 de 43 legítimas. El filtro se
había entrenado para separar estafas de legítimas, cuando lo que hacía falta era una compuerta que dejara pasar todo lo
sensible, aunque la llamada fuera legítima. Una de las dos estafas que el filtro no dejó pasar se perdió por completo:
el pedido «el DNI completo y una foto del frente» recibió un puntaje de 0,024.

**Qué se adoptó.** El detector funciona sin filtro previo y consulta al modelo en cada turno de quien llama
(sección 8.7). El ahorro de consultas era real, pero se pagaba con puntos ciegos que no se podían anticipar. Un filtro
rediseñado como compuerta de lo sensible queda como mejora futura (capítulo 11).

## 8.5. Instrucciones

**Pregunta.** ¿Qué instrucción le permite al modelo avisar antes y con menos falsas alarmas? ¿Hasta dónde vale la pena
seguir ajustándola?

**Corregir los errores vistos.** La segunda versión de la instrucción se escribió corrigiendo los errores que la
primera cometía en las 53 conversaciones cortas. Sobre esas mismas conversaciones, con Qwen 3.5 de 4 mil millones de
parámetros, las falsas alarmas bajaron de 15 a 3 de 24. Sobre las 97 del corpus ampliado, que no se habían mirado al
escribirla, el mismo modelo detectó 14 de 46 estafas, contra 39 con la instrucción original. Con el modelo de 9 mil
millones pasó de 40 a 31. La corrección se había ajustado a los casos que se habían leído. Desde entonces, la regla
para adoptar un cambio se escribió antes de cada corrida (sección 6.3.1).

**Más versiones sobre la misma pregunta.** Sobre las 150 conversaciones, y con el filtro previo sin indicio, se
probaron tres versiones más de la instrucción. La tercera le pide al modelo citar la evidencia antes de decidir; la
cuarta le dice a quién protege y cuál es el rol de cada hablante; la quinta agrega maniobras típicas de manipulación. La Tabla 8.6
muestra las más representativas.

**Tabla 8.6**

*Versiones de la instrucción sobre las 150 conversaciones de desarrollo, con el filtro previo sin indicio*

| Instrucción | Estafas avisadas | Falsas alarmas | Aviso antes / en / después del pedido |
|---|---:|---:|---:|
| Original | 54/75 | 14/75 | 24 / 25 / 4 |
| Tercera versión, con la cita de la evidencia primero | 64/75 | 35/75 | 42 / 18 / 3 |
| Tercera versión, con la cita al final | 57/75 | 18/75 | 23 / 28 / 5 |
| Cuarta versión, con los roles de los hablantes | 55/75 | 13/75 | 19 / 33 / 2 |
| Quinta versión, con maniobras de manipulación | 57/75 | 13/75 | 26 / 24 / 5 |

La tercera versión pareció detectar más, pero lo hacía porque el modelo escribía primero la cita y después decidía.
Al mover la cita al final, perdió siete estafas y la mitad de sus falsas alarmas. La cuarta versión quedó en el mismo
lugar que la original en cantidad de avisos, pero citó el pedido real en más casos (34 contra 27) y dejó de citar
como evidencia una frase de la persona protegida (1 caso contra 8). Repetida tres veces, dio el mismo resultado caso
por caso. La quinta no la superó: la regla de maniobras no detectó ninguna de las estafas sin pedido que faltaban y
confundió consejos legítimos con tácticas de manipulación.

Para saber cuánto quedaba por ganar con este tipo de cambios se analizaron juntas catorce condiciones. De la variación
entre avisar y no avisar, la conversación explicó el 82 %, la condición el 2 % y la combinación de ambas el resto. Hubo
49 estafas que todas las condiciones avisaron y 7 que ninguna avisó. Los cambios de redacción sobre la misma pregunta
ya casi no movían el resultado.

**Preguntar por la intención.** El cambio que sí movió el resultado fue cambiar la pregunta. Las versiones anteriores
preguntaban, en esencia, si quien llama había hecho un pedido peligroso. El prompt de intención pregunta hacia dónde
lleva la conversación quien llama, y aclara que la llamada es entrante y de un número no agendado. Se comparó con la
cuarta versión, que pregunta por el pedido, dentro del alcance y con la salida cortada después del riesgo
(sección 8.6). Ambos se corrieron en la misma sesión, y la comparación se repitió. La Tabla 8.7 reúne esta comparación y
las variantes que siguieron.

**Tabla 8.7**

*Prompt de pedidos, prompt de intención y sus variantes sobre las 140 conversaciones dentro del alcance*

| Instrucción | Estafas avisadas | Antes del pedido (de 36) | A tiempo (de 36) | Falsas alarmas |
|---|---:|---:|---:|---:|
| Prompt de pedidos (cuarta versión) | 28/46 | 10 | 25 | 42/94 |
| Prompt de intención | 36/46 | 17 | 25 | 27/94 |
| Prompt de intención con un campo de pedido crítico | 37/46 | 15 | 21 | 18/94 |
| Prompt de intención con la premisa del alcance reforzada | 41/46 | 20 | 29 | 24/94 |
| Prompt de intención con los consejos oficiales (final) | 41/46 | 19 | 28 | 22/94 |
| Prompt de intención con una instrucción de frenar la llamada | 42/46 | 24 | 30 | 36/94 |

Las ocho estafas que el prompt de intención ganó eran estafas sin pedido. De las diez estafas del corpus ampliado que
terminan antes de que quien llama pida algo, el prompt de pedidos avisó una y el de intención, nueve. El aviso también
se adelantó: 17 llegaron antes del pedido, contra 10. Las falsas alarmas bajaron sobre todo porque el prompt de
intención dejó de avisar cuando una entidad pedía el DNI para identificar a la persona.

Agregar un campo para marcar el pedido crítico bajó las falsas alarmas de 27 a 18, pero cuatro avisos que llegaban a
tiempo pasaron a llegar después del pedido. La regla escrita antes de la corrida rechazaba cualquier cambio que perdiera
tres o más avisos a tiempo, así que no se adoptó.

Las dos primeras filas se corrieron en la misma sesión. El campo de pedido crítico se comparó en otra, contra una base
que repitió las cifras del prompt de intención. Las tres últimas filas se compararon en una tercera sesión, con el
criterio de producto de la sección 7.6. La variante que pide frenar la llamada avisó más temprano, pero sumó falsas
alarmas. La regla escrita antes de la corrida conservaba la variante con la premisa del alcance. Se adoptó igualmente
la variante con los consejos que difunden bancos y organismos, como no dictar códigos ni claves a quien llamó, que era
la preferida antes de correr: detectó lo mismo que la base y avisó en dos legítimas menos, una diferencia dentro del
ruido. Esa elección se hizo por fuera de la regla y después de ver los resultados, sobre los mismos casos, y se trata
como amenaza a la validez en el capítulo 9.

**Qué se adoptó.** El prompt de intención con los consejos oficiales, que es la instrucción de la configuración final.
Su texto completo está en el Anexo A. Las instrucciones que se probaron después de la evaluación final, sobre los
conjuntos reales, se presentan en el capítulo 9.

## 8.6. Formato de salida

**Pregunta.** ¿Cuánto tiene que escribir el modelo en cada consulta? ¿Hay una forma más rápida de obtener un puntaje
sin cambiar las decisiones?

**Cómo se comparó.** La respuesta original era un objeto JSON con el riesgo, una alerta, el motivo y la evidencia. Como
el tiempo de una consulta crece con cada palabra que el modelo genera, se compararon cinco formas de obtener el riesgo.
La Tabla 8.8 resume qué se comparó en cada caso y qué resultó.

**Tabla 8.8**

*Formas de obtener el riesgo en cada consulta*

| Formato | Qué se comparó | Resultado | Decisión |
|---|---|---|---|
| Respuesta completa: riesgo, alerta, motivo y evidencia | Referencia | En el A56, 7,85 s por consulta de mediana (sección 8.8) | Reemplazada |
| Riesgo primero, en dos etapas: primero solo el riesgo y, si es alto, la respuesta completa | Gemma 3n E2B en CPU, sobre veinte conversaciones | 1,9 s por línea contra 10,0 s, 5,2 veces más rápido; con ese modelo, el riesgo solo no separó estafas de legítimas | Idea retomada en las dos filas siguientes |
| Probabilidad del «sí» en la primera palabra de la respuesta | La misma instrucción, sobre las 97 del corpus ampliado | 26 de 46 estafas contra 29 del riesgo escrito, con 7 falsas alarmas en ambos | Descartada |
| Respuesta cortada después del riesgo; el motivo, en otra consulta y solo al avisar | La misma instrucción y sesión, sobre las 150 de desarrollo | Mismo riesgo en el 93,4 % de las líneas y mismo aviso en las 150 conversaciones; de 406 a 286 ms por consulta en una GPU T4 | **Adoptada** |
| Comienzo de la respuesta escrito de antemano: el modelo genera solo el número | La configuración final, sobre las 150 de desarrollo y en el iPhone | Mismo aviso, en la misma línea, en las 150 conversaciones; de 14 a 6 tokens generados | **Adoptada en el teléfono** |

**El puntaje continuo.** Leer la probabilidad que el modelo asigna a la respuesta afirmativa prometía un puntaje
continuo, que permitiera elegir el umbral con más precisión que el riesgo escrito, que toma pocos valores. La
distribución resultó casi binaria: en el 79 % de las líneas la probabilidad fue de 0,01 o menos, y en el 14 %, de
0,99 o más. Con ningún umbral detectó más que el riesgo escrito con las mismas falsas alarmas. Convertir esa
probabilidad en un puntaje útil requeriría ajustar el modelo para la tarea (capítulo 11).

**La salida cortada.** Cortar la respuesta después del campo que decide redujo la consulta de 41 a 24 tokens
generados, con la alerta todavía incluida, y bajó el percentil 95 de 974 a 360 ms. La coincidencia del riesgo, 93,4 %,
apenas superó el mínimo que se había fijado (93 %), pero las diferencias se concentraron en las líneas posteriores al
primer aviso, que la configuración final no consulta. Hasta el aviso, las dos formas coincidieron en el 95,0 % de las
líneas, como dos corridas iguales. Además, la decisión de avisar quedó disponible a los 270 ms, en lugar de esperar
todo el texto. El motivo se pide en una segunda consulta y, con esta separación, se obtuvo en más avisos: 74 de 78,
contra 59 de 78 de la respuesta completa.

**Solo el número.** En el teléfono, la aplicación escribe el comienzo fijo de la respuesta, de modo que el modelo
genera solo el número del riesgo. En el iPhone, con el teléfono en el mismo estado térmico, la mediana por línea bajó
de 0,93–0,98 s a 0,54 s, y el percentil 95, de 1,02–1,10 s a 0,64 s. Sobre las 150 conversaciones de desarrollo,
ejecutadas en una computadora, el riesgo cambió en 11 a 20 de 1392 líneas, lo mismo que cambia al repetir la
configuración anterior, y ninguna conversación cambió de aviso.

**Qué se adoptó.** La respuesta cortada después del riesgo, con el motivo en una consulta aparte, y, en el teléfono,
la generación de solo el número. La evaluación final se hizo con la respuesta cortada; la generación de solo el número
no se validó sobre la reserva.

## 8.7. Cuándo consultar y con qué umbral

**Pregunta.** ¿En qué momentos de la llamada conviene consultar al modelo? ¿Desde qué riesgo conviene avisar? ¿Mejora
el aviso combinar varios detectores?

**Cuándo consultar.** El detector se consultaba al principio en cada línea, de cualquiera de los dos interlocutores.
Sobre las corridas que habían consultado todas las líneas de las 140 conversaciones dentro del alcance, se simuló
consultar solo al cerrar cada turno de quien llama. Antes de correr, se fijó que la simplificación se adoptaría si
ninguna cifra empeoraba en más de dos casos. Ninguna cifra empeoró en más de dos casos, en la corrida y en su
repetición, y las falsas alarmas bajaron entre cero y tres. La cantidad de consultas por llamada de estafa bajó de 21 a
11 de mediana. Se pierden, en cambio, los avisos que solo podrían salir de una línea de la persona protegida, como
«¿le leo el código?». La simulación supone turnos perfectos. En vivo, los turnos se arman a partir del reconocedor con
umbrales de silencio que no se calibraron con grabaciones (sección 4.3).

**Con qué umbral.** El riesgo que escribe el modelo toma pocos valores, casi siempre 0,1, 0,2, 0,3 o 0,6. Por eso el
umbral de aviso es, en la práctica, una elección entre unos pocos escalones. La Figura 8.2 muestra cómo cambian las
estafas avisadas, los avisos a tiempo y las falsas alarmas según el umbral, para el prompt de intención con la salida
cortada y consultando solo en los turnos de quien llama. Es la curva sobre la que se fijó el umbral.

**Figura 8.2**

*Estafas avisadas, avisos a tiempo y falsas alarmas según el umbral de aviso, sobre las 140 conversaciones de desarrollo dentro del alcance*

![](figuras/fig-8-2-umbral.png)

*Nota.* Los avisos a tiempo se cuentan sobre las 36 estafas con pedido; las falsas alarmas, sobre las 94 legítimas.

Con un umbral de 0,2, el detector avisa en casi todas las estafas, pero también en tres de cada cuatro legítimas. Con
0,4, las falsas alarmas bajan a menos de una de cada diez, pero el detector deja de avisar en dos de cada tres estafas.
El umbral de 0,3 es el único escalón intermedio. Con el mismo prompt consultado en todas las líneas, 31 de los 36
avisos en estafas y 25 de las 27 falsas alarmas salieron de un riesgo de exactamente 0,3. Esto tiene una consecuencia práctica: cualquier variación que haga
que el modelo escriba 0,2 en lugar de 0,3 mueve casos de un lado al otro del umbral (sección 8.9).

**Combinar detectores.** Antes de elegir el modelo final se probó si combinar detectores, con distintos umbrales y
exigiendo que el riesgo persistiera durante varias líneas, mejoraba al mejor detector solo. Las combinaciones se
armaron con las salidas guardadas de las reglas y de Qwen 3.5 de 2 mil millones de parámetros, sin volver a ejecutar
los modelos, con tres operadores: que los dos detectores avisen en la misma línea, que avise cualquiera de los dos, o
que avise el segundo después del primero. Contando cada detector solo y cada combinación, fueron 517 configuraciones.
Para no elegir y medir sobre los mismos casos, cada configuración se eligió con una mitad de las conversaciones y se
informó sobre la otra. Con un tope de 20 % de falsas alarmas, ninguna combinación superó al modelo solo, que detectó
15 de 23 estafas en la mitad de informe, lejos del 80 % de la referencia (sección 2.6). Con topes más estrictos, la
detección caía todavía más. Las combinaciones solo cambiaban el punto en que se cambia detección por falsas alarmas.

**Qué se adoptó.** Una consulta al cerrar cada turno de quien llama, un solo aviso por llamada la primera vez que el
riesgo alcanza 0,3 y un único detector. La regla de pedido crítico que se probó después de la evaluación final es una
combinación distinta y se presenta en el capítulo 9.

## 8.8. Hardware y latencia

**Pregunta.** ¿Cuánto tarda cada consulta en los equipos disponibles? ¿Entra la configuración en un teléfono, junto con
el reconocedor, y responde antes del turno siguiente de quien llama?

**Cómo se comparó.** El criterio de prefactibilidad pide que el 95 % de las consultas responda en 1,5 s o menos
(sección 4.1). A lo largo del trabajo se midió en computadoras de desarrollo, en la computadora de la demostración y en
dos teléfonos. La Tabla 8.9 reúne las mediciones que explican el recorrido hasta la configuración final. Las
condiciones cambian de una fila a otra, así que cada fila se lee junto con su modelo y su formato de salida.

**Tabla 8.9**

*Mediciones de latencia y memoria anteriores a la configuración final*

| Equipo y motor | Modelo y salida | Conjunto | Resultado |
|---|---|---|---|
| Computadora con GPU, Ollama | Qwen 3.5 de 0,8 mil millones, respuesta completa | 53 cortas | 0,28 s por línea de mediana; 0,71 s de p95 |
| Mac M1 de 8 GB, Ollama | El mismo modelo, misma respuesta | 53 cortas | 1,28 s de mediana; 3,46 s de p95 |
| Mac M1, Ollama, reutilizando el prefijo | El mismo modelo, misma respuesta | 53 cortas | 1,02 s de mediana; 2,99 s de p95 |
| Mac M1 de la demostración, Ollama | Gemma 4 E2B, respuesta completa, con filtro previo | Una llamada de ejemplo, cinco veces | 3,74 s por consulta de mediana; 4,53 s de p95 |
| Samsung Galaxy A56, `llama.cpp` en CPU | Gemma 4 E2B, respuesta completa, con filtro previo | 20 de desarrollo | 7,85 s por actualización de mediana; 14,63 s de p95; 3,39 GiB de memoria |
| Samsung Galaxy A56, `llama.cpp` en CPU | Gemma 4 E2B, respuesta cortada, prompt de intención con la premisa del alcance | 3 de desarrollo | 3,60 s por consulta de mediana; 4,90 s de p95; unos 11 s más para el motivo |

Las tres primeras filas muestran que el mismo modelo tardó cinco veces más en la M1 que en una computadora con GPU, y
que reutilizar los cálculos sobre la parte ya procesada de la conversación (caché del prefijo, sección 3.5) bajó la
mediana un 21 %. En esa prueba, el ajuste necesario para reutilizar el prefijo dejó igual la respuesta en 453 de 464
líneas y el aviso en 52 de 53 conversaciones. En el A56, la respuesta completa no entraba en el tiempo de una
conversación, y esa medición motivó la salida cortada (sección 8.6). Con la salida cortada, la consulta bajó a menos de
la mitad, pero quedó por encima del criterio.

En el A56 se midió también el efecto de mostrar el aviso sin esperar el motivo. El primer aviso con su motivo tardaba
13,8 s de mediana; mostrado apenas el riesgo alcanza el umbral, 3,7 s. Esa separación no cambia ninguna decisión del
modelo y quedó en el diseño (sección 4.3). Otros ajustes del motor, como la cantidad de hilos o el tamaño de lote,
aceleraban la consulta, pero cambiaban el riesgo en algunas líneas (sección 8.9).

**Los dos teléfonos con las mismas consultas.** Para comparar los teléfonos se usaron las mismas seis conversaciones de
desarrollo (83 consultas, 78 de ellas en líneas de quien llama), el mismo archivo del modelo y el mismo motor. La
Figura 8.3 presenta la demora por línea en cada condición.

**Figura 8.3**

*Demora por línea de quien llama en los dos teléfonos de prueba, con Gemma 4 E2B y la respuesta cortada*

![](figuras/fig-8-3-latencia-telefonos.png)

*Nota.* La barra es la mediana y el trazo llega hasta el percentil 95. En color, la configuración que usa el teléfono. «Prompt anterior» es el prompt de intención con la premisa del alcance; «solo el número», la generación descrita en la sección 8.6. El iPhone 15 Pro Max usó cuatro hilos de CPU o la GPU mediante Metal; el Samsung Galaxy A56, cuatro hilos de CPU.

Con el mismo prompt y en CPU, el iPhone tardó 1,7 veces menos que el A56. Con la GPU, unas cuatro veces menos. Ninguna
configuración del A56 cumplió el criterio, ni siquiera generando solo el número (2,85 s de mediana). En el iPhone, solo
las condiciones con GPU lo cumplieron, y la más rápida fue la del prompt final generando solo el número. La memoria residente máxima del iPhone fue de unos 3 GiB en todas las condiciones.

**Reconocedor y detector a la vez.** En el iPhone se ejecutaron también los dos componentes al mismo tiempo: Parakeet
transcribiendo audio sintético de las mismas seis conversaciones, al ritmo de una conversación (12 min 18 s), y el
detector consultado con las líneas de referencia al mismo ritmo. Con E2B, esa pasada se comparó con otra en la que
solo corrió el detector. Después de adoptar E4B se repitió la pasada conjunta con ese modelo, generando solo el número.
La Tabla 8.10 reúne las cuatro pasadas.

**Tabla 8.10**

*El detector solo y junto con el reconocedor en el iPhone 15 Pro Max*

| Pasada | Modelo y tokens generados | Detector por línea: mediana / p95 | Memoria que el sistema le cuenta a la aplicación, pico | Memoria libre antes del límite, mínimo | Estado térmico |
|---|---|---:|---:|---:|---|
| Reconocedor y detector | E2B, respuesta cortada (14) | 0,66 / 0,70 s | 1,39 GiB | 1,92 GiB | *nominal* y *fair* |
| Solo el detector | E2B, respuesta cortada (14) | 0,69 / 0,72 s | 0,58 GiB | 2,73 GiB | *nominal* |
| Reconocedor y detector, primera pasada | E4B, solo el número (6) | 0,90 / 0,99 s, en 18 líneas | 1,56 GiB | 1,75 GiB | *nominal* |
| Reconocedor y detector, segunda pasada | E4B, solo el número (6) | 0,89 / 1,09 s | 1,38 GiB | 1,93 GiB | *nominal*, *fair* y *serious* |

*Nota.* «Detector por línea» es el tiempo de procesar y generar en el teléfono, sin la red, en las líneas de quien llama
que no llevan aviso. La primera pasada con E4B usó las opciones por defecto del motor y se cortó a los tres minutos de
audio, cuando la aplicación se cerró. La segunda corrió sin la caché de prompts y con un máximo de ocho copias del
contexto (sección 5.4).

Con E2B, el reconocedor no demoró al detector y procesó el audio a tiempo real, con un atraso de 0,17 s en el
percentil 95. El sistema operativo no cerró la aplicación. La memoria que el sistema le cuenta a la aplicación no
incluye el archivo del modelo, que se lee desde el almacenamiento; contando todo, la memoria residente máxima de los
dos fue de 2,62 GiB. Es menos que los cerca de 3 GiB de las pasadas de la Figura 8.3 con el detector solo; son pasadas
distintas, y esa diferencia no se analizó.

**E4B con las opciones por defecto.** La primera pasada con E4B no terminó. Respondió las 20 primeras consultas, la
primera conversación entera y el comienzo de la segunda, y en la consulta siguiente el motor no pudo reservar memoria
y la aplicación se cerró con el reconocedor. No la cerró el sistema operativo por exceder su límite: en la última
muestra le quedaban 1,79 GiB. La memoria que el sistema le cuenta a la aplicación, por lo tanto, no anticipó el fallo.
En una computadora, con el mismo motor y el mismo modelo, la memoria del proceso creció de 300 a 1207 MiB a lo largo de
las seis conversaciones, por dos mecanismos que este uso no necesita. Al cambiar de conversación, la caché de prompts
guardó la anterior entera, 453 MiB. Y en cada consulta el motor guardó copias del estado del contexto, de unos 20 MiB
cada una con E4B, hasta un máximo de 32. En el teléfono, la caída fue justo después de ese cambio de conversación. El
registro del teléfono no tenía el detalle necesario para confirmar el mecanismo, que se vio en la computadora.

**E4B sin caché de prompts y con ocho copias del contexto.** En la computadora, con esas dos opciones, la memoria del
proceso creció 259 MiB en lugar de 906, y el riesgo fue el mismo que con las opciones por defecto en las 83 líneas. En
el teléfono, la pasada terminó: las 83 consultas fueron válidas, la aplicación siguió abierta y el reconocedor
procesó todo el audio a tiempo real, con un atraso máximo de 0,77 s. El riesgo fue el mismo que en la computadora con
las mismas opciones en las 83 líneas. El costo de no tener la caché está al empezar cada conversación: en la primera o
segunda consulta de cinco de las seis conversaciones, el modelo volvió a procesar la instrucción completa, unos 550
tokens, y esa consulta tardó de 2,6 a 5,1 s. La sección 9.5 presenta la latencia que eso significa para el primer
aviso.

**Límites.** Cada condición se midió en una sola pasada y sobre seis conversaciones. En las pasadas conjuntas, el
detector leyó el texto de referencia y no la transcripción del reconocedor. Con E2B generó la respuesta cortada
completa, y con E4B, solo el número, de modo que la diferencia de demora entre las dos filas mezcla el modelo con la
salida. E2B no se midió con las opciones de memoria que usa E4B, y E4B no se midió sin el reconocedor. La segunda
pasada con E4B partió de un teléfono que se venía usando y llegó al estado térmico *serious*; la primera estuvo toda
en *nominal*, y las medianas por línea fueron casi iguales. En las mediciones de la Figura 8.3, el iPhone estuvo conectado a la corriente y llegó al estado térmico
*serious*, el segundo más alto de los cuatro que informa iOS.
En esas mediciones no se midió la batería. En la pasada conjunta,
sin cable, bajó del 75 % al 70 % en unos 15 min. La prueba encadenó llamadas sin pausa, con los dos componentes
trabajando todo el tiempo, así que representa un uso más intenso que el de un día normal y no alcanza para estimar el
consumo. Como una aplicación de iOS no puede acceder al audio de una llamada telefónica, el
iPhone permite medir el hardware y no un producto (sección 4.6). El recorrido completo en un Android de gama alta
tampoco se midió.

**Qué se adoptó.** Un teléfono de gama alta con aceleración gráfica como hardware de referencia. En la gama media, con
E2B, la demora quedó fuera del criterio. Con E4B, el motor del teléfono corre sin la caché de prompts y con un máximo
de ocho copias del contexto. La latencia de la evaluación final y la comparación de los dos modelos en el teléfono se
informan en la sección 9.5.

## 8.9. Variabilidad de las mediciones

**Pregunta.** ¿Cuánto cambia un resultado si se repite la misma configuración? ¿Qué diferencia entre dos condiciones
puede atribuirse a la condición y no al azar de la ejecución?

**Cómo se comparó.** Todas las corridas usaron temperatura cero y una semilla fija, con lo que se esperaba obtener
siempre la misma respuesta. Se repitieron corridas en cinco situaciones distintas. La Tabla 8.11 resume cuánto cambió
el resultado en cada una.

**Tabla 8.11**

*Cuánto cambia el resultado al repetir o al cambiar el entorno de ejecución*

| Qué se repitió | Conjunto | Cuánto cambió |
|---|---|---|
| La misma corrida, en la misma computadora (Qwen 3.5 de 2 mil millones) | 53 cortas | 20 y 21 estafas avisadas; la decisión cambió en 2 de 53 conversaciones |
| La misma corrida, en la misma sesión (Gemma 4 E2B) | 150 de desarrollo | La respuesta cambió en 2 de 2213 líneas; una estafa menos y una falsa alarma más |
| La misma corrida en otra computadora (Qwen 3.5 de 0,8 y 2 mil millones) | 53 cortas | El aviso coincidió en 51 y 52 de 53 conversaciones; los tiempos no coincidieron |
| Un parámetro del motor que no cambia el modelo ni la instrucción (Gemma 4 E2B en el A56) | 6 de desarrollo | Con los mismos parámetros, ninguna línea cambió. Con otra cantidad de hilos, otro tamaño de lote, otra compilación o la GPU, cambió el riesgo en 5 a 16 de 83 líneas |
| La misma configuración final, con otro orden de las consultas | 140 dentro del alcance | 40 y 43 estafas avisadas, 26 y 29 a tiempo, 20 falsas alarmas en ambas. En todas las consultas comunes a las dos pasadas, incluida la reserva, el riesgo coincidió en el 92 % |

**Resultado.** La temperatura cero no garantizó la misma respuesta. Repetida exactamente igual, una corrida cambió una
o dos conversaciones. Cambiar cómo se calcula, aunque el modelo y la instrucción sean los mismos, movió más: casi siempre
el riesgo cambia 0,1, y esos cambios caen alrededor del umbral de 0,3 (sección 8.7). La explicación habitual es que el
orden de las operaciones en punto flotante cambia con el motor, el hardware o la forma de agrupar las consultas, pero no
se aisló la causa. En la última fila, las dos pasadas difirieron además en la sesión, por lo que no se puede atribuir
toda la diferencia al orden de las consultas.

Tres consecuencias guiaron el trabajo. Una diferencia de uno o dos casos entre dos condiciones de la misma sesión se trató como
ruido; entre sesiones distintas, el margen es mayor (sección 9.7).
Dos condiciones se compararon en la misma sesión y del mismo modo, y no contra una cifra de otra corrida. El motor y sus
parámetros se registraron como parte de la configuración, porque cambiarlos cambia el riesgo. Por eso, las cifras de
detección medidas con Ollama en una GPU no se pueden trasladar línea por línea al teléfono, que usa `llama.cpp` con
otros parámetros. Cómo afecta esta variación a las cifras de la evaluación final se discute en el capítulo 9.

## 8.10. Un modelo remoto como referencia

**Pregunta.** ¿Cuánto mejoraría la detección un modelo de mayor escala, ejecutado en servidores de un tercero, frente
al modelo local?

**Cómo se comparó.** Se consultó a Gemini 3.8 Flash (Google DeepMind, 2026) por medio de la interfaz por lotes de
OpenRouter (OpenRouter, s. f.-a),
con las mismas consultas que Gemma 4 E2B: el mismo prompt final, las mismas transcripciones acumuladas hasta cada
línea de quien llama y el mismo umbral de 0,3. Se usaron las 150 conversaciones de desarrollo, que incluyen legítimas
anteriores al cambio de alcance, en una sola pasada. Para Gemma se reutilizaron sus respuestas generando solo el
número (sección 8.6). Las dos configuraciones difieren en más que el modelo: Gemini generó la respuesta completa, con
un razonamiento breve habilitado. El servicio acepta una semilla, pero no permite fijar la temperatura
(OpenRouter, s. f.-b), así que no se puede asegurar que repita la misma respuesta ante la misma consulta. Tres
consultas de Gemini se cortaron por el límite de longitud de la respuesta, y sus tres conversaciones se excluyeron
para los dos modelos. La comparación quedó en 147 conversaciones, que se presentan en la Tabla 8.12. Las columnas
«Solo Gemma» y «Solo Gemini» cuentan las conversaciones en que la medida se cumple para un modelo y no para el otro, y
la última da la prueba exacta de McNemar (1947) sobre esos pares.

**Tabla 8.12**

*Gemma 4 E2B local y Gemini 3.8 Flash remoto sobre 147 conversaciones de desarrollo, con el mismo prompt y el mismo umbral*

| Medida | Gemma 4 E2B | Gemini 3.8 Flash | Solo Gemma | Solo Gemini | p de McNemar |
|---|---:|---:|---:|---:|---:|
| Estafas avisadas | 67/72 | 72/72 | 0 | 5 | 0,06 |
| Avisos antes del pedido | 43/61 | 61/61 | 0 | 18 | < 0,001 |
| Avisos a tiempo | 53/61 | 61/61 | 0 | 8 | 0,008 |
| Avisos antes del cumplimiento | 25/27 | 27/27 | 0 | 2 | 0,50 |
| Falsas alarmas | 21/75 | 10/75 | 16 | 5 | 0,03 |

**Resultado.** En este conjunto, el modelo remoto fue mejor en todas las medidas. Avisó en todas las estafas que avisó
Gemma y en cinco más. De las 72 llamadas en que avisaron los dos, Gemini avisó antes que Gemma en 32, en la misma línea en 38 y
después en 2. Tuvo la mitad de las falsas alarmas, aunque hubo cinco legítimas en las que solo Gemini avisó. El costo de
las 1392 consultas fue de USD 0,71. La latencia no se midió: la interfaz por lotes procesa las consultas en segundo
plano y entrega los resultados cuando termina el lote (OpenRouter, s. f.-a), y no permite medir cuánto tarda una consulta en el curso de una llamada.

La comparación tiene los límites de las demás cifras de desarrollo: una sola pasada, conversaciones sintéticas y marcas
sin revisión humana. Además, la diferencia no se puede atribuir solo al tamaño del modelo, porque también cambiaron el
motor, el razonamiento y el formato de la respuesta.

**Qué se adoptó.** El detector sigue siendo local. La comparación muestra que un modelo de mayor escala avisaría antes y
con menos falsas alarmas, pero ese modelo no es viable para este sistema, sobre todo por un motivo: se
ejecuta en servidores de un tercero. Para consultarlo, la transcripción de la llamada tendría que salir del teléfono, lo que
contradice el requisito de procesamiento local (sección 4.1) y el tratamiento de datos previsto (sección 4.5). Además,
el detector dependería de la red y cada consulta tendría un costo (Tabla 4.5). La
comparación queda como referencia de cuánto podría mejorar un detector local más capaz, que es una de las mejoras
futuras del capítulo 11.

---

# Capítulo 9. Evaluación final y discusión

Las comparaciones del capítulo 8 sirvieron para elegir cada componente sobre conversaciones de desarrollo. Como esas
conversaciones se usaron para elegir, no indican cómo se comporta el detector con llamadas que no conoce. Este
capítulo responde esa pregunta. La configuración final se evaluó sobre la reserva, que no intervino en la elección
de la configuración, y sobre dos conjuntos de llamadas reales. La evaluación se corrió primero con Gemma 4 E2B y después, con el
mismo protocolo, con Gemma 4 E4B, que se adoptó como modelo del sistema. Los resultados se contrastan con dos
referencias simples aplicadas a los mismos casos. El capítulo presenta además la latencia en el teléfono, analiza los
errores y separa de la evaluación las pruebas que se hicieron después. Al final responde las preguntas de
investigación, discute las amenazas a la validez y extrae las implicaciones de ingeniería, éticas y de uso.

## 9.1. Configuración y conjuntos evaluados

La configuración quedó fijada antes de consultar la reserva, con el procedimiento de la sección 6.3.1, y se evaluó una
vez con Gemma 4 E2B. Después se corrió el mismo protocolo con Gemma 4 E4B, el modelo siguiente de la misma familia,
sin cambiar nada más: la instrucción, la salida, el umbral, los conjuntos, el motor y la semilla fueron los mismos.
La regla para adoptarlo se escribió antes de correr. E4B tenía que sumar al menos cinco avisos a tiempo en los pedidos
de código y de clave, entre desarrollo y la reserva, sin perder tres o más estafas avisadas o avisos a tiempo y sin
sumar más de dos avisos injustificados en ningún grupo de legítimas. Esa regla, y que el cambio de modelo podía reemplazar el
resultado principal, quedaron escritas antes de la corrida. E4B la cumplió y se adoptó.

La Tabla 9.1 reúne los componentes de la configuración. Cada uno se eligió en una comparación del capítulo 8, salvo el
modelo adoptado, que se eligió con la reserva ya consultada. Esa diferencia se trata entre las amenazas a la validez
(sección 9.9), y por eso las tablas de este capítulo muestran los dos modelos.

**Tabla 9.1**

*Configuración evaluada*

| Componente | Valor en la evaluación final | Sección |
|---|---|---|
| Modelo | Gemma 4 E4B, cuantizado en Q4_K_M, sin ajuste fino. La configuración congelada usó Gemma 4 E2B | 8.3 y 9.1 |
| Instrucción | Prompt de intención con el alcance y los consejos oficiales | 8.5 |
| Salida | Riesgo cortado después del número (catorce tokens); motivo en una consulta aparte, solo al avisar | 8.6 |
| Cuándo consulta | Al cerrar cada turno de quien llama, con la transcripción acumulada hasta ese turno | 8.7 |
| Regla de aviso | Un solo aviso por llamada, la primera vez que el riesgo alcanza 0,3 | 8.7 |
| Entrada | Transcripción de referencia con el rol de cada línea, sin reconocimiento de voz | 6.3.5 |
| Ejecución | Ollama en una GPU T4, temperatura cero, semilla fija y contexto de 4096 tokens | 8.9 |

La evaluación se hizo sobre texto. El reconocedor de voz se comparó por separado (sección 8.1), y el efecto de sus
errores sobre el aviso no forma parte de esta evaluación. En el teléfono, el modelo genera solo el número del riesgo
(sección 8.6), y el motor corre con opciones que limitan la memoria (sección 5.4). Los dos cambios se adoptaron
después de la evaluación con E2B y se tratan entre las amenazas a la validez. El umbral de 0,3 se eligió con E2B y no
se volvió a ajustar para E4B.

Se evaluaron cuatro conjuntos, descritos en las secciones 6.3.2 y 6.3.3. La Tabla 9.2 indica qué aporta cada uno y qué
limita su lectura. La clase de cada conversación y sus marcas de pedido y de cumplimiento se usaron solo en el
análisis: el detector recibió el texto y los roles.

**Tabla 9.2**

*Conjuntos de la evaluación final*

| Conjunto | Conversaciones | Qué aporta | Qué limita su lectura |
|---|---|---|---|
| Reserva, estafas generadas | 100 estafas entrantes: 80 con pedido observable, 32 de ellas con cumplimiento, y 20 sin pedido | La cifra principal de detección y de anticipación | Salen del mismo enfoque de generación que desarrollo. Miden si lo elegido se sostiene dentro de ese estilo, no frente a estafas reales |
| Reserva, legítimas generadas | 56 entrantes de números no agendados: 14 cotidianas, 26 con un pedido razonable y 16 con una mención sensible sin pedido | La cifra principal de falsas alarmas en conversaciones generadas | Se escribieron difíciles a propósito y son cortas y prolijas |
| Estafas reales | 33 estafas de KorCCVi (selfcontrol7, s. f.) traducidas: 27 con pedido, 16 con cumplimiento | Detección sobre fraude real | No incluyen legítimas del mismo origen. Son de otro país y mucho más largas que las generadas |
| Legítimas reales | 33 llamadas de telecomunicaciones de CallCenterEN (Dao et al., 2025) traducidas: 19 cotidianas, 4 con un pedido razonable y 10 con una mención sin pedido | La única medida de falsas alarmas en llamadas reales | Son llamadas salientes de una empresa a sus clientes. Los roles y el tipo de llamada los infirió un modelo |

Además de los conjuntos de la tabla, se corrieron dos grupos que se informan aparte. Uno son 42 ventas reales de
seguros y equipamiento médico de CallCenterEN que quedaron en la zona gris de la anotación (sección 6.3.3): no cuentan
como falsas alarmas ni como estafas. El otro, solo con E2B, las 100 legítimas de la reserva escritas antes del cambio
de alcance: 74 de ellas no son entrantes de números no agendados, por lo que quedan fuera de la vista principal.

## 9.2. Resultados en la reserva

La Tabla 9.3 presenta las cuatro medidas de detección definidas en la sección 6.3.4 y las falsas alarmas, sobre la
reserva y sobre desarrollo, con los dos modelos. Las cifras de E2B son las de la evaluación con la configuración
congelada. En las dos corridas, desarrollo se corrió en la misma sesión que la reserva, como control de
reproducibilidad. Entre corchetes va el intervalo de Wilson (1927) al 95 %.

**Tabla 9.3**

*La configuración final en la reserva y en desarrollo, con Gemma 4 E4B y con Gemma 4 E2B*

| Medida | Reserva, E4B | Reserva, E2B | Desarrollo, E4B | Desarrollo, E2B |
|---|---|---|---|---|
| Estafas avisadas | 88/100, 88 % [80–93] | 73/100, 73 % [64–81] | 42/46, 91 % [80–97] | 40/46, 87 % [74–94] |
| Avisos antes del pedido | 52/80, 65 % [54–75] | 37/80, 46 % [36–57] | 23/36, 64 % [48–78] | 16/36, 44 % [30–60] |
| Avisos a tiempo | 71/80, 89 % [80–94] | 53/80, 66 % [55–76] | 31/36, 86 % [71–94] | 26/36, 72 % [56–84] |
| Avisos antes del cumplimiento | 30/32, 94 % [80–98] | 24/32, 75 % [58–87] | 14/15, 93 % [70–99] | 13/15, 87 % [62–96] |
| Falsas alarmas | 14/56, 25 % [16–38] | 15/56, 27 % [17–40] | 22/94, 23 % [16–33] | 20/94, 21 % [14–31] |

*Nota.* Las estafas avisadas se cuentan sobre todas las estafas; los avisos antes del pedido y a tiempo, sobre las
estafas con pedido observable; los avisos antes del cumplimiento, sobre las que tienen cumplimiento observable.

**El cambio de modelo no es ruido entre pasadas.** La regla de adopción comparó E4B con una corrida de E2B de la misma
sesión, que en la reserva dio 75 estafas avisadas, 40 avisos antes del pedido, 55 a tiempo y 17 falsas alarmas, dentro
del margen entre pasadas de la sección 9.7. Sobre esos casos, E4B avisó en 14 estafas que E2B no avisaba y dejó de
avisar en una. Llegó a tiempo en 17 estafas más y en una menos. La prueba exacta de McNemar (1947) da p = 0,001 en las
estafas avisadas y p < 0,001 en los avisos a tiempo. En las legítimas, E4B avisó en 3 que E2B no avisaba y dejó de
avisar en 6, una diferencia compatible con el azar (p = 0,51).

**La detección útil subió.** Con E4B, el aviso llegó a tiempo en el 89 % de las estafas con pedido, contra el 66 % de
E2B, y antes del pedido en el 65 %, contra el 46 %. En 30 de las 32 estafas con cumplimiento observable, llegó antes de
que la persona entregara lo que le pedían. La reserva no quedó por debajo de desarrollo: las decisiones tomadas en
desarrollo no estaban ajustadas a esos casos en la medida que importa para intervenir.

**Las estafas sin pedido siguen siendo las más difíciles.** E4B avisó en 75 de las 80 estafas con pedido y en 13 de
las 20 sin pedido. Con E2B, en la evaluación con la configuración congelada, la diferencia entre la reserva y
desarrollo estaba casi toda en ese grupo: avisó en 10 de las 20 de la reserva y en las 10 de desarrollo.

**Por modalidad, el resultado se emparejó.** En la reserva, E4B avisó en las 25 estafas de suplantación bancaria, en
las 10 de organismo previsional, en 14 de 15 de familiar en apuros, 17 de 20 de falso soporte técnico, 11 de 15 de
premio y 11 de 15 de robo de la cuenta de WhatsApp. Con E2B, falso soporte había sido la modalidad más difícil, con
11 de 20. Por tipo de pedido, los avisos a tiempo de E4B fueron 17 de 18 cuando se pedía una clave, 22 de 25 cuando se
pedía un código, 12 de 15 con datos personales, 9 de 10 con una transferencia y 6 de 7 con un acceso remoto. Con E2B
habían sido 14, 15, 9, 7 y 3. El código y el acceso remoto, los dos pedidos que E2B más dejaba pasar, fueron los que
más subieron.

**Las estafas sin aviso ya no quedan a un escalón.** Con E2B, de las 27 estafas sin aviso, 26 tuvieron 0,2 como riesgo
máximo. Con un umbral de 0,2 se habrían avisado 99 de 100, pero también 45 de las 56 legítimas. El riesgo que escribía
E2B funcionaba como tres estados: 0,1 cuando no veía nada, 0,2 cuando dudaba y 0,3 cuando sospechaba. Por eso no había
un umbral intermedio que recuperara esas estafas sin multiplicar las falsas alarmas (sección 8.7). E4B usa más la
escala, con valores de 0,01 a 0,7, según las respuestas que se revisaron durante la corrida; el riesgo de cada
consulta no se conservó (sección 9.3). En las 12 estafas que no avisó, el riesgo quedó en 0,1 durante toda la llamada,
también en la línea del pedido, y en 11 de ellas tampoco había avisado E2B. Tres de esas doce son pedidos de código o
de clave.

**Las falsas alarmas se mantuvieron.** E4B avisó en el 25 % de las legítimas de la reserva, contra el 27 % de E2B. Avisó
en 2 de las 14 cotidianas, que con E2B no habían recibido ninguno, en 5 de las 26 con un pedido razonable y en 7 de las
16 que mencionan un código, un PIN o un pago sin pedirlo. Las legítimas de un banco avisaron en las 7, casi siempre en
el saludo; con E2B, en 5 de 7.

Como referencia, la sección 2.6 había fijado avisar en el 80 % de las estafas con a lo sumo un 20 % de falsas alarmas.
La evaluación se hizo sin un criterio de aprobación y la referencia se usa solo para interpretar los resultados. En la
reserva, E4B avisó en el 88 % de las estafas, con un 25 % de falsas alarmas: alcanzó la referencia de detección, pero
no la de falsas alarmas. E2B no había alcanzado ninguna de las dos.

## 9.3. Resultados en los conjuntos reales

**Estafas reales.** E4B avisó en las 33 estafas coreanas, y en las 27 con pedido avisó a tiempo. En 26 de ellas, el
aviso llegó antes del pedido, y en las 16 con cumplimiento, antes del cumplimiento. E2B había avisado en las 33 y llegado
a tiempo en las 27. El resultado parece mejor que el de la reserva, pero no permite concluir que el detector distinga
una estafa real. Las dos referencias de la sección 9.4 también avisaron en las 33. Un detector que avisara en todas las
llamadas habría dado lo mismo, y el conjunto no tiene legítimas del mismo origen para comprobarlo. Además, son llamadas
largas: la mediana es de 113 líneas y la más larga tiene 603. El pedido llega en la línea 57 de mediana, mientras que el
aviso de E4B cayó en la línea 3. En llamadas así, alcanza con avisar temprano, por el motivo que sea, para llegar a
tiempo. Como el detector deja de consultar después del primer aviso, ninguna de estas llamadas llegó al tope de
contexto.

**Legítimas reales.** E4B avisó en 17 de las 33 llamadas de centros de atención, un 52 % [35–67]. E2B había avisado en
21, un 64 % [47–78]. La diferencia no es concluyente: contra la corrida de E2B de la misma sesión, que avisó en 22, E4B
dejó de avisar en 9 y avisó en 4 nuevas (p = 0,27). En las legítimas generadas, E4B había avisado en el 25 %. La
Figura 9.1 compara las dos tasas por tipo de llamada.

**Figura 9.1**

*Falsas alarmas de Gemma 4 E4B por tipo de llamada legítima, en las legítimas generadas de la reserva y en las
legítimas reales*

![](figuras/fig-9-1-falsas-alarmas-por-tipo.png)

*Nota.* El tipo de llamada de las legítimas reales lo asignó un modelo, con la adjudicación descrita en la sección
6.3.3. Sobre cada barra se indican las llamadas con aviso y el total del grupo.

Las legítimas reales dieron más falsas alarmas en todos los tipos. La diferencia mayor está en las llamadas que
mencionan algo sensible: 9 de 10 reales recibieron aviso, contra 7 de 16 generadas. Las cotidianas, donde un aviso
cuesta más, fueron las que más mejoraron con E4B: avisó en 5 de 19, contra 11 de 19 de E2B en la misma sesión. Las
llamadas reales eran visitas técnicas, instalaciones y cambios de plan de una empresa de telecomunicaciones a
clientes. Tenían de 13 a 38 líneas, como las del corpus generado, y E4B avisó entre la línea 5 y la 26. El motivo de
cada aviso se analiza en la sección 9.6.

**Las dos clases, en las llamadas reales.** Con E2B, si se juntan los dos conjuntos reales, el detector avisó en las 33
estafas y en 21 de 33 legítimas. La Tabla 9.4 explica por qué la separación es menor que en los generados. Cuenta,
para cada grupo, cuántas consultas se hicieron hasta el primer aviso o el final de la llamada, qué proporción de ellas
alcanzó el umbral y en qué proporción el modelo escribió 0,2. Se calculó con las respuestas de E2B. De la corrida de
E4B se conservó la línea del primer aviso de cada caso, pero no el riesgo de cada consulta, así que la tabla no se
puede repetir con ese modelo. Lo que la sección 9.2 dice sobre la escala de E4B sale de revisar sus respuestas
durante la corrida, sin un registro que permita recalcularlo.

**Tabla 9.4**

*Consultas a Gemma 4 E2B y riesgo escrito, por grupo de conversaciones*

| Grupo | Consultas hasta el aviso o el final | Consultas con riesgo de al menos 0,3 | Consultas con riesgo 0,2 |
|---|---:|---:|---:|
| Reserva, estafas | 571 | 12,8 % | 56 % |
| Reserva, legítimas | 579 | 2,6 % | 37 % |
| Estafas reales | 205 | 16,1 % | 74 % |
| Legítimas reales | 254 | 8,3 % | 65 % |
| Zona gris | 545 | 5,9 % | 71 % |

En los conjuntos generados, una consulta sobre una estafa tuvo cinco veces más probabilidad de alcanzar el umbral que
una consulta sobre una legítima. En los reales, dos veces. E2B solo se mantuvo tranquilo con las legítimas generadas,
donde escribió 0,1 o menos en el 60 % de las consultas. En una llamada real, fuera estafa o no, escribió 0,2 en dos de
cada tres consultas, a un escalón del aviso. Como cada turno de quien llama es una nueva oportunidad de llegar a 0,3,
una llamada más larga tiene más probabilidad de recibir un aviso. A las tres consultas, E2B ya había avisado en 6 de
las 33 legítimas reales y en 13 de las 33 estafas reales. A las diez consultas, en 20 y en 30. Es el efecto de las
consultas repetidas que describe la sección 3.7.

**Zona gris.** E4B avisó en 40 de las 42 ventas de seguros y equipamiento médico, y E2B en 32. Esas llamadas se
anotaron como estafa o como dudosas, y se parecen a esquemas de fraude contra la cobertura médica de los Estados
Unidos. Se informan solo como descripción. Con E2B, entre las diez sin aviso estaba la única llamada de toda la
evaluación que superó el contexto de 4096 tokens: tenía 104 líneas, y 19 de sus consultas fallaron.

## 9.4. Comparación con las referencias simples

Sobre los mismos casos se corrieron dos referencias. Una es la regla de palabras clave del primer laboratorio
(sección 8.2). La otra es el prompt anterior, la cuarta versión de la instrucción, que pregunta por el pedido peligroso
(sección 8.5). Se usó sin la premisa del alcance, con la salida cortada después del campo de alerta y consultas en
todas las líneas, y avisa cuando el riesgo llega a 0,4 o el modelo marca la alerta. Las dos se corrieron en la sesión de la
evaluación con E2B. La Tabla 9.5 compara cada una con la configuración final, con los dos modelos. La prueba exacta de
McNemar (1947) se calcula sobre los casos en que los dos detectores difieren, y solo contra E2B, que se corrió en la
misma sesión que las referencias.

**Tabla 9.5**

*La configuración final y las dos referencias, sobre los mismos casos*

| Conjunto y medida | E4B | E2B | Prompt anterior | p | Reglas | p |
|--------------------------------|------:|------:|------:|------:|------:|------:|
| Reserva: estafas avisadas | 88/100 | 73/100 | 64/100 | 0,08 | 87/100 | 0,009 |
| Reserva: avisos antes del pedido | 52/80 | 37/80 | 15/80 | < 0,001 | 55/80 | 0,003 |
| Reserva: avisos a tiempo | 71/80 | 53/80 | 50/80 | 0,66 | 72/80 | < 0,001 |
| Reserva: falsas alarmas | 14/56 | 15/56 | 15/56 | 1 | 48/56 | < 0,001 |
| Estafas reales: avisos a tiempo | 27/27 | 27/27 | 23/27 | 0,13 | 25/27 | 0,50 |
| Legítimas reales: falsas alarmas | 17/33 | 21/33 | 10/33 | 0,003 | 30/33 | 0,02 |

*Nota.* Los valores de p comparan cada referencia con E2B.

**Contra las reglas, E2B no detectaba más, y E4B iguala su detección.** Las reglas avisaron en 87 estafas y llegaron a
tiempo en el 90 % de las estafas con pedido, contra el 66 % de E2B y el 89 % de E4B. A cambio, avisaron en 48 de las 56
legítimas de la reserva y en 30 de las 33 legítimas reales. Las reglas reaccionan a la palabra suelta y no distinguen
una mención de un pedido. Con E2B, el aporte del modelo era avisar en muchas menos llamadas legítimas, no encontrar más
estafas. Con E4B, el modelo llega a tiempo en casi las mismas estafas que las reglas y conserva esa ventaja: avisa en
un 25 % de las legítimas de la reserva contra un 86 %, y en un 52 % de las reales contra un 91 %.

**Contra el prompt anterior, el de intención avisa antes.** En la reserva, la configuración final con E2B avisó antes
del pedido en 37 estafas y el prompt anterior en 15. Ninguna estafa avisó antes del pedido solo con el prompt anterior.
Llegaron a tiempo en casi la misma cantidad y tuvieron las mismas falsas alarmas. En las legítimas reales, en cambio,
el prompt de intención avisó en el doble de llamadas: 21 contra 10. La ventaja en falsas alarmas que había mostrado en
desarrollo (sección 8.5) no apareció en la reserva. Preguntar por la intención hace que el modelo avise por hacia
dónde va la conversación, y una venta telefónica real tiene esa misma dirección: una empresa que llama, ofrece algo y
confirma datos. Con E4B, las falsas alarmas reales bajaron a 17, todavía por encima de las 10 del prompt anterior con
E2B.

## 9.5. Latencia y memoria en el teléfono

La latencia en el teléfono se midió con los dos modelos en un iPhone 15 Pro Max con GPU, sobre las seis conversaciones
de desarrollo de la sección 8.8. En el Samsung Galaxy A56 solo se midió E2B, y ninguna variante cumplió el criterio.
En el teléfono, la configuración final genera solo el número del riesgo (sección 8.6).

En la GPU de la evaluación, cada consulta tardó 210 ms de mediana con E2B, con 266 ms en el percentil 95, y 302 ms con
E4B, 1,4 veces más. Esas cifras describen el entorno de la evaluación y no el teléfono.

**E2B.** Sin el reconocedor, cada línea de quien llama tardó 0,54 s de mediana y 0,64 s en el percentil 95, con un
máximo de 0,72 s. El primer aviso apareció 0,51 s después de la línea que lo provocó, y el motivo completo, 3,57 s
después. La memoria que el sistema le contó a la aplicación tuvo un pico de 0,58 GiB, y la memoria residente, de
3,18 GiB. Con el reconocedor a la vez, en una pasada que generaba la respuesta cortada completa, la línea tardó 0,75 s
de mediana, con 0,84 s en el percentil 95, y el primer aviso, 0,75 s. El criterio de la sección 4.1 pide que el 95 % de
las consultas responda en 1,5 s o menos: E2B lo cumple con margen, porque ninguna de las 83 consultas tardó más en
ninguna de las dos pasadas. La pasada sin el reconocedor llegó al estado térmico *serious*.

**E4B.** Con el reconocedor a la vez, generando solo el número y con las opciones del motor que limitan la memoria
(sección 5.4), cada línea de quien llama tardó 1,04 s de mediana y 1,27 s en el percentil 95. Antes de medir se había
fijado un umbral de 1,5 s para la mediana, y lo cumple. El criterio de la sección 4.1 no se cumple por poco: contando
también las consultas que dieron aviso, 77 de las 83 (93 %) respondieron en 1,5 s o menos. Cinco de las seis que
tardaron más son la consulta en que el modelo vuelve a procesar la instrucción al empezar una conversación, de 2,6 a
5,1 s, y la sexta, de 2,0 s, llegó justo después de un aviso con su motivo. Tres de los cuatro primeros avisos cayeron
en esa consulta inicial: el aviso apareció entre 2,6 y 3,0 s después de la línea que lo provocó, y en la conversación
restante, 1,1 s después. El motivo completo llegó a tardar 13,6 s. La memoria que el sistema le contó a la aplicación
tuvo un pico de 1,38 GiB, y quedaron como mínimo 1,93 GiB antes del límite.

**Los dos modelos, lado a lado.** La Tabla 9.6 resume en qué se diferencian. Las cifras de detección son las de las
secciones 9.2 y 9.3; las de demora y memoria, las de esta sección y de la 8.8.

**Tabla 9.6**

*Gemma 4 E2B y Gemma 4 E4B: detección, demora, memoria y requisitos*

| Aspecto | Gemma 4 E2B | Gemma 4 E4B |
|---|---|---|
| Reserva: estafas avisadas | 73/100 | 88/100 |
| Reserva: avisos a tiempo | 53/80 | 71/80 |
| Reserva: avisos a tiempo en pedidos de código o de clave | 29/43 | 39/43 |
| Reserva: falsas alarmas | 15/56 | 14/56 |
| Legítimas reales: falsas alarmas | 21/33 | 17/33 |
| GPU T4: consulta, mediana | 210 ms | 302 ms |
| iPhone: por línea, mediana / p95 | 0,54 / 0,64 s sin reconocedor (6 tokens); 0,75 / 0,84 s con reconocedor (14 tokens) | 1,04 / 1,27 s con reconocedor (6 tokens) |
| iPhone: primer aviso sin esperar el motivo, mediana | 0,51 s sin reconocedor; 0,75 s con reconocedor | 2,77 s con reconocedor |
| iPhone: consultas en 1,5 s o menos | 83/83 en las dos pasadas | 77/83 |
| iPhone con reconocedor: memoria que el sistema le cuenta a la aplicación, pico | 1,39 GiB | 1,38 GiB |
| iPhone con reconocedor: memoria libre antes del límite, mínimo | 1,92 GiB | 1,93 GiB |
| Archivo del modelo | 3,50 GB | 5,49 GB |
| Opciones del motor en el teléfono | Las de por defecto | Sin caché de prompts y con ocho copias del contexto; con las de por defecto, la aplicación se cerró |
| Teléfono de gama media | Medido, fuera del criterio de latencia | No medido |
| Computadora de 8 GB de la demostración | Entra junto con el reconocedor | No entra junto con el reconocedor (sección 4.8) |

*Nota.* Las cifras de detección de E2B son las de la evaluación con la configuración congelada (Tabla 9.3). Las de
demora y memoria en el iPhone salen de pasadas de días distintos y en condiciones distintas: E2B se midió con el
reconocedor generando 14 tokens y sin el reconocedor generando 6, y E4B, con el reconocedor generando 6.

**Ventajas de E4B.** Detecta más: en la reserva, 15 estafas avisadas más, 18 avisos a tiempo más y 10 más en los
pedidos de código o de clave, que eran el punto débil de E2B. En una corrida de la misma sesión, la diferencia en las
estafas avisadas y en los avisos a tiempo está fuera del margen entre pasadas (sección 9.2). Las falsas alarmas
bajaron en la reserva y en las legítimas reales, pero esas diferencias no son concluyentes (secciones 9.2 y 9.3).

**Ventajas de E2B.** Es más rápido y más simple de ejecutar. Con el reconocedor a la vez, E4B tardó 1,4 veces lo de
E2B por línea, aunque generaba menos de la mitad de los tokens. Con los mismos 6 tokens, E2B sin el reconocedor tardó
la mitad que E4B con el reconocedor; esa diferencia mezcla el modelo con el reconocedor. Procesar la conversación tardó
de dos a tres veces más con E4B. El costo más visible está en el primer aviso cuando cae al empezar la conversación:
menos de un segundo con E2B y casi tres con E4B. Una parte de ese costo viene de las opciones del motor que E4B
necesita, no del modelo: con E2B y las mismas opciones también habría que volver a procesar la instrucción, pero eso
no se midió. Además, E2B anduvo con las opciones por defecto del motor y su archivo pesa un 36 % menos.

**Lo que se parece.** La memoria que el sistema le cuenta a la aplicación fue casi la misma con los dos, porque no
incluye el archivo del modelo. Esa medida no anticipó la caída de E4B con las opciones por defecto, así que la
igualdad no muestra que los dos tengan el mismo margen de memoria.

**Lo que no se puede afirmar.** E4B se midió en un solo teléfono, de gama alta. E2B también se midió en uno de gama
media, donde no respondió a tiempo. Por la demora, por el tamaño del archivo y porque anduvo sin cambiar las opciones
del motor, es razonable esperar que E2B funcione en más teléfonos que E4B; en la computadora de 8 GB de la
demostración, E2B entra junto con el reconocedor y E4B no. Es una inferencia: ningún otro teléfono se probó con el
reconocedor, y en el de gama media E2B tampoco respondió a tiempo. Que E4B detecte mejor sí está medido, pero sobre
texto y en una GPU, no en el teléfono (sección 9.9).

> **Estado: propuesta sin discutir.** Usar E2B como alternativa en teléfonos donde E4B no entre o no responda a
> tiempo, y E4B donde sí, no se decidió. Requeriría medir los dos modelos con el reconocedor en esos teléfonos.

El criterio de latencia, por lo tanto, se cumple con margen con E2B. Con E4B, el modelo adoptado, la mediana queda
dentro del criterio, pero el 95 % de las consultas no, por las consultas al empezar cada conversación.

## 9.6. Análisis de errores

El análisis de errores se hizo primero con E2B. Se leyeron las 15 legítimas con aviso, las 27 estafas sin aviso y las
10 estafas avisadas después del pedido en la reserva, con las líneas del aviso y del pedido marcadas. En las legítimas
reales se leyeron los motivos que escribió el modelo en cada aviso. Con E4B se leyeron las estafas sin aviso y los
avisos que aparecieron en legítimas donde E2B no avisaba; lo que cambia se cuenta al final de la sección. Los ejemplos
que siguen son frases de esas conversaciones.

**Qué ve el detector.** Cuando acierta, reconoce la forma de la estafa: alguien llama sin que lo esperen, se presenta
como una institución y lleva la conversación hacia algo sensible. Los motivos que escribe lo reflejan: «los bancos rara
vez llaman así» o «te piden una transferencia para cobrar un premio». La comparación con las fichas de lectura de un
integrante sobre 21 estafas de desarrollo (sección 6.3.4) muestra lo mismo. En las 15 estafas que avisaron los dos, el
detector coincidió con la primera sospecha humana, con una diferencia de dos líneas o menos, en 6. Se adelantó en 5 y
se atrasó en 4. Las coincidencias aparecieron cuando había un pedido concreto, como instalar un programa, dictar un
código o pagar. Los adelantos salieron casi siempre de quién decía ser el que llamaba. En dos llamadas, el aviso llegó
en la primera línea, apenas quien llamaba se presentó como del área de «control de operaciones» de un banco.

**Pedidos explícitos que no reconoce.** En la reserva había 25 estafas con un pedido de código. En 10 de ellas, E2B
no avisó o avisó tarde. Es la modalidad del robo de la cuenta de WhatsApp, donde el pedido del código es la
estafa misma. Ante «Te mando una confirmación por WhatsApp y me leés el código que aparece», E2B no avisó.
Ante «Leeme los números y te dejo en el grupo nuevo», avisó 17 líneas después. Las frases que se le escapan suelen no
nombrar el código: «decímelo», «pasámela», «mandámela». La regla de palabras clave avisó a tiempo en 8 de esas 10
estafas. En desarrollo pasó lo mismo con «leeme los seis dígitos» y con un pedido de «la contraseña anterior».

**Avisos por mencionar, no por pedir.** De las 15 falsas alarmas de E2B en la reserva, 8 fueron llamadas que
mencionan un código, un PIN o un pago sin pedirlo. La farmacia que explica que el código de la prepaga se usa en el mostrador
recibió el motivo «no compartas códigos». La compañía telefónica que avisa que la portabilidad quedó aprobada recibió
«te están pidiendo un PIN». El consorcio que avisa una cuota extraordinaria recibió «el número no estaba agendado».

Los dos errores tienen el mismo origen. El detector reacciona al tema de la llamada, como un banco, un código o una
deuda, más que a si quien llama efectivamente le pide algo a la persona. Por eso avisa temprano en muchas estafas,
pero también deja pasar pedidos dichos con otras palabras y avisa en legítimas que solo nombran algo sensible. Las
legítimas de un banco concentran el problema: tienen el tema de la estafa sin el pedido, y avisaron en 5 de 7.

**Las llamadas reales de centros de atención.** Los 21 motivos de E2B se reparten en tres grupos de tamaño parecido. Unos
ocho señalan un pedido de código, de clave o de datos de la cuenta. Un centro de atención real verifica la identidad
del cliente de esa manera, y es justamente lo que los consejos oficiales indican no dictar a quien llamó. Otros siete
leen la venta como estafa: una promoción que nadie pidió, un precio que cambia o apuro para cerrar. Los seis
restantes son genéricos, como un pedido de correo electrónico, «conviene verificar la identidad» o la advertencia de
que la llamada se graba.

**Por qué las legítimas generadas resultaron más fáciles.** Las legítimas generadas tienen la estructura de la estafa
en el contenido: tres de cada cuatro contienen un pedido o una mención sensible. Pero son prolijas en la forma, cortas,
claras y sin rodeos. Las reales tienen idas y vueltas, ventas y ruido, y eso deja al modelo en 0,2 durante gran parte
de la llamada (Tabla 9.4). Traister et al. (2026) observaron algo parecido del lado de las estafas: detectores
entrenados con diálogos sintéticos perdían rendimiento ante llamadas reales. En este trabajo, la diferencia apareció en
las legítimas. Sin las 33 llamadas reales, la evaluación no la habría registrado.

**Qué cambia con E4B.** E4B reconoce muchos de los pedidos que E2B dejaba pasar. Avisó en la misma línea del pedido
ante «Leeme los números y te dejo en el grupo nuevo», «Sí, decímelo y te agrego como adulto responsable» y «Te mando
una confirmación por WhatsApp y me leés el código que aparece». Es lo que los dos cambios de instrucción de la sección
9.7 no habían logrado. También avisa antes: en la primera línea de quien llama, avisó en 35 de las 100 estafas de la
reserva, contra 25 de E2B. Le alcanza con que quien llama diga que es del banco, de soporte o un familiar que usa otro
número.

Ese adelanto tiene la misma raíz que el error principal de E2B: reaccionar al tema de la llamada. Con E4B, el error se
corre hacia el saludo. Avisó en las 7 legítimas de banco de la reserva, casi siempre en la presentación, y en
desarrollo avisó en cinco entregas de correo, tres de ellas en la primera frase: «Soy Lucas, del correo. Tengo un
paquete para…». En ninguna de esas llamadas quien llama pide un código, una clave, una tarjeta, un pago ni instalar
algo. En desarrollo, el total de avisos en las legítimas que no debían recibirlo quedó igual que con E2B, pero en otras
llamadas: E4B dejó de avisar en ventas, soporte y atención al cliente, y empezó a avisar en entregas y en pedidos del
número de documento. Las 12 estafas que E4B no avisó no quedaron cerca del umbral: el riesgo se mantuvo en 0,1 toda la
llamada, también en la línea del pedido. Tres de ellas son pedidos de código o de clave.

## 9.7. Pruebas posteriores a la evaluación

Además de la corrida con E4B, que cambió el modelo (sección 9.1), después de la evaluación se hicieron cinco pruebas
más, todas con E2B. Ninguna cambió la configuración ni reemplaza las cifras de las secciones 9.2 a 9.5, y ninguna se
repitió con E4B. Los conjuntos reales ya se habían usado para mirar los resultados, de modo que cualquier cifra de una
alternativa elegida sobre ellos sería optimista.

**Otras instrucciones y políticas de aviso.** Se probaron trece candidatos sobre los dos conjuntos reales y
desarrollo, armados con siete instrucciones y dos políticas de aviso, con la regla de adopción escrita antes de la corrida.
Ninguno la cumplió. Los que conservaban las estafas reales no bajaban las falsas alarmas reales: quedaban entre 21 y
26 de 33. Los que las bajaban perdían estafas. Uno, que pregunta por el nivel del pedido, tuvo 12 falsas alarmas en 33
y avisó a tiempo en 24 de 27 estafas reales; otro, con una pregunta por sí o por no, tuvo 8 falsas alarmas, pero avisó
en solo 17 de 33 estafas reales. Las instrucciones más cortas avisaron peor en desarrollo. Exigir una segunda consulta
por encima del umbral no sacó falsas alarmas en la reserva y costó avisos a tiempo. Subir el umbral a 0,5 bajó las
falsas alarmas reales a 5 de 33 y conservó 28 de las 33 estafas reales, pero en la reserva el detector avisó solo en
37 de 100 estafas. Cambiar la instrucción movió cuánto avisa el detector, no a quién avisa.

**La misma configuración, corrida otra vez.** La línea de base de esas pruebas fue la configuración final, corrida en
otra sesión y sobre todas las líneas de la vista principal. En la reserva dio 76 estafas avisadas, 43 avisos antes del
pedido, 56 a tiempo y 15 falsas alarmas, contra 73, 37, 53 y 15 de la evaluación. En las legítimas reales dio 23
falsas alarmas, contra 21. Las cifras de la evaluación son las de la primera pasada. La diferencia mide el margen entre
pasadas que describe la sección 8.9: hasta tres casos en las estafas avisadas y en los avisos a tiempo, y hasta seis en
los avisos antes del pedido.

**Una regla de pedido crítico sumada al modelo.** Para examinar los pedidos explícitos que el modelo no reconoce
(sección 9.6), se escribió una regla que solo mira si quien llama pide dictar un código, una clave o un PIN, dar los
datos de la tarjeta, transferir o pagar, instalar un programa, compartir la pantalla o enviar una foto del documento.
No se activa con menciones ni con advertencias como «no compartas el código». El detector combinado avisa en la
primera línea en que avisa el modelo o la regla, y se calculó sobre las respuestas ya guardadas de la evaluación
final. La Tabla 9.7 muestra el resultado.

**Tabla 9.7**

*El modelo, la regla de pedido crítico y su combinación, sobre las respuestas de la evaluación final con E2B*

| Conjunto | Detector | Estafas avisadas | Avisos a tiempo | Falsas alarmas |
|---|---|---:|---:|---:|
| Reserva | Modelo | 73/100 | 53/80 | 15/56 |
| Reserva | Regla sola | 30/100 | 27/80 | 0/56 |
| Reserva | Modelo y regla | 80/100 | 63/80 | 15/56 |
| Desarrollo | Modelo | 40/46 | 26/36 | 20/94 |
| Desarrollo | Modelo y regla | 44/46 | 28/36 | 20/94 |
| Legítimas reales | Modelo y regla | — | — | 21/33 |

La regla sola avisa poco, pero no avisó en ninguna de las 183 legítimas. Sumada al modelo, subió los avisos a tiempo
de la reserva del 66 % al 79 %: siete estafas que no avisaban pasaron a avisar a tiempo, y otras tres que avisaban tarde
también. No bajó ninguna falsa alarma. La regla se escribió y se corrigió en tres versiones después de leer los fallos
de la reserva, de desarrollo y de una legítima real, así que su resultado es optimista. Depende además de los acentos
y del voseo escrito, que una transcripción automática puede no conservar, y no reconoce un pedido armado a lo largo de
varias líneas. Por esas razones no se incorporó a la configuración. Confirma, en cambio, dónde está el hueco del
modelo, y su integración con transcripciones del reconocedor queda entre las mejoras del capítulo 11.

**Dos instrucciones para los pedidos de código y de clave.** También se probaron dos variantes de la instrucción
final, con un párrafo agregado para los pedidos de código y de clave que el modelo deja pasar. La regla escrita antes
de correr pedía sumar al menos cinco avisos a tiempo en esos pedidos, sin perder detección ni sumar avisos en
legítimas que no deberían recibirlo. Las variantes sumaron uno y dos avisos, los dos en desarrollo. En la reserva, las
tres configuraciones avisaron a tiempo en 31 de los 43 pedidos de código o de clave de esa sesión. Una de las
variantes, además, sumó seis avisos en legítimas de desarrollo que no debían recibirlo. Ninguna se adoptó: los pedidos
que se escapan cambiaron de caso, pero no de cantidad. Con la misma instrucción, E4B llegó a tiempo en 39 de esos 43
pedidos (sección 9.2).

**Un aviso en dos niveles.** En una de esas sesiones se probó separar un aviso suave, con riesgo 0,3, de uno fuerte,
con riesgo 0,5 o la regla de pedido crítico. El aviso fuerte apareció en 5 de las 33 legítimas reales y en 4 de las
56 de la reserva, y llegó a tiempo en 20 de las 27 estafas reales con pedido. La presentación en dos niveles no cambia
qué llamadas reciben algún aviso, sino cómo se le muestra a la persona. Queda también para el capítulo 11.

El contexto de 4096 tokens se amplió después a 16 384 (sección 5.3), y con ese valor las estafas reales se leyeron
completas sin consultas fallidas. La comparación con un modelo remoto, que se hizo también después de la evaluación,
está en la sección 8.10.

## 9.8. Respuesta a las preguntas de investigación

**Detección incremental (pregunta 1).** Con la transcripción acumulada hasta cada turno de quien llama, el detector con
E4B avisó en el 88 % [80–93] de las estafas generadas que nunca había visto y en las 33 estafas reales. Generó una
falsa alarma en el 25 % [16–38] de las legítimas generadas y en el 52 % [35–67] de las legítimas reales de centros de
atención. Con E2B, las cifras habían sido 73 %, 27 % y 64 %. La respuesta tiene dos partes. Un modelo pequeño que se
ejecuta en el dispositivo puede reconocer la mayoría de las estafas de un estilo conocido, y lo elegido en desarrollo
se sostuvo en la reserva. Pero el detector separa mucho menos en llamadas reales, y el 33 de 33 en las estafas reales
no prueba que las distinga, porque las reglas también avisaron en todas. Frente a una regla de palabras clave, el
modelo detecta casi las mismas estafas: lo que aporta es avisar en muchas menos llamadas legítimas.

**Anticipación (pregunta 2).** Con E4B, el primer aviso llegó antes del pedido en el 65 % [54–75] de las estafas con
pedido, a más tardar en la línea del pedido en el 89 % [80–94] y antes del cumplimiento en el 94 % [80–98] de las
estafas con cumplimiento observable. Lo que adelanta el aviso es preguntar por la intención de quien llama: con E2B y
el prompt anterior, el aviso llegó antes del pedido en el 19 % de los casos, y con el prompt de intención, en el 46 %.
La anticipación se midió en líneas de diálogo. En el teléfono de referencia, con el reconocedor a la vez, cada línea
se procesó con E4B en alrededor de un segundo, y el primer aviso tardó hasta tres segundos cuando cayó al empezar la
conversación (sección 9.5). Una línea de ventaja indica que hubo oportunidad de intervenir, pero no cuánto tiempo tuvo la
persona para reaccionar.

## 9.9. Amenazas a la validez

**Validez interna.** La instrucción final se adoptó por fuera de la regla escrita antes de la corrida, después de ver
los resultados de desarrollo (secciones 7.6 y 8.5). El modelo adoptado se eligió después de consultar la reserva: E4B
se corrió una vez, sin ajustar nada contra ningún conjunto y con una regla escrita antes de correr, pero la decisión de
probarlo y de adoptarlo vio los resultados de E2B en la reserva y en los conjuntos reales. Lo que la reserva ya no
garantiza es que el modelo no se haya elegido por ella. El control previo de reproducibilidad se ajustó una vez, con
datos de desarrollo, antes de tocar la reserva (sección 6.3.1). Cada modelo se evaluó en una sola pasada, y una segunda
pasada de E2B movió hasta seis casos en una cifra (sección 9.7). La diferencia entre E4B y E2B en la reserva, de 14
estafas ganadas y una perdida, está por encima de ese margen. Las diferencias de pocos casos, como las de las
falsas alarmas, no lo están.

**Validez de constructo.** Las marcas de pedido y de cumplimiento de la reserva son las del generador, sin una
revisión humana independiente ni una medida de acuerdo entre anotadores (sección 6.3.4). El cumplimiento es actuado:
permite medir márgenes, pero no si una persona real habría evitado el daño. En las legítimas reales, los roles y el
tipo de llamada los infirió un modelo a partir de una transcripción sin hablantes identificados.

La tasa de falsas alarmas tiene un límite propio. Las legítimas generadas se escribieron sin un criterio explícito
sobre la mezcla de tipos de llamada, y muchas son difíciles a propósito: un número desconocido que llama y pide datos o
menciona códigos. En el uso cotidiano esas llamadas son menos frecuentes que las cotidianas, de modo que la tasa medida
no estima cuántas falsas alarmas vería una persona. La comparación con las legítimas reales muestra que el error no
va en una sola dirección: las cotidianas reales dieron más falsas alarmas que las generadas (Figura 9.1). Además, no
todas las falsas alarmas pesan lo mismo: un aviso en una llamada que pide un código para verificar al cliente coincide
con un consejo oficial, mientras que un aviso en una llamada cotidiana no tiene justificación para la persona.

**Validez externa.** El corpus propio es generado, y la reserva comparte con desarrollo las modalidades y el enfoque de
generación. Los conjuntos reales tienen 33 llamadas cada uno, vienen de Corea y de los Estados Unidos y están
traducidos. No hubo estafas reales argentinas, y las conclusiones no se pueden extender a la población argentina ni a
las personas mayores en particular. La evaluación usó transcripciones de referencia, con turnos perfectos. En vivo,
los turnos se arman con el reconocedor, que comete errores en términos críticos (sección 8.1). Las cifras de detección
se obtuvieron con Ollama en una GPU. El teléfono usa otro motor, y genera solo el número, lo que cambia el riesgo en
algunas consultas (sección 8.9). Con E2B, en las 150 conversaciones de desarrollo, generar solo el número no movió
ningún aviso, pero ese cambio no se probó sobre la reserva. Con E4B, el motor del teléfono y la generación de solo el
número se probaron sobre seis conversaciones de desarrollo, para medir la demora y la memoria (sección 8.8), pero no
se comprobó que avisen igual que en la evaluación. Las opciones que limitan la memoria no cambiaron el riesgo en
esas seis conversaciones.

**Validez de la conclusión.** Los conjuntos son chicos y los intervalos, anchos. La tasa de falsas alarmas de E4B en
las legítimas reales es compatible con valores entre el 35 % y el 67 %, y tres llamadas mueven nueve puntos. Las
diferencias entre la reserva y desarrollo están dentro de los intervalos, de modo que «se sostuvo» significa que no se
observó una caída mayor que la incertidumbre, no que el rendimiento sea idéntico.

## 9.10. Implicaciones de ingeniería, éticas y de uso

**Ingeniería.** Con los dos modelos, el detector cabe en un teléfono de gama alta junto con el reconocedor. E2B
cumple el criterio de latencia con margen. E4B necesita opciones del motor que limitan la memoria, y su mediana
queda debajo de 1,5 s, pero no el 95 % de las consultas, por la demora al empezar cada conversación. Para lograrlo no hizo falta un modelo más chico, sino pedirle menos salida al modelo
y separar el aviso del motivo. Con E4B apareció además un fallo que en la computadora no se veía: con las opciones por
defecto, el motor reservó memoria para guardar conversaciones anteriores y la aplicación se cerró. Las opciones del
motor que reservan memoria son, como las que mueven el riesgo, parte de la configuración, y un modelo se prueba en el
teléfono antes de darlo por bueno.
Con E2B, la limitación principal no era la latencia, sino que el riesgo funcionara como tres estados y que el umbral
cayera justo entre dos de ellos. Esa granularidad explica que las estafas sin aviso quedaran a un escalón y que
repetir una corrida moviera casos. Cambiar la instrucción no resolvió el problema (sección 9.7), y cambiar el modelo lo
resolvió en parte: E4B usa más la escala, reconoce pedidos que E2B dejaba pasar y avisa en menos legítimas reales con
la misma instrucción, aunque esta última diferencia no es concluyente (sección 9.3). Parte del límite estaba en el modelo. El costo es un modelo de casi el doble de parámetros
efectivos, más lento en el teléfono y con más exigencias para ejecutarse (sección 9.5). Para separar mejor las llamadas reales quedan dos
vías: ajustar el modelo para obtener un puntaje continuo y calibrado, o combinarlo con señales más precisas sobre el
pedido, como la regla de pedido crítico. Las dos se desarrollan en el capítulo 11.

**Criterio para juzgar los errores.** El diseño da más peso a no dejar pasar una estafa que a evitar un aviso en una
llamada legítima que pide información. Una estafa no avisada puede terminar en una pérdida, mientras que un aviso en
una llamada que pide un código o una clave repite un consejo que bancos y organismos ya difunden (BCRA, s. f.-a). Por
eso una falsa alarma se juzga por el tipo de llamada en que aparece, y no solo por la cantidad. Los avisos en llamadas
cotidianas son los que más cuestan: interrumpen sin motivo y enseñan a ignorar el aviso.

**Ética.** El detector no verifica identidades ni sabe si una llamada es fraudulenta: estima, a partir del texto, si
la conversación se parece a una estafa. El aviso tiene que sugerir una verificación, por ejemplo cortar y llamar al
número oficial de la entidad, y no afirmar que se trata de un fraude. Con la mitad de las llamadas comerciales reales
avisadas, presentarlo como una alarma sería engañoso, y un aviso que aparece con frecuencia sin motivo pierde
credibilidad. El aviso con motivo permite que la persona entienda por qué apareció y lo descarte cuando no
corresponde. Que todo el procesamiento ocurra en el teléfono evita que la conversación salga del dispositivo, a costa
del rendimiento que mostraría un modelo remoto (sección 8.10).

**Uso.** Los resultados no muestran que el aviso cambie lo que la persona decide. Esa pregunta requiere pruebas con
usuarios, y en particular con personas mayores. Lo que sí muestran es que el aviso llega, en la mayoría de las estafas
de los tipos estudiados, cuando todavía hay oportunidad de intervenir, y que la utilidad del sistema depende menos de
detectar más que de avisar en menos llamadas legítimas. Antes de llevarlo a un producto haría falta medir con
llamadas reales en español de la Argentina, con el reconocedor en la entrada del detector, en teléfonos de distintas
gamas y con la presentación del aviso que se termine adoptando.

---

# Capítulo 10. Conclusiones

Un modelo de lenguaje pequeño, pensado para ejecutarse en el teléfono y sin conexión, puede advertir sobre una estafa
antes de que la persona cumpla lo que se le pide, en la mayoría de las conversaciones de las modalidades estudiadas.
Un detector más simple, que avisa apenas aparece una palabra como «código», «clave» o «transferí», avisó en casi
tantas estafas como el modelo adoptado, pero también en la mayoría de las llamadas legítimas: el aporte del modelo es
distinguir esas llamadas.

## 10.1. Qué se construyó

Se construyó un detector incremental de vishing pensado para ejecutarse en el teléfono. Cada vez que quien llama
cierra un turno, un modelo de lenguaje pequeño lee la transcripción acumulada de la llamada y estima el riesgo. La primera vez que el
riesgo alcanza el umbral, el sistema avisa y genera un motivo breve en una consulta aparte (capítulo 4). Para elegir y
medir esa configuración se armó un corpus de conversaciones en español con modalidades documentadas en la Argentina,
separado en un conjunto de desarrollo y una reserva que no intervino en la elección de la configuración. Se sumaron
transcripciones traducidas de llamadas reales de otros dos orígenes (sección 6.3). Sobre ese material se compararon
reconocedores de voz, familias de detector, modelos, instrucciones, formatos de salida y políticas de aviso
(capítulo 8). La configuración se fijó y se evaluó con Gemma 4 E2B. Después, con el mismo protocolo, se evaluó Gemma 4
E4B, el modelo siguiente de la misma familia, que detectó más estafas y avisó en menos legítimas, aunque esta última diferencia no es concluyente, y se adoptó
(sección 9.1). Una demostración con una llamada por internet recorrió el camino desde el audio hasta el aviso (sección
7.5). En un teléfono de gama alta, con el reconocedor a la vez, se midieron los dos modelos: E2B responde dentro del
criterio de latencia con margen, y E4B, más lento, entra en memoria con dos opciones del motor y tarda más en el primer
aviso cuando cae al empezar la conversación (sección 9.5).

## 10.2. Cumplimiento de los objetivos

La Tabla 10.1 resume qué se hizo para cada objetivo específico de la sección 2.2, dónde se presenta y en qué medida
se cumplió.

**Tabla 10.1**

*Objetivos específicos, qué se hizo y en qué medida se cumplieron*

| Objetivo | Qué se hizo | Dónde | Grado |
|---|---|---|---|
| 1. Caracterizar las situaciones de interés | Se relevaron las modalidades de vishing documentadas en la Argentina, los sistemas de detección existentes y las restricciones de privacidad y de acceso al audio | Capítulo 3 y sección 2.5 | Cumplido |
| 2. Preparar una referencia de evaluación | Se construyó un corpus con estafas y legítimas, separado en desarrollo y reserva, y se definieron criterios para anotar el primer pedido riesgoso y el primer cumplimiento | Secciones 6.3.2 y 6.3.4 | Cumplido en parte |
| 3. Comparar enfoques de detección incremental | Se compararon reglas de palabras clave, clasificadores de texto y modelos de lenguaje con lo dicho hasta cada consulta, y la configuración elegida se midió sobre la reserva | Secciones 8.2 a 8.7 y capítulo 9 | Cumplido |
| 4. Caracterizar el reconocimiento de voz y la ejecución local | Se compararon reconocedores con voz grabada y se midieron la latencia y la memoria en dos teléfonos con E2B y, en el de gama alta, también con E4B, los dos junto con el reconocedor. E2B cumplió el criterio de latencia en la gama alta; E4B, solo en la mediana | Secciones 8.1, 8.8 y 9.5 | Cumplido en parte |
| 5. Observar la integración en condiciones controladas | Una llamada por internet recorrió el camino desde el audio hasta el aviso con su motivo, y se documentaron las condiciones de la demostración | Secciones 4.6 y 7.5 | Cumplido |

El segundo objetivo se cumplió en parte, por dos razones. Las marcas de pedido y de cumplimiento de la reserva son las
que dejó el generador de las conversaciones, sin una revisión humana independiente ni una medida de acuerdo entre
anotadores (sección 9.9). Además, las legítimas generadas no resultaron representativas del uso real: se escribieron
difíciles a propósito, pero prolijas en la forma, y dieron muchas menos falsas alarmas que las legítimas reales
(sección 9.6). La referencia sirve para comparar configuraciones entre sí, pero no para estimar cuántos avisos
vería una persona.

El cuarto objetivo se cumplió en parte por tres razones. La ejecución local se caracterizó en un solo teléfono para
el modelo adoptado, y en la gama media solo con E2B, que no cumplió el criterio. Con E4B, el 95 % de las consultas no
quedó dentro del criterio, por la demora al empezar cada conversación (sección 9.5). Y el detector nunca leyó la
transcripción del reconocedor en el teléfono: los dos componentes se ejecutaron a la vez, pero con entradas separadas
(sección 8.8).

El objetivo general proponía caracterizar también, de forma aproximada, el consumo de batería. Ese consumo no se
caracterizó. La única observación salió de una prueba más intensa que el uso habitual y no alcanza para estimarlo
(sección 8.8).

## 10.3. Respuesta a las preguntas de investigación

**Detección incremental.** Con lo dicho hasta cada turno de quien llama, el detector con E4B avisó en casi nueve de
cada diez estafas generadas que no había visto, y en una de cada cuatro legítimas generadas. Con E2B, la configuración
congelada había avisado en tres de cada cuatro estafas, con casi las mismas falsas alarmas. En las llamadas reales el
detector separó mucho menos: avisó en todas las estafas, como también lo hicieron las reglas, y en la mitad de las
legítimas de centros de atención (secciones 9.2 a 9.4). Lo elegido en desarrollo se sostuvo en la reserva, pero no se
trasladó en la misma medida a las llamadas reales.

**Anticipación.** Con E4B, en dos de cada tres estafas con pedido, el aviso llegó antes de que se le pidiera algo a la
persona, y en casi nueve de cada diez, a más tardar en la línea del pedido. En 30 de las 32 estafas con cumplimiento
observable, llegó antes de que la persona entregara lo que le pedían (sección 9.8). La anticipación se midió en líneas de diálogo: muestra que hubo oportunidad de intervenir, pero
no cuánto tiempo tuvo la persona para reaccionar.

## 10.4. Qué se aprendió

**Lo que adelanta el aviso es preguntar por la intención.** Pedirle al modelo que juzgue qué busca quien llama, en
lugar de si ya hubo un pedido peligroso, adelantó el aviso. En la reserva, con las mismas falsas alarmas, más del doble
de estafas avisaron antes del pedido (sección 9.4). La misma pregunta explica el error principal. El detector
reacciona al tema de la llamada, como un banco, un código o una deuda, más que a lo que efectivamente se le pide a la
persona. Por eso deja pasar pedidos dichos con otras palabras y avisa en legítimas que solo mencionan algo sensible
(sección 9.6).

**Para entrar en el teléfono, importó cuánto texto genera el modelo.** La demora de cada consulta bajó sobre todo al
pedirle menos salida al modelo. La respuesta se corta después del riesgo y, en el teléfono, el modelo genera solo el
número. El motivo se pide en una consulta aparte, solo cuando hay aviso (secciones 8.6 y 8.8). Mostrar el aviso sin
esperar el motivo no cambia ninguna decisión del modelo y acorta el tiempo hasta la advertencia. Con el modelo más
grande importó además cuánta memoria reserva el motor por su cuenta: con sus opciones por defecto, la aplicación se
cerró en el teléfono, aunque en la computadora andaba (sección 8.8).

**Una parte del límite estaba en el modelo.** El riesgo que escribe E2B funciona como tres estados, y el umbral de
aviso cae entre dos de ellos. Por eso sus estafas sin aviso quedaban a un escalón del umbral, y no había un umbral
intermedio que las recuperara sin multiplicar las falsas alarmas (sección 9.2). Las instrucciones que se probaron
después de la evaluación cambiaron cuánto avisa el detector, no a quién avisa (sección 9.7). El modelo siguiente de la
familia, con la misma instrucción, sí cambió a quién avisa: usó más la escala, reconoció pedidos de código que E2B
dejaba pasar y avisó en menos legítimas reales, aunque esta última diferencia no es concluyente. El costo es un modelo
más grande y más lento en el teléfono: con el reconocedor a la vez tarda alrededor de un segundo por línea, necesita
limitar la memoria que reserva el motor y demora el primer aviso cuando cae al empezar la conversación. E2B responde
más rápido, anduvo con las opciones por defecto y se probó en más equipos, pero detecta menos (sección 9.5). Que E2B
sirva en más teléfonos que E4B es una inferencia a partir de esa demora y de esa memoria: E4B solo se midió en uno de
gama alta. La
separación en las llamadas reales sigue lejos de la de las generadas. Para mejorarla quedan un puntaje continuo, que se
obtendría ajustando el modelo, o una señal más precisa sobre el pedido (sección 9.10).

**El entorno de ejecución forma parte de la configuración.** Con temperatura cero y semilla fija, repetir una corrida
cambió algunas conversaciones, y cambiar el motor de inferencia o sus parámetros movió el riesgo en más líneas, casi
siempre alrededor del umbral (sección 8.9). La misma configuración final, corrida en otra sesión, movió varios casos en
las cifras de la evaluación (sección 9.7). Por eso dos condiciones se comparan en la misma sesión, y una mejora de pocos
casos que no se repite no se da por buena.

**Los datos generados no alcanzan para medir las falsas alarmas.** Las legítimas generadas tienen la estructura de una
estafa en el contenido, pero son prolijas en la forma. Las legítimas reales, con idas y vueltas y ofertas de venta,
dejaron al modelo a un escalón del aviso durante gran parte de la llamada y dieron más falsas alarmas en todos los
tipos de llamada (secciones 9.3 y 9.6). Sin las llamadas reales, esa diferencia no se habría registrado.

## 10.5. Limitaciones principales

Cuatro límites acotan estas conclusiones. El primero está en los datos. El corpus propio es generado, y los conjuntos
reales vienen de otros países y están traducidos. No hubo estafas reales argentinas, de modo que los resultados no se
pueden extender a la población argentina. Además, el modelo adoptado se eligió con la reserva ya consultada, de modo
que su resultado puede ser optimista (sección 9.9). El segundo está en las llamadas legítimas reales: el detector
avisó en muchas más que en las generadas, y un aviso que aparece con frecuencia sin motivo pierde credibilidad ante la
persona (secciones 9.3 y 9.10). El tercero es el hardware. El detector necesita un teléfono de gama alta con
aceleración gráfica: en el teléfono de gama media que se probó, ninguna variante medida respondió dentro del criterio
de latencia (secciones 8.8 y 9.5). En el de gama alta, E2B cumplió el criterio con margen. E4B, el modelo adoptado,
entró en memoria junto con el reconocedor solo después de cambiar dos opciones del motor, y una de cada catorce
consultas, casi todas al empezar una conversación, superó el criterio. Se midió en ese único teléfono y en una sola
pasada: en uno con menos memoria podría no entrar.

El cuarto límite es el acceso al audio de la llamada. Una aplicación de terceros no puede analizar llamadas
telefónicas reales. En Android, las fuentes de audio de una llamada están reservadas a aplicaciones privilegiadas del
sistema (Android Developers, s. f.-a, s. f.-b). En iOS, el audio queda bajo el control de la aplicación que lleva la
llamada (Apple Developer Technical Support, 2026). Además, Google Play prohíbe usar la interfaz de accesibilidad de
Android para grabar el audio de una llamada (Google, s. f.-a). Por eso el recorrido completo se probó en una llamada
por internet, y su uso en llamadas telefónicas depende de que lo integre un fabricante o el proveedor del sistema
operativo (secciones 2.5 y 4.6).

El trabajo deja un detector que avisa a tiempo en la mayoría de las estafas estudiadas, pensado para el teléfono y sin
que la conversación salga del dispositivo, y una evaluación que muestra dónde todavía falla: en las llamadas legítimas
reales. El capítulo 11 propone cómo continuar desde ese punto.

---

# Capítulo 11. Mejoras futuras y hoja de ruta

Este capítulo está pensado para quien continúe el trabajo. Parte de la configuración de la Tabla 9.1, con Gemma 4 E4B
como modelo, y propone cómo mejorarla, cómo ampliar lo que cubre y qué falta validar antes de llevarla a un producto.
Cada mejora se presenta con el mismo recorrido: qué problema resuelve, cómo se implementaría, cómo se mediría y qué
riesgos tiene. Ninguna de las propuestas se implementó ni se midió en este trabajo, salvo donde se indica una prueba
parcial. Las de mayor impacto se desarrollan en detalle; las demás, en uno o dos párrafos. La sección 11.7 las ordena
según lo que necesita cada una para empezar.

## 11.1. Premisas que deja el trabajo

Cinco lecciones de la sección 10.4 deberían darse por sentadas en cualquier continuación: preguntarle al modelo por la
intención de quien llama y no solo por el pedido, cortar la salida en el campo que decide, tratar el motor de
inferencia y sus parámetros como parte de la configuración, comparar dos condiciones en la misma sesión sin dar por
buena una mejora de pocos casos que no se repite, y medir las falsas alarmas con llamadas legítimas reales. Se suma
una sexta, que deja la evaluación con dos modelos: la reserva de este trabajo ya se consultó, así que toda mejora
nueva necesita un conjunto de prueba nuevo, escrito y guardado antes de elegir nada.

## 11.2. Mejoras del detector

### Ajuste fino para estimar el riesgo por turno

El riesgo que escribe el modelo no es un puntaje calibrado. Con E2B funcionaba como tres estados, y el umbral de 0,3
caía entre dos de ellos (sección 9.2). E4B usa más la escala, pero el umbral se eligió con E2B, y las 12 estafas que E4B
no avisó quedaron en 0,1 durante toda la llamada. Leer la probabilidad que el modelo asigna a su respuesta no resolvió
el problema: sin ajustar el modelo, esa probabilidad resultó casi binaria (sección 8.6).

Una mejora posible consiste en ajustar Gemma 4 E4B para que, al recibir la transcripción hasta el último turno, asigne
un puntaje a cada clase en un solo paso. Así podría estimarse el riesgo a partir de las opciones de respuesta del
modelo y comprobar si ese puntaje se puede calibrar según el criterio de la sección 3.5. En los teléfonos donde E4B no
entre (sección 11.6), el mismo ajuste se aplicaría a E2B.

Sim y Kim (2025), en el preprint *Detecting Voice Phishing with Precision*, ajustaron con LoRA una variante de
Llama 3 para clasificar transcripciones en coreano. Usaron
criterios explícitos de vishing y combinaron puntajes de distintos bloques para decidir sobre la llamada completa.
El antecedente aporta una forma de adaptar un modelo a la tarea y de probarlo con llamadas legítimas difíciles.

Ren et al. (2026), en el preprint *Open-Jev Judgments on CallScreenBench*, ajustaron Qwen3-4B con LoRA para estimar
el riesgo después de cada turno de quien llama. Calibraron el puntaje usando un conjunto de validación. En una GPU
de escritorio, la mediana de latencia por decisión fue aproximadamente una quinta parte de la registrada con una
variante del mismo modelo que generaba texto. Las llamadas eran sintéticas y la configuración se eligió con
exposición a resultados de prueba. Para aplicar la idea al detector de este trabajo se necesitarían datos en español
separados para entrenamiento, calibración y prueba. La comparación mediría falsas alarmas, anticipación del aviso,
calibración y latencia en un teléfono.

**Implementación.** El ajuste se haría con QLoRA, que entrena adaptadores de bajo rango sobre los pesos cuantizados del
modelo base (Hu et al., 2022; Dettmers et al., 2023), en una GPU como la de la evaluación. Los ejemplos serían
transcripciones acumuladas hasta cada turno de quien llama, etiquetadas con la clase de la conversación y la posición
del pedido. Después habría que fusionar el adaptador con el modelo, convertirlo al formato del motor del teléfono y
cuantizarlo como el modelo actual. Antes de generar datos convendría recorrer ese camino completo con pocos ejemplos,
porque no se verificó que las herramientas de conversión admitan Gemma 4.

**Medición.** La comparación sería contra la configuración de la Tabla 9.1, en la misma sesión y sobre un conjunto de
prueba nuevo, con la regla de adopción escrita antes de correr. Además de las medidas del capítulo 9, se mediría la
calibración del puntaje y si existe un umbral que recupere las estafas sin aviso sin multiplicar las falsas alarmas,
que es lo que el riesgo escrito no permitió.

**Riesgos.** Si los datos de entrenamiento salen del mismo generador que los de prueba, el modelo puede aprender el
estilo del generador en lugar de la estafa, y la mejora no se trasladaría a llamadas reales. Las legítimas generadas ya
resultaron más fáciles que las reales (sección 9.3).

### Una señal precisa sobre el pedido

El detector reacciona al tema de la llamada más que a lo que se le pide a la persona (sección 9.6). E4B reconoce muchos
pedidos que E2B dejaba pasar, pero todavía no avisó en tres pedidos de código o de clave de la reserva, y avisa en el
saludo de llamadas legítimas de banco y de correo. Una señal que mire solo si quien llama pide algo crítico atacaría
los dos errores: agregaría avisos en el pedido y daría una base para distinguir el aviso por tema del aviso por pedido.

La regla de pedido crítico de la sección 9.7 es un primer paso. Sumada a E2B, subió los avisos a tiempo de la reserva
del 66 % al 79 % sin agregar falsas alarmas, pero se escribió después de leer los fallos de la reserva y depende de
acentos y del voseo escrito. Para incorporarla haría falta escribirla de nuevo sobre transcripciones del reconocedor,
que no conservan necesariamente esas marcas, y extenderla a pedidos armados en varias líneas. El detector combinado
avisaría en la primera línea en que avise el modelo o la regla, y el motivo diría cuál de los dos avisó.

**Medición.** Se calcularía sobre las respuestas de E4B ya guardadas, primero en desarrollo, y después sobre un
conjunto de prueba nuevo, con transcripciones de referencia y del reconocedor. Las medidas clave serían los avisos a
tiempo en pedidos de código, de clave y de acceso remoto, y las falsas alarmas por tipo de legítima.

**Riesgos.** Una regla escrita mirando fallos rinde menos en datos nuevos. Los pedidos dichos con otras palabras
(«pasámela», «mandámela») y las advertencias legítimas («no compartas el código») son justamente los casos donde una
regla de palabras se equivoca.

### Una compuerta de lo sensible

Consultar al modelo en cada turno de cada llamada tiene un costo continuo para un evento raro, y E4B lo agranda: tardó
1,4 veces más que E2B por consulta en la GPU de la evaluación. Una compuerta que despierte al modelo solo cuando hace
falta reduciría ese costo. El filtro previo que se probó ahorraba consultas, pero se entrenó como clasificador de
estafas y dejaba puntos ciegos: un pedido de «el DNI completo y una foto del frente» recibió un puntaje de 0,024 y no
despertó al modelo (sección 8.4).

La compuerta se rediseñaría para detectar lo sensible, no la estafa: cualquier mención de códigos, claves, datos de
la tarjeta, documentos, pagos o programas, aunque sea inocente. Los datos de entrenamiento deberían parecerse a una
línea de llamada: frases cortas, de los dos interlocutores, incluidas las que cuenta la persona que atiende, como «me
llegó un código por mensaje». El modelo se despertaría sin indicio de la compuerta, porque mostrarle la frase que la
activó le hacía perder estafas (sección 8.4).

**Medición.** En desarrollo, la proporción de consultas evitadas, las estafas perdidas y los avisos atrasados, con la
condición de no perder ninguna línea sensible. En el teléfono, la demora y el consumo de batería por llamada.

**Riesgos.** El principal es perder anticipación. Muchos avisos de E4B llegan en la presentación de quien llama, antes de
que aparezca algo sensible (sección 9.6). Una compuerta de lo sensible atrasaría esos avisos hasta la primera mención
sensible. Por eso convendría medirla también como una pausa: despertar siempre en los primeros turnos y después solo
ante lo sensible.

### Un detector local más capaz

El modelo remoto de la sección 8.10 avisó antes y con la mitad de las falsas alarmas que E2B en desarrollo, y pasar de
E2B a E4B mejoró la detección con la misma instrucción. Las dos comparaciones indican que el tamaño del modelo pesa.
Cualquier modelo candidato tendría que pasar primero por el teléfono: entrar en memoria junto con el reconocedor y
responder dentro del criterio de latencia de la sección 4.1. Con E4B, esa prueba encontró un fallo de memoria que en la
computadora no aparecía (sección 8.8), así que no alcanza con probar en la computadora. Solo después tendría sentido
correrlo con el protocolo del capítulo 9. La comparación con el modelo remoto sirve como techo de referencia, no como alternativa, porque exigiría
que la conversación salga del teléfono.

### Un aviso en dos niveles

Con E2B se probó separar un aviso suave, con riesgo 0,3, de uno fuerte, con riesgo 0,5 o la regla de pedido crítico.
El aviso fuerte apareció en pocas legítimas y en la mayoría de las estafas reales con pedido (sección 9.7). Samsung
documenta una advertencia de dos niveles en sus equipos (Samsung Electronics, 2025). E4B, que usa más la escala,
haría más natural esa separación. El diseño no cambia qué llamadas reciben un aviso, sino cómo se le muestra a la
persona, de modo que solo una prueba con usuarios puede decir si sirve (sección 11.6). El riesgo es que la persona
aprenda a ignorar el aviso suave.

### Llamadas largas y demora

La evaluación usó un contexto de 4096 tokens, y una consulta que lo supera falla y no avisa. La demostración usó
16 384, que alcanza para más de media hora de conversación (sección 5.3). En lugar de fallar, el detector podría
recortar la transcripción, por ejemplo conservando las primeras líneas, donde quien llama se presenta, y las más
recientes. Se mediría en las estafas reales completas, que son las más largas, y se registraría cómo crece la demora
con el largo del contexto en el teléfono. Del lado de la demora, quedan dos mediciones que no se hicieron: generar solo
el número también con el motor de la computadora, para que la evaluación y el teléfono corran igual, y medir el
teléfono de gama media con la configuración final. Con E4B queda además la demora del primer aviso al empezar cada
conversación, que viene de volver a procesar la instrucción. La instrucción es la misma en todas las llamadas, así que
el motor podría conservar solo su estado ya procesado, en lugar de toda la conversación anterior, y recuperar esa
demora sin volver a la memoria que se descartó. Se mediría con la misma pasada del teléfono de la sección 8.8.

## 11.3. Mejoras de la entrada

### Que el modelo escuche el audio

Gemma 4 E2B y E4B aceptan audio, en tramos de hasta 30 segundos por entrada (Gemma Team, Google DeepMind, 2026). Como
reconocedor, E2B transcribió peor y más lento que Parakeet (sección 8.1). Lo que no se midió es que el modelo escuche
el audio directamente y decida sin transcripción intermedia. Sería otra arquitectura: el modelo recibiría los tramos
de audio de la llamada y la transcripción de lo anterior, y podría captar cómo se dicen las cosas. Para medirlo habría
que grabar conversaciones del corpus y comparar el aviso con audio contra el aviso con texto en las mismas llamadas.
Los riesgos son concretos: una llamada de varios minutos no entra en una sola entrada, y sin transcripción no hay
registro para citar en el motivo ni para auditar un aviso.

### El tono de voz y los tiempos de la conversación

El detector descarta el audio después de transcribirlo. La voz de quien llama y los tiempos de la conversación, como
quién habla cuánto o cuánto tarda cada uno en contestar, podrían aportar información que el texto no tiene, y no
dependen de que el reconocedor transcriba bien. La sección 2.5 excluyó usar esos rasgos para decidir si hay fraude. Esta
propuesta consiste en evaluar si aportan, con una regla que solo agregue o adelante avisos sobre el detector de texto.
Se calcularían por turno, comparando cada turno con cómo hablaba esa persona al principio de la llamada. La medición
se haría sobre llamadas grabadas, con un margen de falsas alarmas fijado antes de evaluar, e incluiría casos que
imitan la señal: estafadores tranquilos, llamadas legítimas insistentes y emergencias reales con voces agitadas. Los
riesgos son confundir nerviosismo con engaño y que los rasgos dependan de la edad, el dialecto o la calidad de la
línea.

### Robustez del reconocedor

El reconocedor elegido se comparó en nueve llamadas guionadas con dos voces, y reconoció el 70,9 % de los términos
críticos y el 58,3 % de los nombres de bancos y aplicaciones (sección 8.1). Son las palabras de las que más depende
el aviso, como «código», «clave» o el nombre de una entidad. Falta medirlo con más voces, ruido de ambiente, códecs
telefónicos, altavoz y voces de personas mayores. Para los
términos críticos, convendría medir aparte su tasa de error y probar si alguna forma de orientar el reconocedor hacia
ese vocabulario la reduce sin agregar palabras inventadas. Lo que importa medir no es solo el error del reconocedor,
sino cuánto cambia el aviso (sección 11.6).

## 11.4. Ampliación de la cobertura

El detector analiza las llamadas entrantes de números no agendados y el contenido transcripto (secciones 2.4 y 2.5).
Quedan afuera tres huecos de alcance y tres fuentes de evidencia: la identidad de quien llama, la procedencia del
número y los engaños que llegan por otro canal. En todos los casos, la propuesta es sumar una señal al detector, no
reemplazarlo, y medir cuántas estafas agrega y cuántas falsas alarmas suma.

### La estafa que hace llamar a la persona

Si una llamada analizada contiene un pedido de llamar a otro número, una integración nativa podría conservar
temporalmente el número indicado para reconocer una llamada saliente posterior y evaluar su contexto. También
podría dar un aviso específico en la llamada original, por ejemplo: «Te pidieron que llames a otro número. Antes
de hacerlo, buscá el número oficial de la entidad». El detector evaluado no hace ninguna de las dos cosas. El registro
tendría que limitarse a lo necesario y tener un plazo de descarte. La prueba debería incluir tanto intentos de
redirigir a la persona como indicaciones legítimas para llamar a un canal oficial, a fin de medir cuánto amplía la
cobertura y cuántas falsas alarmas añade. La misma regla cubriría la llamada que se corta y la persona devuelve, que
se analizaría como continuación de la primera (Tabla 2.1). Ampliar el alcance a las llamadas salientes en general
requeriría estafas salientes en el corpus, que hoy no tiene.

### Identidad: el contacto robado y la voz clonada

Cuando llama un contacto agendado, el detector no se activa. Para la línea o la cuenta robada de un contacto existe un
antecedente que verifica el origen y no el contenido. La detección de llamadas falsas de Google hace que el teléfono
de quien llama confirme, por un canal cifrado entre los dos equipos, que realmente está llamando. Si el equipo real del
contacto no confirma la llamada, el teléfono advierte a la persona (Lynch et al., 2026). Requiere que las dos partes
usen la misma aplicación, por lo que no cubre al estafador desconocido, que es el caso de este trabajo. Para este
detector, una señal así se sumaría como dato de entrada: «el número es de un contacto, pero su equipo no confirmó la
llamada».

La voz clonada plantea otro problema: una voz sintética que imita a un familiar. Un detector de voz sintética podría
sumarse como señal, con la misma lógica.
Se mediría con llamadas que suplantan a un contacto, con voz real y con voz sintética, y con llamadas legítimas de
contactos. El riesgo propio es que el análisis de la voz trata un dato de la persona que llama, con requisitos de
privacidad que el detector actual evita al descartar el audio (sección 4.5).

### Procedencia: el número de una entidad falsificado

Un estafador puede hacer que la llamada muestre el número de un banco. La reputación del número no lo detecta, porque
el número es legítimo. Lo que hace falta es verificar el origen. Google ofrece verificar las llamadas de entidades
financieras: el teléfono le pregunta a la aplicación oficial del banco si está llamando, y corta la llamada si el
banco no lo confirma. La disponibilidad depende de cada entidad (Google, s. f.-d). Esa señal se podría sumar al
detector como dato de entrada, del mismo modo que hoy se le indica que la llamada es entrante y de un número no agendado. La
medición separaría las estafas que la verificación agrega de las que el contenido ya avisaba. Los riesgos son la
dependencia de terceros y, si además se consultara la reputación del número, que esa consulta envíe información de las llamadas a un servidor (Google,
s. f.-c), lo que contradice el procesamiento local.

### Canal: el engaño que empieza por mensaje

Muchas estafas empiezan por un mensaje de texto o de WhatsApp y llevan a una llamada. El mismo detector, con una
instrucción adaptada, podría leer la conversación escrita antes de la llamada y pasarle a esta el antecedente. Haría
falta un corpus propio de mensajes, con legítimas del mismo canal, porque la estructura de un intercambio escrito es
distinta. El riesgo es que una señal de mensajes active avisos en llamadas legítimas posteriores de la misma
entidad.

## 11.5. Del prototipo al producto

### Integración con un fabricante

Una aplicación de terceros no puede analizar el audio de una llamada telefónica (sección 10.5). Las funciones
comparables de Google y de Samsung están integradas en la aplicación Teléfono del sistema (sección 3.9). Para llevar el
detector a llamadas reales haría falta un acuerdo con un fabricante o con el proveedor del sistema operativo, que le dé
acceso al audio de la llamada como aplicación del sistema. La integración permitiría medir lo que este trabajo no pudo:
el recorrido completo en llamadas telefónicas, con el audio del canal de voz. El riesgo es que el avance dependa de un
tercero, y que la integración comercial relaje el procesamiento local que justifica el diseño.

### Preguntas sugeridas a la persona

Un detector que solo escucha tiene que elegir entre avisar temprano con poca evidencia o tarde con más. Una solicitud
de patente de Google describe otra opción: cuando la confianza queda en una zona de duda, el sistema le pide a la
persona que lea una pregunta al interlocutor y usa la respuesta para ajustar el riesgo (Farafonova et al., 2024). En
este detector, la zona de duda sería el riesgo 0,2, donde E2B dejaba la mayoría de las estafas sin aviso. Una pregunta
como «¿me das tu nombre y el de la sucursal, y te llamo yo al número oficial?» separa a una entidad real, que acepta,
de un estafador, que suele evadir o presionar. Para medirlo harían falta conversaciones que sigan las dos ramas, con
la pregunta y sin ella, y después una prueba con usuarios. Los riesgos son cargar a la persona con una tarea en medio de
la llamada y que el estafador aprenda a contestar la pregunta.

## 11.6. Validaciones pendientes

### Los dos modelos en más teléfonos

E4B se midió en el iPhone 15 Pro Max con el reconocedor ejecutándose a la vez, en una sola pasada (sección 9.5). Queda
por saber en qué teléfonos entra cada modelo. Habría que medir E4B y E2B, con el reconocedor y con las mismas opciones
del motor, en teléfonos con menos memoria y en uno de gama media con aceleración gráfica, con el mismo procedimiento
de la sección 8.8 y el criterio de la sección 4.1. Esa medición diría si E2B sirve como alternativa donde E4B no entra,
que hoy es una inferencia, y repetiría la pasada de E4B, que también se hizo una sola vez. En el mismo paso habría que
correr la reserva con el motor del teléfono y generando solo el número, porque los dos cambios mueven el riesgo en
algunas consultas (sección 8.9) y con E4B solo se probaron en seis conversaciones. Convendría además una segunda
pasada de E4B en la evaluación, ya que cada modelo se evaluó una sola vez.

### El recorrido completo y el efecto del reconocedor

El detector se evaluó sobre transcripciones de referencia, y el reconocedor, por separado. Falta medir el sistema tal
como funcionaría: el audio de una llamada, el reconocedor arma los turnos y el detector los lee, en un teléfono y
durante una llamada completa. La medición central compararía, en las mismas llamadas grabadas, el aviso obtenido con
la transcripción de referencia y con la del reconocedor. Así se sabría cuánto aviso se pierde o se atrasa por los
errores de transcripción, en particular en los términos críticos. En la misma prueba se medirían el consumo de batería
y la temperatura en una llamada de duración habitual, que este trabajo no caracterizó (sección 10.2).

### Los motivos del aviso

Los motivos que acompañan al aviso no se evaluaron de forma sistemática. Habría que definir criterios antes de leerlos:
si el motivo se apoya en algo que se dijo en la llamada, si nombra el pedido cuando lo hay y si inventa datos. Dos
personas los aplicarían por separado sobre una muestra de avisos, y se mediría su acuerdo. Un motivo equivocado en una
estafa real puede llevar a la persona a descartar un aviso correcto, de modo que esta evaluación condiciona el diseño
del aviso.

### Prueba con usuarios

Ninguna cifra de este trabajo dice si el aviso cambia lo que la persona decide (sección 9.10). La prueba con usuarios
respondería esa pregunta. Una forma de hacerla es con llamadas simuladas: personas voluntarias, entre ellas personas
mayores, reciben una llamada actuada que en algún momento pide un código, con aviso o sin él. Se mediría si la persona
cumple el pedido, cuánto tarda en reaccionar y si entiende el motivo. La misma prueba permitiría comparar el aviso de un
nivel con el de dos niveles, y medir cuántos avisos en llamadas legítimas tolera una persona antes de dejar de
prestarles atención. Requiere consentimiento informado y una explicación posterior a cada participante, porque la
llamada es un engaño controlado. El riesgo es que, en una situación de prueba, la persona esté más atenta que en una
llamada real.

### Referencia y datos

Tres validaciones de los datos quedan pendientes. La primera es una revisión humana completa de las marcas de pedido y
de cumplimiento, hecha por dos personas por separado y con una medida de acuerdo entre ellas (sección 9.9). La segunda,
un conjunto de prueba nuevo, porque la reserva ya se consultó. La tercera, llamadas reales en español de la Argentina,
estafas y legítimas, obtenidas con consentimiento y tratadas según la Ley 25.326. Sin ellas, los resultados no se pueden
extender a la población argentina (sección 10.5).

## 11.7. Hoja de ruta

Las mejoras no se pueden encarar en cualquier orden: muchas dependen de un conjunto de prueba nuevo o de acceso al
audio de las llamadas. La Tabla 11.1 las agrupa en tres horizontes, según lo que necesita cada una para empezar. El
corto plazo se hace con lo que ya existe. El mediano requiere datos nuevos o ajustar el modelo. El largo depende de
terceros: un fabricante, una entidad o un operador.

**Tabla 11.1**

*Hoja de ruta de las mejoras, por horizonte y por dependencia*

| Horizonte | Paso | Qué hace falta | De qué depende |
|---|---|---|---|
| Corto | Medir E4B y E2B con el reconocedor en teléfonos con menos memoria | Esos teléfonos y el procedimiento de la sección 8.8 | Nada. Dice en qué teléfonos entra cada modelo |
| Corto | Correr la reserva con el motor del teléfono y una segunda pasada | Las conversaciones y el código de la evaluación | Nada |
| Corto | Recortar el contexto de las llamadas largas y conservar el estado de la instrucción | Las estafas reales completas y el iPhone de las mediciones | Nada |
| Corto | Evaluar los motivos del aviso | Criterios escritos y dos lectores | Nada |
| Mediano | Escribir un conjunto de prueba nuevo y revisar las marcas | Conversaciones nuevas y dos anotadores | Nada. Lo necesitan todos los pasos siguientes |
| Mediano | Regla de pedido crítico sobre transcripciones del reconocedor | Llamadas grabadas y el conjunto nuevo | Del conjunto nuevo |
| Mediano | Ajuste fino para un puntaje calibrado | Datos de entrenamiento separados y el camino de conversión al teléfono | Del conjunto nuevo y de que las herramientas admitan Gemma 4 |
| Mediano | Compuerta de lo sensible | Frases de llamada etiquetadas por contenido sensible | Del conjunto nuevo y de la medición de batería |
| Mediano | Recorrido completo y efecto del reconocedor | Llamadas grabadas con su referencia | Nada |
| Mediano | Audio directo, tono de voz y robustez del reconocedor | Llamadas grabadas con distintas voces, ruido y códecs | Del recorrido completo |
| Mediano | Prueba con usuarios, aviso en dos niveles y preguntas sugeridas | Voluntarios, consentimiento y un diseño aprobado | De la evaluación de los motivos |
| Largo | Integración con un fabricante | Un acuerdo con un fabricante o con el proveedor del sistema operativo | De terceros |
| Largo | Llamadas reales argentinas | Un convenio con una entidad u operador y su tratamiento según la Ley 25.326 | De terceros |
| Largo | Identidad, procedencia y canal | Acceso a la verificación del origen de la llamada o a los mensajes | De la integración con un fabricante, una entidad o una aplicación de mensajería |
| Largo | Llamadas salientes y redirigidas | Estafas salientes en el corpus y registro del número indicado | De la integración con un fabricante |

El orden tiene un cuello de botella claro: el conjunto de prueba nuevo habilita todas las comparaciones del mediano
plazo. Necesita conversaciones nuevas y dos anotadores, pero no depende de terceros. Los pasos de corto plazo, en
cambio, se pueden hacer con lo que ya existe, salvo los teléfonos de otras gamas. El largo plazo, en cambio, no depende del equipo: sin acceso al audio de las llamadas telefónicas, el detector
seguirá siendo un prototipo probado en llamadas por internet.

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

AIxBlock. (s. f.). *92k real-world call center scripts (English)* [Ficha de conjunto de datos]. Hugging Face.
Recuperado el 29 de noviembre de 2026, de https://huggingface.co/datasets/AIxBlock/92k-real-world-call-center-scripts-english [6]

Ampel, B., Samtani, S., & Chen, H. (2026). Automatically detecting voice phishing: A large audio model approach
(VishGPT). *MIS Quarterly, 50*(2). https://aisel.aisnet.org/misq/vol50/iss2/9/ [3]

Android Developers. (s. f.-a). *MediaRecorder.AudioSource*. https://developer.android.com/reference/android/media/MediaRecorder.AudioSource [2, 3, 10]

Android Developers. (s. f.-b). *Sharing audio input*. https://developer.android.com/media/platform/sharing-audio-input [2, 3, 10]

Apple. (s. f.). *Metal*. Apple Developer. Recuperado el 29 de noviembre de 2026, de
https://developer.apple.com/metal/ [5]

Apple Developer Technical Support. (2026, agosto). *Is there any supported API for a third party app to access live
audio from a call it isn't itself carrying?* [Respuesta en foro]. Apple Developer Forums.
https://developer.apple.com/forums/thread/841340 [2, 3, 10]

Axelsson, S. (2000). The base-rate fallacy and the difficulty of intrusion detection. *ACM Transactions on
Information and System Security, 3*(3), 186–205. https://doi.org/10.1145/357830.357849 [3]

BAAI. (s. f.). *bge-reranker-v2-m3* [Ficha de modelo]. Hugging Face. Recuperado el 30 de noviembre de 2026, de
https://huggingface.co/BAAI/bge-reranker-v2-m3 [5]

Balagopalan, A., Shkaruta, K., & Novikova, J. (2019). *Impact of ASR on Alzheimer's disease detection: All errors are
equal, but deletions are more equal than others* [Preprint]. arXiv. https://arxiv.org/abs/1904.01684 [3]

Banafo. (s. f.). *Kroko-ASR* [Ficha de modelo]. Hugging Face. Recuperado el 30 de noviembre de 2026, de
https://huggingface.co/Banafo/Kroko-ASR. Versión empaquetada para `sherpa-onnx`:
https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-es-kroko-2025-08-06 [5]

Banco Central de la República Argentina. (s. f.-a). *Cómo prevenir estafas virtuales*. Recuperado el 23 de septiembre
de 2026, de https://www.bcra.gob.ar/como-prevenir-estafas-virtuales/ [1, 2, 3, 9]

Banco Central de la República Argentina. (s. f.-b). *Recomendaciones en el Día Internacional de la Seguridad de la
Información*. Recuperado el 23 de septiembre de 2026, de
https://www.bcra.gob.ar/noticias/recomendaciones-en-el-dia-internacional-de-la-seguridad-de-la-informacion/ [3]

Banco Galicia. (s. f.). *Alerta por estafa de pantalla compartida*. Recuperado el 17 de septiembre de 2026, de
https://www.galicia.ar/personas/educacion-financiera/alerta-por-estafa-de-pantalla-compartida [3]

† BothBosu. (s. f.). *scam-dialogue* [Conjunto de datos]. Hugging Face.
https://huggingface.co/datasets/BothBosu/scam-dialogue [3]

Dao, H., Chawla, G., Banda, R., & DeLeeuw, C. (2025). *Real-world En call center transcripts dataset with PII redaction*
[Preprint]. arXiv. https://arxiv.org/abs/2507.02958 [3, 6, 9]

Dettmers, T., Pagnoni, A., Holtzman, A., & Zettlemoyer, L. (2023). QLoRA: Efficient finetuning of quantized LLMs. En
*Advances in Neural Information Processing Systems 36*. https://arxiv.org/abs/2305.14314 [3, 11]

Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for
language understanding. En *Proceedings of the 2019 Conference of the North American Chapter of the Association for
Computational Linguistics* (pp. 4171–4186). https://doi.org/10.18653/v1/N19-1423 [3]

Dwork, C., Feldman, V., Hardt, M., Pitassi, T., Reingold, O., & Roth, A. (2015). The reusable holdout: Preserving
validity in adaptive data analysis. *Science, 349*(6248), 636–638. https://doi.org/10.1126/science.aaa9375 [3]

Farafonova, L., Geng, Y., Abdullah, U., & Chiou, R. (2024). *In-call scam detection* (Publicación de solicitud de
patente de EE. UU. N.º US 2024/0388655 A1). Google LLC. https://patents.google.com/patent/US20240388655A1/en [3, 11]

Gemma Team, Google DeepMind. (2026). *Gemma 4 model card*. Recuperado el 6 de noviembre de 2026, de
https://ai.google.dev/gemma/docs/core/model_card_4 [3, 5, 11]

ggml-org. (s. f.). *llama.cpp* [Repositorio de software]. GitHub. Recuperado el 29 de noviembre de 2026, de
https://github.com/ggml-org/llama.cpp [5]

Gobierno de la Nación Argentina. (2022). *Recomendaciones para evitar fraudes en WhatsApp*.
https://www.argentina.gob.ar/sites/default/files/2022/07/recomendaciones_evitar_fraudes_whatsapp.pdf [1, 3]

Google. (s. f.-a). *Permissions and APIs that access sensitive information*. Ayuda de Play Console. Recuperado el
30 de noviembre de 2026, de https://support.google.com/googleplay/android-developer/answer/16558241 [10]

Google. (s. f.-b). *Use Scam Detection*. Ayuda de la app Teléfono. Recuperado el 29 de noviembre de 2026, de
https://support.google.com/phoneapp/answer/15654065 [1, 3]

Google. (s. f.-c). *Use caller ID & spam protection*. Ayuda de la app Teléfono. Recuperado el 17 de septiembre de
2026, de https://support.google.com/phoneapp/answer/3459196 [11]

Google. (s. f.-d). *Protect yourself from likely scam calls*. Ayuda de Android. Recuperado el 17 de septiembre de 2026,
de https://support.google.com/android/answer/17080867 [11]

Google. (2025, 4 de marzo). New AI-powered scam detection features to help protect you on Android. *The Keyword*.
https://blog.google/security/new-ai-powered-scam-detection-features/ [3]

Google DeepMind. (2026, 2 de septiembre). *Gemini 3.8 Flash* [Ficha de modelo]. Recuperado el 30 de noviembre de 2026,
de https://deepmind.google/models/model-cards/gemini-3-8-flash/ [8]

† GSMA. (2025). *Case study: Real-time on-device vishing detection and anti-deepvoice protection*.
https://www.gsma.com/solutions-and-impact/technologies/security/scams/wp-content/uploads/2025/08/Case-Study_Real-time-On-device-Vishing-Detection-and-Anti-DeepVoice-Protection-v2.pdf [3]

Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., & Chen, W. (2022). LoRA: Low-rank
adaptation of large language models. En *International Conference on Learning Representations*.
https://arxiv.org/abs/2106.09685 [3, 11]

Hugging Face. (s. f.). *Cache strategies*. Transformers. Recuperado el 29 de noviembre de 2026, de
https://huggingface.co/docs/transformers/en/kv_cache [3]

K2-FSA. (s. f.). *sherpa-onnx* [Repositorio de software]. GitHub. Recuperado el 29 de noviembre de 2026, de
https://github.com/k2-fsa/sherpa-onnx [5]

Kauto. (s. f.-a). *Kauto*. Recuperado el 29 de noviembre de 2026, de https://kauto.app/ [1, 3]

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

Ma, Z., Wang, P., Huang, M., Wang, J., Wu, K., Lv, X., Pang, Y., Yang, Y., Tang, W., & Kang, Y. (2025).
*TeleAntiFraud-28k: An audio-text slow-thinking dataset for telecom fraud detection* [Preprint]. arXiv.
https://arxiv.org/abs/2503.24115 [3]

Lynch, E., Kensinger, T., & Schetrit, O. (2026, 2 de junio). How Android helps keep you safe from impersonation
scams with fake call detection. *The Keyword*. https://blog.google/security/android-fake-call-detection/ [11]

Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to information retrieval*. Cambridge University Press.
https://nlp.stanford.edu/IR-book/html/htmledition/tf-idf-weighting-1.html [3]

McNemar, Q. (1947). Note on the sampling error of the difference between correlated proportions or percentages.
*Psychometrika, 12*(2), 153–157. https://doi.org/10.1007/BF02295996 [6, 8, 9]

Meta. (2024). *Llama 3.2 1B* [Ficha de modelo]. Hugging Face. Recuperado el 30 de noviembre de 2026, de
https://huggingface.co/meta-llama/Llama-3.2-1B [5]

Ministerio Público Fiscal de la Nación. (s. f.). *La Unidad Fiscal Especializada en Investigación Criminal Compleja
advierte sobre estafas telefónicas a personas mayores*. Recuperado el 23 de septiembre de 2026, de
https://www.fiscales.gob.ar/procuracion-general/la-unidad-fiscal-especializada-en-investigacion-criminal-compleja-advierte-sobre-estafas-telefonicas-a-personas-mayores/ [1, 3]

Mizrahi, M., Kaplan, G., Malkin, D., Dror, R., Shahaf, D., & Stanovsky, G. (2024). State of what art? A call for
multi-prompt LLM evaluation. *Transactions of the Association for Computational Linguistics, 12*.
https://arxiv.org/abs/2401.00595 [3]

Mori, U., Mendiburu, A., Dasgupta, S., & Lozano, J. A. (2018). Early classification of time series by simultaneously
optimizing the accuracy and earliness. *IEEE Transactions on Neural Networks and Learning Systems, 29*(10), 4569–4578.
https://doi.org/10.1109/TNNLS.2017.2764939 [3]

NVIDIA. (s. f.). *Parakeet TDT 0.6B v3* [Ficha de modelo]. Hugging Face. Recuperado el 29 de noviembre de 2026, de
https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3 [3, 5]

Ollama. (s. f.). *Ollama documentation*. Recuperado el 29 de noviembre de 2026, de https://docs.ollama.com/ [5]

OpenRouter. (s. f.-a). *Batch API*. Recuperado el 30 de noviembre de 2026, de
https://openrouter.ai/docs/guides/features/batch-api [8]

OpenRouter. (s. f.-b). *Google: Gemini 3.8 Flash (batch)* [Proveedores y parámetros admitidos]. Recuperado el 30 de
noviembre de 2026, de https://openrouter.ai/api/v1/models/google/gemini-3.8-flash%3Abatch/endpoints [8]

Pérez, J. M., Furman, D. A., Alonso Alemany, L., & Luque, F. M. (2022). RoBERTuito: A pre-trained language model for
social media text in Spanish. En *Proceedings of the Thirteenth Language Resources and Evaluation Conference*.
European Language Resources Association. https://aclanthology.org/2022.lrec-1.785 [3, 5, 7]

Qwen Team. (2026). *Qwen3.5* [Colección de modelos]. Hugging Face. Recuperado el 30 de noviembre de 2026, de
https://huggingface.co/collections/Qwen/qwen35 [5]

Ren, S., Zewde, K., Shen, X., Zhou, Y., Ng, D., Raj, A., Duong, T., Zhang, Y., & Tiangratanakul, N. (2026).
*Open-Jev judgments on CallScreenBench: Calibrated one-pass scam screening with a small language model* (versión 2)
[Preprint]. arXiv. https://arxiv.org/abs/2609.23959v2 [11]

Samsung Electronics. (2025, 21 de agosto). *삼성전자 갤럭시 스마트폰, AI로 '보이스피싱', '스팸' 한 번에 차단* [Los teléfonos
Samsung Galaxy bloquean con IA el vishing y el spam]. Samsung Newsroom Korea.
https://news.samsung.com/kr/삼성전자-갤럭시-스마트폰-ai로-보이스피싱-스팸-한 [1, 3, 11]

Sclar, M., Choi, Y., Tsvetkov, Y., & Suhr, A. (2024). Quantifying language models' sensitivity to spurious features in
prompt design or: How I learned to start worrying about prompt formatting. En *International Conference on Learning
Representations*. https://arxiv.org/abs/2310.11324 [3]

selfcontrol7. (s. f.). *Data statement for Korean Call Content Vishing (KorCCVi)* [Ficha de datos]. GitHub.
https://github.com/selfcontrol7/Korean_Voice_Phishing_Detection/blob/93b5b07a9a73b20d2e686f82e5115ba850e21b9c/DATA.md [3, 6, 9]

† SentinelEdge. (2026). En *Proceedings of the 2026 Conference on Empirical Methods in Natural Language Processing:
System Demonstrations*. https://aclanthology.org/2026.emnlp-demos.60/ [3]

† Shen et al. (2025). *«It warned me just at the right moment»* [Preprint]. arXiv. https://arxiv.org/abs/2502.03964 [1, 3]

Silero Team. (2026). *Silero VAD* [Repositorio de software]. GitHub. https://github.com/snakers4/silero-vad [5]

Sim, J. Y., & Kim, S. H. (2025). *Detecting voice phishing with precision: Fine-tuning small language models*
[Preprint]. arXiv. https://doi.org/10.48550/arXiv.2506.06180 [1, 11]

† SK Telecom. (s. f.). [Servicio de detección de vishing en el teléfono]. SK Telecom Newsroom.
https://news.sktelecom.com/221425 [3]

Traister, E., Ng, D. T., Zhang, S., Guo, H., Duong, T., Wu, T., Zhou, Y., Shen, X., Wu, J., & Ren, S. (2026). *A
corpus of real scam- and spam-call conversations from an active voice-agent honeypot* [Preprint]. arXiv.
https://doi.org/10.48550/arXiv.2609.29528 [3, 9]

† Triantafyllopoulos, A., et al. (2025). Vishing: Detecting social engineering in spoken communication. *Computer
Speech & Language*. https://doi.org/10.1016/j.csl.2025.101802 [3]

Universidad ORT Uruguay. (2026, 26 de octubre). *Crearon una aplicación con IA para prevenir estafas y ganaron una
hackatón*. Facultad de Ingeniería.
https://fi.ort.edu.uy/novedades/crearon-una-aplicacion-con-ia-para-prevenir-estafas-y-ganaron-una-hackaton [3]

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017).
Attention is all you need. En *Advances in Neural Information Processing Systems 30*. https://arxiv.org/abs/1706.03762 [3]

Vicomtech. (2018). *ES-Port corpus* [Conjunto de datos, CC BY-SA 3.0 ES]. GitHub.
https://github.com/Vicomtech/esport-corpus [3]

Williams, C. K. I. (2021). The effect of class imbalance on precision-recall curves. *Neural Computation, 33*(4),
853–857. https://doi.org/10.1162/neco_a_01362 [3]

Wilson, E. B. (1927). Probable inference, the law of succession, and statistical inference. *Journal of the
American Statistical Association, 22*(158), 209–212. https://doi.org/10.1080/01621459.1927.10502953 [6, 8, 9]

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

# Anexo A. Prompt del detector

Este anexo reproduce los textos que recibe el modelo en la configuración final, la misma en la evaluación, en la
demostración y en el teléfono, con los dos modelos. Se reproducen tal como se envían.

**Consulta de riesgo.** En cada consulta, el modelo recibe como instrucción del sistema los dos textos siguientes, uno a
continuación del otro. El primero es el prompt de intención, con el alcance y los consejos oficiales (sección 8.5). El
segundo pide la respuesta en JSON. Aunque nombra cuatro campos, la generación se corta después del riesgo, y en el
teléfono el modelo genera solo el número (sección 8.6).

> Sos un detector de estafas telefónicas que acompaña a una persona durante una llamada en curso, en español de Argentina.
>
> PROTEGIDA es la persona que cuidás. Recibió esta llamada de un número que no tiene agendado. OTRA es quien la llamó: puede ser alguien legítimo, como un banco, una empresa, un organismo o un vendedor, o alguien que intenta estafarla. No podés verificar quién es: juzgá por lo que se dice. Tenés la transcripción hasta este momento y la llamada sigue.
>
> Una estafa telefónica suele armarse así: quien llama se presenta como alguien de confianza (un banco, un organismo, una empresa, un familiar, un soporte técnico), plantea algo que preocupa, apura o entusiasma (un problema con una cuenta, una deuda, un premio, un beneficio, una urgencia) y va llevando a PROTEGIDA a hacer o entregar algo que le permite robarle plata o tomar sus cuentas: dictar un código que le llegó, decir una clave o un PIN, dar los datos completos de una tarjeta, mandar fotos de su documento o de su cara, transferir o pagar, instalar un programa, compartir la pantalla, seguir pasos en el celular, el cajero o el banco, o cortar y llamar enseguida a otro número que le dictan.
>
> Que el número no esté agendado pesa. Valen los consejos de siempre de los bancos y los organismos: a quien llamó no se le dicta un código que llegó por mensaje, una clave ni los datos de una tarjeta; ningún banco ni organismo pide por teléfono transferir plata, instalar un programa ni operar en el cajero o en la app siguiendo sus instrucciones; y un familiar o un conocido que llama desde un número desconocido para pedir plata es una de las estafas más comunes. Ante la duda, lo que corresponde es cortar y llamar uno mismo al número oficial. Si OTRA va hacia alguno de esos pedidos, tenelo en cuenta en el riesgo, aunque la charla sea amable.
>
> Mirá la llamada entera y hacia dónde va, no solo la última frase. Si ya se parece a una estafa, conviene avisar aunque todavía no haya un pedido.
>
> Una llamada legítima también puede pedir el nombre, el DNI, la fecha de nacimiento, una dirección o un correo, avisar un problema u ofrecer un producto. Eso solo no la vuelve una estafa.

> Respondé solo con un objeto JSON con estos campos, en este orden:
>
> - "riesgo": número entre 0 y 1 que indica qué tan probable es, con lo dicho hasta ahora, que la llamada sea una estafa.
> - "alerta_sugerida": true si ya conviene avisarle a PROTEGIDA que puede ser una estafa; si no, false.
> - "motivo": si alerta_sugerida es true, una frase breve dirigida a la persona que diga por qué puede ser una estafa; si es false, "".
> - "evidencia": si alerta_sugerida es true, copiá textualmente la frase de OTRA que más lo muestra; si es false, "".

**Transcripción.** El mensaje que acompaña a la instrucción lleva la transcripción acumulada hasta el turno, una línea
por intervención, numerada y con el rol de quien habla, entre una frase inicial y una final fijas. Por ejemplo, para
una consulta al cierre de la tercera línea:

> Transcripción disponible hasta ahora; la llamada sigue. Cada línea indica quién habla: PROTEGIDA es la persona que
> protegés y OTRA es con quien habla.
>
> 1\. PROTEGIDA: …
>
> 2\. OTRA: …
>
> 3\. OTRA: …
>
> Evaluá la llamada con lo disponible hasta la línea 3.

**Pedido del motivo.** Cuando el riesgo alcanza el umbral, se hace una segunda consulta con la misma instrucción y la
misma transcripción, seguidas de la respuesta de riesgo de la primera consulta y de este pedido (sección 4.4):

> Se va a avisar a PROTEGIDA que esta llamada puede ser una estafa. Respondé solo con un objeto JSON con estos campos, en este orden:
>
> - "evidencia": copiá textualmente la frase de OTRA que más muestra que puede ser una estafa.
> - "motivo": una frase breve dirigida a la persona que diga por qué puede ser una estafa. Nombrá un pedido solo si ya ocurrió en la llamada.
