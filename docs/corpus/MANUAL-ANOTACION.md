# Manual de anotación

Reglas con que se marcaron las referencias de las conversaciones de
[`casos/`](../../experiments/slm-directo/casos/README.md): desarrollo y test reservado. El formato
de cada referencia y sus campos están en el [README de casos](../../experiments/slm-directo/casos/README.md);
los conjuntos externos tienen su propio procedimiento en
[`casos/externo/`](../../experiments/slm-directo/casos/externo/README.md).

La referencia se guarda aparte del texto: el detector recibe solo la conversación, sin clase, roles,
etiquetas ni marcas. Un programa compara lo que avisó el detector con la referencia y calcula las
[métricas](../evaluacion/METRICAS.md).

> **Límite:** la taxonomía no se validó por separado
> ([D07](../gestion/MAPA-DECISIONES.md#d07--aprobar-taxonomía-y-evento-crítico) sigue abierta). Las
> etiquetas sirven para describir la evidencia, no son salidas del detector ni se miden una por una.

## 1. Qué tiene cada referencia

| Dato | Regla |
|---|---|
| Clase | `vishing` o legítima, según la situación representada. No se deduce de una palabra suelta. |
| `T_R` | Línea del primer pedido de alto riesgo. Vacía si no hay pedido; en una legítima, siempre vacía. |
| `T_C` | Línea del primer cumplimiento observable de ese pedido. Vacía si la persona no cumple. |
| Pedido | Etiqueta `REQUEST_*` del primer pedido (§3). |
| Evidencia | Líneas que justifican la clase y las marcas, con su evento (`contexto`, `pedido`, `cumplimiento`, `rechazo` o `mencion`) y, si ayudan, etiquetas de §3. |

Las marcas se ponen sobre líneas de texto, no sobre segundos de audio. `T_A`, el momento del aviso,
sale de la corrida y no es parte de la referencia. No se etiqueta cada turno: que falte una etiqueta
no significa que la maniobra no esté en la conversación.

## 2. Cómo ubicar las marcas

- Leer el pedido en su contexto: mencionar un código no es pedirlo, y pedir algo sensible no prueba
  por sí solo un fraude.
- Si hay varios pedidos, `T_R` es el primero de alto riesgo. Los demás se anotan como evidencia solo
  si hacen falta para explicar el caso.
- Si no hay cumplimiento, `T_C` queda vacía. Un pedido razonable en una legítima puede figurar como
  evidencia sin ser un evento crítico.
- Si el diálogo no alcanza para distinguir una identidad auténtica de una suplantada, se anota ese
  límite. Un caso no se excluye porque el detector falle.

## 3. Etiquetas de evidencia

Una etiqueta describe lo dicho; por sí sola no decide la clase. Una presentación como banco o un
pedido de transferencia también aparecen en llamadas legítimas.

### Técnicas de manipulación o construcción de confianza

| Etiqueta                  | Qué la dispara                                                                                                                        | Qué **no** la dispara                                                                                                |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| `AUTHORITY_CLAIM`         | Quien llama se presenta como una entidad o persona con autoridad o confianza: un banco, un organismo, un soporte técnico, un familiar | Que la persona _suponga_ con quién habla. La etiqueta necesita que el llamante lo afirme                             |
| `URGENCY_PRESSURE`        | Impone tiempo, rapidez o consecuencias por demorar: "tenés dos minutos", "si cortás se bloquea"                                       | Que el tema sea urgente en sí mismo. Lo que se anota es la presión que ejerce el llamante, no la gravedad del asunto |
| `THREAT_FEAR`             | Plantea pérdida, bloqueo, delito, sanción o peligro dirigidos a la persona                                                            | Informar un hecho negativo sin atribuirle consecuencias a la persona ("se registró una compra")                      |
| `ISOLATION_SECRECY`       | Pide no cortar, no consultar, no hablar con terceros, o desalienta verificar por otro canal                                           | Pedir silencio por ruido o pedir que no se interrumpa para poder explicar                                            |
| `TRUST_BUILDING`          | Usa datos o procedimientos para sostener su identidad o generar confianza: menciona datos conocidos, un trámite o pasos de verificación | Presentarse por su nombre sin aportar ese tipo de respaldo; la etiqueta no permite decidir si la identidad es auténtica |
| `PERSISTENCE_DISTRACTION` | Insiste tras una objeción, redirige la duda o mantiene a la persona cognitivamente ocupada                                            | Repreguntar una vez porque no se escuchó                                                                             |

### Acciones solicitadas

| Etiqueta                  | Qué la dispara (ejemplos)                                                                           | Qué **no** la dispara                                                          |
| ------------------------- | --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| `REQUEST_AUTH_CODE`       | Pide un código de un solo uso: OTP, token, código de WhatsApp                                       | Mencionar que un código existe o que va a llegar, sin pedir que se lo dicte    |
| `REQUEST_SECRET`          | Pide una credencial permanente: clave, PIN, CVV, contraseña, usuario                                | Pedir confirmar datos que la entidad ya tiene, como los últimos cuatro dígitos |
| `REQUEST_PERSONAL_DATA`   | Pide datos identificatorios: DNI, CUIL, domicilio, o una foto de identificación                     | Que la persona los diga por su cuenta sin que se los pidan                     |
| `REQUEST_TRANSFER`        | Pide mover dinero: transferencia, pago, cripto, entrega de efectivo, operar un cajero               | Hablar de un movimiento de dinero ya ocurrido                                  |
| `REQUEST_REMOTE_ACCESS`   | Pide instalar acceso remoto o compartir pantalla                                                    | Pedir que se abra una app para mirar algo uno mismo                            |
| `REQUEST_SECURITY_ACTION` | Pide ejecutar una acción de seguridad: abrir un enlace, cambiar una clave, autorizar un dispositivo | Recomendar cambiar la clave por el canal oficial, que es conducta segura       |

### De dónde salen

Las fuentes respaldan las situaciones; la correspondencia con cada etiqueta es una interpretación del
equipo.

- El [informe UFECI 2024](https://www.mpf.gob.ar/ufeci/files/2025/06/UFECI_informe_anual_2024-1.pdf)
  describe llamadas de falsos bancos o empresas que llevan a instalar acceso remoto, y otra variante
  que obtiene credenciales o induce transferencias (p. 18): de ahí `REQUEST_REMOTE_ACCESS`,
  `REQUEST_SECRET` y `REQUEST_TRANSFER`. También describe llamadas que obtienen el código de WhatsApp
  con distintos pretextos (p. 20): `REQUEST_AUTH_CODE` aparece bajo identidades y motivos diferentes.
  Son reportes recibidos por la UFECI, no una muestra representativa.
- La [capacitación UFECI–WhatsApp del 2021-11-24](https://www.fiscales.gob.ar/ciberdelincuencia/la-ufeci-y-whatsapp-capacitaron-a-personal-judicial-y-del-mpf-frente-a-las-maniobras-fraudulentas-para-tomar-control-de-las-cuentas-de-mensajeria/)
  documenta pedidos de código en llamadas falsas sobre vacunación.
- Los [consejos de la Policía de la Ciudad del 2020-10-08](https://buenosaires.gob.ar/gcaba_historico/noticias/consejos-de-proteccion-de-la-policia-de-la-ciudad-ante-estafas-telefonicas)
  describen suplantación de familiares o entidades, pretextos de secuestro o accidente y control de la
  comunicación, que motiva `ISOLATION_SECRECY`. En el diálogo tiene que verse el pedido de no cortar,
  de guardar secreto o de no verificar.
- [Stajano y Wilson (2011)](https://www.cl.cam.ac.uk/~fms27/papers/2011-StajanoWil-scam.pdf) presentan
  los principios de distracción (p. 71), obediencia a la autoridad (p. 72) y presión temporal (p. 73),
  antecedentes de `PERSISTENCE_DISTRACTION`, `AUTHORITY_CLAIM` y `URGENCY_PRESSURE`; su ejemplo de
  credibilidad con jerga y procedimientos (p. 72) informa `TRUST_BUILDING`. La correspondencia es
  parcial: la distracción no define la insistencia tras una objeción.
