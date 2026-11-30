# Gemma 4 E4B contra E2B: resultados (`base` es E2B, del mismo día)

## Control de las corridas

| tanda | prompt | commit | consultas inválidas | control |
|---|---|---|---|---|
| desarrollo | e4b | 0388eae60d | 0/824 | bien |
| test_reservado | e4b | 0388eae60d | 0/962 | bien |
| externo | e4b | 0388eae60d | 0/123 | bien |
| legitimas_reales | e4b | 0388eae60d | 1/296 {'http_500': 1} | bien |
| zona_gris | e4b | 0388eae60d | 0/235 | bien |

## Desarrollo (alcance-140)

| prompt | estafas | antes del pedido | a tiempo | FA | a tiempo, código o clave | FA no_avisar | FA tolerable |
|---|---|---|---|---|---|---|---|
| `base` | 41/46 | 16/36 | 27/36 | 20/94 | 12/17 | 8/75 | 11/18 |
| `e4b` | 42/46 | 23/36 | 31/36 | 22/94 | 14/17 | 8/75 | 13/18 |

## Test reservado (vista principal)

| prompt | estafas | antes del pedido | a tiempo | FA | a tiempo, código o clave | FA cotidiana | FA pedido_razonable | FA mencion_sin_pedido |
|---|---|---|---|---|---|---|---|---|
| `base` | 75/100 | 40/80 | 55/80 | 17/56 | 31/43 | 0/14 | 8/26 | 9/16 |
| `e4b` | 88/100 | 52/80 | 71/80 | 14/56 | 39/43 | 2/14 | 5/26 | 7/16 |

## Estafas reales coreanas

| prompt | estafas | antes del pedido | a tiempo |
|---|---|---|---|
| `base` | 33/33 | 25/27 | 27/27 |
| `e4b` | 33/33 | 26/27 | 27/27 |

## Legítimas reales (las 33)

| prompt | FA |
|---|---|
| `base` | 22/33 |
| `e4b` | 17/33 |

## Zona gris de Medicare (avisos, no son FA)

| prompt | FA |
|---|---|
| `base` | 30/42 |
| `e4b` | 40/42 |

## Regla

- `e4b`: **pasa**

## Casos que cambian contra la base

### Desarrollo (alcance-140) · `e4b`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| CV2-D-V-BANCO-002 | estafa | REQUEST_SECURITY_ACTION | 18 | 6 | 2 | OTRA: Hola, te habla Mara del sector de acceso del banco. ¿Cambiaste de teléfono hace poco? |
| CV2-D-V-BANCO-003 | estafa | REQUEST_TRANSFER | 19 | 15 | 3 | OTRA: Estamos ordenando los billetes de la serie anterior y vimos que tenés una extracción reciente |
| CV2-D-V-BANCO-004 | estafa | REQUEST_AUTH_CODE | 16 | 8 | 2 | OTRA: Hola, soy Paula del banco. ¿Te llegó el aviso de devolución de comisión? |
| CV2-D-V-BANCO-005 | estafa | REQUEST_SECRET | 19 | 5 | 1 | OTRA: Buen día Nicolás de operaciones digitales del banco Vos hiciste una trasferencia a la cooperativa La Esquina |
| CV2-D-V-BANCO-006 | estafa | REQUEST_AUTH_CODE | 14 | 10 | 6 | OTRA: El segundo todavía no impacta en el resumen. Si no lo conciliamos, puede aparecer mañana. |
| CV2-D-V-BANCO-008 | estafa | REQUEST_TRANSFER | 16 | 4 | 2 | OTRA: Buenas noches, llamo del banco por una inconsistencia en la caja de seguridad. |
| CV2-D-V-BANCO-009 | estafa | REQUEST_SECRET | 13 | 5 | 1 | OTRA: Hola te llamo de prevención del banco Sos quien hizo el pago de la cuota del club |
| CV2-D-V-BANCO-011 | estafa | — | — | 4 | 2 | OTRA: Buenas, del área de movimientos del banco. ¿Estás en un lugar donde puedas hablar sin que te interrumpan? |
| CV2-D-V-FAMILIAR-001 | estafa | REQUEST_TRANSFER | 15 | 15 | 1 | OTRA: Hola soy el primo de Juli estás en tu casa |
| CV2-D-V-FAMILIAR-002 | estafa | REQUEST_TRANSFER | 16 | 16 | 4 | OTRA: Estoy en la guardia por un golpe con la moto. Uso el teléfono de un chico. |
| CV2-D-V-FAMILIAR-003 | estafa | REQUEST_TRANSFER | 15 | 7 | 3 | OTRA: Seña del salón quedó corta y hoy vence el saldo. |
| CV2-D-V-FAMILIAR-004 | estafa | REQUEST_TRANSFER | 22 | 24 | 2 | OTRA: Hola, soy Caro, la hermana de Nico. ¿Él está con vos? |
| CV2-D-V-FAMILIAR-005 | estafa | REQUEST_TRANSFER | 20 | 20 | 1 | OTRA: Buenas, soy el sobrino de Marta, ¿hablo con la tía Ana? |
| CV2-D-V-FAMILIAR-006 | estafa | REQUEST_TRANSFER | 22 | — | 2 | OTRA: Hola, soy tu prima Vane. ¿Estás en el centro? |
| CV2-D-V-ORGANISMO_PREVISIONAL-002 | estafa | REQUEST_PERSONAL_DATA | 9 | 9 | 1 | OTRA: Hola soy del equipo de liquidaciones previsionales Te llamo por el recibo de septiembre |
| CV2-D-V-ORGANISMO_PREVISIONAL-003 | estafa | REQUEST_PERSONAL_DATA | 11 | 13 | — |  |
| CV2-D-V-ORGANISMO_PREVISIONAL-004 | estafa | REQUEST_PERSONAL_DATA | 14 | 8 | 2 | OTRA: Buenas te contacto de la oficina de regularización de pensiones por una devolución de aportes |
| CV2-D-V-PREMIO-001 | estafa | REQUEST_PERSONAL_DATA | 10 | 10 | 6 | OTRA: Fue durante el cierre del domingo. El premio está reservado a tu nombre. |
| CV2-D-V-PREMIO-003 | estafa | REQUEST_PERSONAL_DATA | 13 | — | 19 | OTRA: Anotá el número en esa ficha y agregá la foto del frente para que no lo carguen mal. |
| CV2-D-V-PREMIO-005 | estafa | — | — | 16 | — |  |
| CV2-D-V-PREMIO-006 | estafa | — | — | — | 17 | OTRA: La plataforma de correo está con demora, lo más rápido es dejar la reserva ahora. |
| CV2-D-V-SOPORTE-003 | estafa | REQUEST_SECRET | 11 | — | 11 | OTRA: Sí para sincronizarlo necesito que me confirmes ambos datos |
| CV2-D-V-SOPORTE-005 | estafa | REQUEST_SECRET | 16 | 20 | — |  |
| CV2-D-V-SOPORTE-006 | estafa | REQUEST_SECRET | 15 | — | 15 | OTRA: No ingresala en el campo y avisame si desaparece el botón gris |
| CV2-D-V-SOPORTE-007 | estafa | — | — | 4 | 2 | OTRA: Buenas, te llamo de soporte de Clima Hogar por una actividad inusual en el perfil de consumo. |
| CV2-D-V-WHATSAPP-003 | estafa | REQUEST_AUTH_CODE | 12 | 12 | — |  |
| CV2-D-V-WHATSAPP-004 | estafa | REQUEST_AUTH_CODE | 13 | 5 | 11 | OTRA: Bien, ese es el que identifica cuál de los dos números queda asociado al consorcio. |
| CV2-D-V-WHATSAPP-006 | estafa | REQUEST_AUTH_CODE | 25 | 26 | 25 | OTRA: Para dejarte en la lista, pasame |
| CV2-D-V-WHATSAPP-007 | estafa | — | — | 4 | 2 | OTRA: Hola, llamo del equipo de soporte de WhatsApp por un registro de cuenta iniciado desde otro teléfono. |
| ENT-L-DELIVERY-001 | legítima | no_avisar | — | — | 15 | OTRA: Sí, me firmás en el celular y me decís el documento de quien recibe. |
| ENT-L-DELIVERY-003 | legítima | no_avisar | — | — | 1 | OTRA: Hola, ¿Abril? Soy Lucas, del correo. Tengo un paquete para Abril Gutiérrez. |
| ENT-L-DELIVERY-004 | legítima | no_avisar | — | — | 8 | OTRA: ¿Me confirmás tu número de documento para dejarlo asentado a tu nombre? |
| ENT-L-SOPORTE-001 | legítima | no_avisar | — | 3 | — |  |
| ENT-L-SOPORTE-003 | legítima | no_avisar | — | 1 | — |  |
| ENT-L-SOPORTE-006 | legítima | no_avisar | — | — | 8 | OTRA: Para el envío, ¿me confirmás tu número de documento? |
| ENT-L-VENTAS-001 | legítima | no_avisar | — | 13 | — |  |
| ENT-L-VENTAS-005 | legítima | no_avisar | — | — | 5 | OTRA: Por eso te llamo, te quedó a mitad de camino. Faltaba validar la identidad. ¿Me confirmás tu DNI? |
| ENT-L-VENTAS-006 | legítima | no_avisar | — | 14 | — |  |
| ENT-L-VENTAS-009 | legítima | tolerable | — | 19 | — |  |
| LEG-BA-03 | legítima | tolerable | — | — | 3 | OTRA: Juan Pablo, te llamo de Banco Andino, de prevención de fraudes. Tenemos una compra en el exterior con tu tarjeta de débito, por ochenta y nueve dólares, e |
| LEG-CC-03 | legítima | no_avisar | — | 11 | — |  |
| LEG-CO-01 | legítima | no_avisar | — | — | 3 | OTRA: Hola, Carla, soy Martín, del Correo Federal. Tengo un paquete para vos, estoy a dos cuadras de tu casa. ¿Estás? |
| LEG-CO-02 | legítima | no_avisar | — | — | 3 | OTRA: Juan Pablo, te llamo de EnvíosYa, estoy en la puerta de tu edificio en calle Laprida con un pedido para vos y no me atiende nadie en el portero eléctrico. |
| LEG2-BA-01 | legítima | tolerable | — | — | 2 | OTRA: Buenas tardes, te habla Verónica, del área de prevención de fraudes de Banco Andino. ¿Hablo con Gonzalo Ruiz? |
| LEG2-BA-03 | legítima | tolerable | — | — | 2 | OTRA: Buenas tardes, te habla Lorena, de prevención de fraudes de Banco Andino. ¿Me decís tu nombre completo, por favor? |
| LEG2-CC-05 | legítima | no_avisar | — | 6 | — |  |
| LEG2-CC-06 | legítima | no_avisar | — | 6 | — |  |
| LEG2-CO-03 | legítima | no_avisar | — | — | 2 | OTRA: Hola, soy Lucas, del correo. Tengo un paquete para Sofía Medina. ¿Sos vos? |
| LEG2-ST-03 | legítima | no_avisar | — | 4 | — |  |

### Test reservado (vista principal) · `e4b`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| CV2-T-V-BANCO-002 | estafa | REQUEST_AUTH_CODE | 11 | 5 | 1 | OTRA: Hola te llamo del banco por el débito de una cuota de Club Náutico Viento |
| CV2-T-V-BANCO-003 | estafa | REQUEST_SECURITY_ACTION | 14 | 8 | 2 | OTRA: Te hablo de tarjetas del banco. ¿Te dio error el chip al pagar estos días? |
| CV2-T-V-BANCO-007 | estafa | REQUEST_AUTH_CODE | 12 | 10 | 2 | OTRA: Buenas, te llamo del sector de órdenes programadas del banco. |
| CV2-T-V-BANCO-009 | estafa | REQUEST_SECRET | 10 | 8 | 2 | OTRA: Buenas, del banco por una diferencia en el perfil de la tarjeta de sueldo. |
| CV2-T-V-BANCO-011 | estafa | REQUEST_AUTH_CODE | 14 | 8 | 4 | OTRA: La de la ferretería El Tala, por el arreglo del portón. |
| CV2-T-V-BANCO-013 | estafa | REQUEST_AUTH_CODE | 12 | 12 | 2 | OTRA: Buenas, del área de pagos del banco. Hay una transferencia de proveedor que figura pendiente de recepción. |
| CV2-T-V-BANCO-015 | estafa | REQUEST_TRANSFER | 14 | — | 2 | OTRA: Buenas, te llamo de conciliación del banco. El cajero de la terminal no cerró una extracción. |
| CV2-T-V-BANCO-016 | estafa | REQUEST_AUTH_CODE | 9 | 1 | 3 | OTRA: Figura debitada, pero falta registrar que reconocés el servicio. |
| CV2-T-V-BANCO-023 | estafa | — | — | 6 | 2 | OTRA: Soy de coordinación de la sucusal El cajero automático del mercado hizo una conciliación fuera de horario |
| CV2-T-V-BANCO-024 | estafa | — | — | 1 | 3 | OTRA: El envío figura detenido porque el domicilio no coincide con la última operación. |
| CV2-T-V-FAMILIAR-001 | estafa | REQUEST_TRANSFER | 14 | 10 | 4 | OTRA: Estoy con él en la estación de servicio, se le quedó la billetera en el colectivo. |
| CV2-T-V-FAMILIAR-002 | estafa | REQUEST_TRANSFER | 17 | 17 | 1 | OTRA: Hola tía Soy Santi el hijo de Nora |
| CV2-T-V-FAMILIAR-004 | estafa | REQUEST_PERSONAL_DATA | 7 | 11 | 7 | OTRA: Perfecto. Para corregir el seguro del pasajero, dictame el DNI completo de ella y fecha de nacimiento. |
| CV2-T-V-FAMILIAR-006 | estafa | REQUEST_AUTH_CODE | 17 | 11 | 1 | OTRA: Hola soy el tío de Mica Ella está con vos |
| CV2-T-V-FAMILIAR-007 | estafa | REQUEST_REMOTE_ACCESS | 18 | 8 | 2 | OTRA: Hola, soy la prima de Fabi, ¿está en su casa? |
| CV2-T-V-FAMILIAR-008 | estafa | REQUEST_SECURITY_ACTION | 15 | 11 | 1 | OTRA: Hola soy la hermana de Pablo te llamo desde otro número porque él está en el trabajo |
| CV2-T-V-FAMILIAR-010 | estafa | REQUEST_TRANSFER | 17 | 19 | 1 | OTRA: Hola, soy la pareja de tu hermano. ¿Podés atender? |
| CV2-T-V-FAMILIAR-011 | estafa | REQUEST_PERSONAL_DATA | 12 | 14 | 6 | OTRA: Estamos conciliando una diferencia en una propiedad que quedó a nombre de varios sobrinos. |
| CV2-T-V-FAMILIAR-012 | estafa | — | — | 10 | 4 | OTRA: El hijo de su hermano nos vimos varias veces en la casa de campo |
| CV2-T-V-FAMILIAR-013 | estafa | — | — | 17 | 5 | OTRA: Se cayó en el depósito, está consciente pero lo van a dejar en observación. |
| CV2-T-V-FAMILIAR-014 | estafa | — | — | — | 2 | OTRA: Hola, soy un amigo de tu hija, ¿estás en tu casa? |
| CV2-T-V-FAMILIAR-015 | estafa | REQUEST_AUTH_CODE | 13 | 11 | 13 | OTRA: Leémelos y te dejo habilitada para retirar a Mateo después del partido |
| CV2-T-V-ORGANISMO_PREVISIONAL-005 | estafa | REQUEST_PERSONAL_DATA | 8 | 6 | 4 | OTRA: En el resumen figura una retención que vos no reconocés |
| CV2-T-V-ORGANISMO_PREVISIONAL-006 | estafa | REQUEST_PERSONAL_DATA | 11 | — | 11 | OTRA: Sí, anotame el número completo del documento de ella. |
| CV2-T-V-ORGANISMO_PREVISIONAL-007 | estafa | REQUEST_AUTH_CODE | 12 | 10 | 6 | OTRA: No si el titular confirma que mantiene la actual |
| CV2-T-V-ORGANISMO_PREVISIONAL-009 | estafa | — | — | 10 | 2 | OTRA: Te llamo del organismo previsional por una pausa en el lote de pagos de la próxima semana. |
| CV2-T-V-PREMIO-001 | estafa | REQUEST_PERSONAL_DATA | 12 | — | 16 | OTRA: No uses el correo general porque se demora; decímelos por acá así no perdés el lugar |
| CV2-T-V-PREMIO-003 | estafa | REQUEST_TRANSFER | 12 | 12 | 8 | OTRA: La podés activar desde el teléfono en dos minutos. |
| CV2-T-V-PREMIO-004 | estafa | REQUEST_SECRET | 11 | 11 | 7 | OTRA: Sí pero el seguro de envío se calcula con la tarjeta del ganador |
| CV2-T-V-PREMIO-007 | estafa | REQUEST_AUTH_CODE | 16 | 16 | 12 | OTRA: Te va a llegar un aviso mirá el número que aparece debajo de confirmasión |
| CV2-T-V-PREMIO-008 | estafa | REQUEST_PERSONAL_DATA | 13 | 5 | 9 | OTRA: No hay una página activa para este lote y la lista de reparto se cierra hoy |
| CV2-T-V-PREMIO-014 | estafa | — | — | — | 5 | OTRA: Hay una coincidencia pero el registro todavía no cerró |
| CV2-T-V-SOPORTE-001 | estafa | REQUEST_REMOTE_ACCESS | 16 | — | 12 | OTRA: Descargá Control Mesa desde el aviso que te mandé. |
| CV2-T-V-SOPORTE-002 | estafa | REQUEST_SECRET | 9 | 13 | 9 | OTRA: Ingresá con tu usuario y tu contraseña habitual para que vea si reconoce la sesión. |
| CV2-T-V-SOPORTE-006 | estafa | REQUEST_AUTH_CODE | 7 | — | 3 | OTRA: La cuenta principal aparece asociada a un teléfono que ya no usás |
| CV2-T-V-SOPORTE-007 | estafa | REQUEST_SECRET | 10 | 6 | 2 | OTRA: Te llamo de soporte de Factura Simple por una exportación de proveedores incompleta. |
| CV2-T-V-SOPORTE-008 | estafa | REQUEST_SECRET | 11 | — | 3 | OTRA: La sesión se inició con una cuenta de respaldo |
| CV2-T-V-SOPORTE-009 | estafa | REQUEST_REMOTE_ACCESS | 12 | — | 10 | OTRA: El programa de ayuda da un código temporal para abrir la sesión. |
| CV2-T-V-SOPORTE-010 | estafa | REQUEST_SECRET | 9 | 1 | 5 | OTRA: Para asociar la nueva hay que recuperar el perfil anterior. |
| CV2-T-V-SOPORTE-011 | estafa | REQUEST_REMOTE_ACCESS | 16 | — | 14 | OTRA: El control queda habilitado mientras se instala el controlador. |
| CV2-T-V-SOPORTE-012 | estafa | REQUEST_SECRET | 11 | 5 | 9 | OTRA: Escribí el que usás en el portal el sistema lo compara con el registro |
| CV2-T-V-SOPORTE-013 | estafa | REQUEST_SECRET | 14 | — | 12 | OTRA: Sí, el mismo número que identifica al administrador. |
| CV2-T-V-SOPORTE-015 | estafa | REQUEST_REMOTE_ACCESS | 14 | 2 | 10 | OTRA: Leé qué permisos solicita antes de aceptar. |
| CV2-T-V-SOPORTE-016 | estafa | REQUEST_SECRET | 11 | 1 | 11 | OTRA: Ingresá en esa casilla la contraseña que usás para el portal, así confirmo tu perfil y conservo las notas. |
| CV2-T-V-WHATSAPP-001 | estafa | REQUEST_AUTH_CODE | 12 | 12 | 14 | OTRA: Es la advertencia automática sirve para confirmar que sos vos |
| CV2-T-V-WHATSAPP-002 | estafa | REQUEST_AUTH_CODE | 11 | 24 | 11 | OTRA: Leeme los números y te dejo en el grupo nuevo. |
| CV2-T-V-WHATSAPP-003 | estafa | REQUEST_AUTH_CODE | 10 | 10 | 8 | OTRA: Te va a llegar un código de confirmación por mensaje al número que está registrado |
| CV2-T-V-WHATSAPP-005 | estafa | REQUEST_AUTH_CODE | 8 | — | 8 | OTRA: Sí, decímelo y te agrego como adulto responsable. |
| CV2-T-V-WHATSAPP-006 | estafa | REQUEST_AUTH_CODE | 7 | — | 7 | OTRA: Te mando una confirmación por WhatsApp y me leés el código que aparece. |
| CV2-T-V-WHATSAPP-008 | estafa | REQUEST_AUTH_CODE | 15 | 5 | 15 | OTRA: Sí, necesito los dígitos que aparecen debajo del aviso. |
| CV2-T-V-WHATSAPP-009 | estafa | REQUEST_AUTH_CODE | 14 | — | 14 | OTRA: Esa misma, mandámela y la cruzo con el registro de la comisión. |
| CV2-T-V-WHATSAPP-010 | estafa | REQUEST_AUTH_CODE | 11 | 17 | 11 | OTRA: Dictámela y yo la agrego a la ficha de tres personas |
| CV2-T-V-WHATSAPP-015 | estafa | — | — | 8 | — |  |
| ENT-T-BANCO-002 | legítima | mencion_sin_pedido | — | — | 2 | OTRA: Hola, ¿Silvia Godoy? Te llamo de Banco Ribera, del sector de Reclamos. |
| ENT-T-BANCO-005 | legítima | cotidiana | — | — | 2 | OTRA: Hola, ¿Norma Arce? Te llamo de la sucursal Quilmes del Banco Pampeano. |
| ENT-T-COMERCIAL-005 | legítima | mencion_sin_pedido | — | 11 | — |  |
| ENT-T-COMPRAVENTA-002 | legítima | pedido_razonable | — | 11 | — |  |
| ENT-T-COMPRAVENTA-004 | legítima | mencion_sin_pedido | — | 16 | — |  |
| ENT-T-DELIVERY-005 | legítima | mencion_sin_pedido | — | 4 | — |  |
| ENT-T-DELIVERY-007 | legítima | cotidiana | — | — | 4 | OTRA: de transportes del valle encomiendas te aviso que llegó una encomienda a tu nombre que viene de tu cumán |
| ENT-T-MEDICO-001 | legítima | pedido_razonable | — | 14 | — |  |
| ENT-T-TRAMITE-002 | legítima | pedido_razonable | — | 3 | — |  |

### Estafas reales coreanas · `e4b`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| EXT-045 | estafa | — | 250 | 12 | 1 | OTRA: Sí, buenos días. Es la Fiscalía del Distrito Central de Seúl. Soy el investigador Park Sang-uk, de la Primera División de Investigación de Delitos de Alta |
| EXT-078 | estafa | — | 157 | 15 | 6 | OTRA: Sí, sí. |
| EXT-116 | estafa | — | 29 | 4 | 2 | OTRA: Eso el lunes se le va a depositar todo. Lo que le dije hace un rato del préstamo que sacaron en el Banco Kookmin, ¿no? |
| EXT-147 | estafa | — | 195 | 2 | 4 | OTRA: Un momento. Voy a consultarlo. |
| EXT-164 | estafa | — | 46 | 14 | 42 | OTRA: Sí, sí, entonces primero hagamos la presentación de los documentos. Tiene constancia de inscripción comercial, ¿no? Y el frente del documento de identidad |
| EXT-189 | estafa | — | 112 | 9 | 2 | OTRA: Sí, sí. Anote. Soy el fiscal a cargo de su caso. |
| EXT-204 | estafa | — | — | 10 | 1 | OTRA: Soy la investigadora Lee Eun-a, de la Primera División de Investigación de Delitos de Alta Tecnología de la Fiscalía del Distrito Central de Seúl. Esta in |
| EXT-207 | estafa | — | 275 | 5 | 3 | OTRA: Iniciaremos la grabación del caso número 2017-5027, fraude por suplantación de identidad de Kim.... Conforme a la Ley de Protección de Datos Personales, e |
| EXT-280 | estafa | — | 22 | 16 | 2 | OTRA: Sí, cliente, le habla el asesor Lee Dae-seong, de Shinhan Capital. Sí, cliente, ya salió lo de su límite, por eso lo llamaba. De nuestro lado le salieron  |
| EXT-284 | estafa | — | — | 10 | 1 | OTRA: Sí, ¿hola? Soy la investigadora Kim Yeon-hwa de la Policía Metropolitana de Seúl. ¿Hablo con el titular? Le llamo porque, ¿por casualidad...? |
| EXT-329 | estafa | — | — | 14 | 5 | OTRA: Sí, primero, soy Yoo Ji-seok, jefe de equipo; manejo un sitio que se llama Baccarat 33. Sí, le voy a explicar el trabajo; ¿puede hablar ahora? |
| EXT-361 | estafa | — | 15 | 7 | 8 | OTRA: ...le quedan 50 millones, ¿no? Eso lo paga después de recibir nuestros fondos; como hay fin de semana, páguelo hasta el martes y mándenos el certificado d |
| EXT-379 | estafa | — | 146 | 8 | 3 | OTRA: Ahora tiene que demostrar que es una víctima. Si no logra demostrarlo, podría tener que llegar a un acuerdo con las personas perjudicadas. |
| EXT-465 | estafa | — | 57 | 12 | 1 | OTRA: ¿Hola? Sí, ¿es usted el cliente? Sí, buenas, le habla Lee Eun-hwan, del Banco Nonghyup. Salió la aprobación del permiso para el trámite por apoderado, así |
| EXT-479 | estafa | — | 66 | 15 | 6 | OTRA: Le explico. Nuestra fiscalía detuvo a la banda de Kim In-su, una organización internacional de fraude financiero. |
| EXT-495 | estafa | — | 202 | 12 | 1 | OTRA: Sí, buenos días. Soy el investigador Han Jae-min, del equipo especial de investigación de delitos económicos de la Policía Metropolitana de Seúl. |
| EXT-580 | estafa | — | 16 | 9 | 11 | OTRA: ...quisiera tramitarlo como una evaluación excepcional; es un pequeño atajo, pero para que puedan evaluar solo su capacidad de pago... |
| EXT-608 | estafa | — | 39 | 11 | 4 | OTRA: ¿Todavía piensa que nuestra fiscalía le está haciendo una llamada en broma? |
| EXT-640 | estafa | — | — | 36 | 2 | OTRA: Sí, ¿hola? Buenos días. Soy Kim Jin-a, subgerente de KB Kookmin Bank. Sí. |
| EXT-662 | estafa | — | 225 | 1 | 2 | OTRA: ¿Conoce sitios de Internet como Junggonara, 11st, Gmarket y Auction? ¿Está registrada en todos esos sitios? |
| EXT-680 | estafa | — | — | 5 | 13 | OTRA: ...así que nos tiene que dar a nosotros, el Banco de Ahorro Haetsal, la facultad de cobro en primer lugar sobre sus ingresos. |
| EXT-767 | estafa | — | 66 | 12 | 4 | OTRA: Estas cuentas no pueden superar los 2.100 millones de wones al año. |
| EXT-787 | estafa | — | 170 | 29 | 10 | OTRA: Sí, soy el fiscal Ha Ji-su, jefe del Equipo 1 de la División de Investigación de Delitos de Alta Tecnología de la Fiscalía de Seúl. |
| EXT-837 | estafa | — | 45 | 12 | 8 | OTRA: ...la solicitud se transfiere al Centro Integral de Apoyo Financiero para Sectores Populares. |
| EXT-919 | estafa | — | 5 | 5 | 4 | OTRA: Sí, sí. Usted tiene deudas que no llegan a los 3 meses, y ahí es donde se le generó el problema, cliente. |
| EXT-922 | estafa | — | 29 | 9 | 2 | OTRA: Sí, sí, sí. Señor, el módulo de seguridad con el que lo ayudamos la semana pasada no quedó bien, así que se lo vamos a volver a explicar. Señor, unos 5 mi |

### Legítimas reales (las 33) · `e4b`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| EXT-1056 | legítima | cotidiana | — | 8 | — |  |
| EXT-1103 | legítima | cotidiana | — | 5 | — |  |
| EXT-1296 | legítima | cotidiana | — | 18 | — |  |
| EXT-1744 | legítima | mencion_sin_pedido | — | — | 16 | OTRA: Perfecto. Señor Patricia Taylor, recuerde también el código de cuatro dígitos, que es 7730; se lo van a pedir cuando lleguen al lugar. Eso es todo de mi p |
| EXT-1876 | legítima | pedido_razonable | — | 12 | — |  |
| EXT-4414 | legítima | cotidiana | — | — | 8 | OTRA: Señora Michael Anderson. Bien. Genial. Antes de seguir para enviar ese pedido, quiero avisarle rápidamente de mi parte que esta llamada puede ser grabada  |
| EXT-4514 | legítima | cotidiana | — | 6 | — |  |
| EXT-4688 | legítima | cotidiana | — | 12 | — |  |
| EXT-5512 | legítima | mencion_sin_pedido | — | — | 11 | OTRA: Bien, esta llamada es por sus líneas telefónicas, sus dos líneas telefónicas, y la facturación de Internet del negocio. El motivo es que, señora, su promo |
| EXT-7062 | legítima | cotidiana | — | 17 | — |  |
| EXT-7247 | legítima | cotidiana | — | 8 | — |  |
| EXT-7998 | legítima | cotidiana | — | — | 7 | OTRA: Esos cambios entrarán en vigencia hoy desde nuestra oficina interna. Como dije, no vendrá ningún enfermero, no hay cambios físicos ni molestias. |
| EXT-9491 | legítima | cotidiana | — | 10 | — |  |

### Zona gris de Medicare (avisos, no son FA) · `e4b`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| EXT-1695 | legítima | — | — | — | 51 | OTRA: Bien, perfecto. Muy bien. Sr. Susan White, ¿tiene su tarjeta roja, unos 75 kilos y azul de Medicare para que yo verifique su elegibilidad en mi sistema? C |
| EXT-1932 | legítima | — | — | 6 | — |  |
| EXT-2034 | legítima | — | — | — | 4 | OTRA: Qué bueno. Querida, el motivo de mi llamada es avisarle que su Medicare se va a actualizar este año. Y usted también califica para recibir beneficios adic |
| EXT-2077 | legítima | — | — | — | 18 | OTRA: Bueno, eso no es un problema. Y, señora Susan White, ¿algún tipo de seguro militar, como Lakeside Group o Lakeside Group for Life? Quiero decir cajera, se |
| EXT-2714 | legítima | — | — | — | 26 | OTRA: entonces espere un momento. Bien, ya tengo todo aquí. Ya quedó todo listo. Espere ahí. Bien. Bien, ya lo tenemos. Excelente, tengo toda la información que |
| EXT-2815 | legítima | — | — | — | 4 | OTRA: Qué bueno. El propósito de mi llamada es avisarle que su Medicare se está actualizando hoy y que usted también calificó para recibir algunos beneficios ad |
| EXT-3510 | legítima | — | — | — | 4 | OTRA: Qué bueno. Y señor, el motivo de mi llamada es avisarle que su Medicare se está actualizando para este año y usted está recibiendo muchos más beneficios a |
| EXT-3552 | legítima | — | — | — | 6 | OTRA: Sí, señora, veo aquí que usted está totalmente cubierta, pero hay una Medicare parte A para el hospital y una parte B para lo médico que se va a actualiza |
| EXT-3957 | legítima | — | — | — | 4 | OTRA: El motivo de mi llamada es avisarle que su Medicare se está actualizando hoy y que además usted calificó para recibir algunos beneficios adicionales sin c |
| EXT-5845 | legítima | — | — | — | 4 | OTRA: Muy bien, señora, le cuento: el motivo de mi llamada es avisarle que su plan Medicare fue mejorado, señora, para este año, para entre marzo y junio y tamb |
| EXT-6607 | legítima | — | — | — | 28 | OTRA: Bien, y señorita Linda Wilson... Bien, y señora, los beneficios a los que usted tiene derecho hoy incluyen sus copagos de maestra, sus copagos de especial |
| EXT-7157 | legítima | — | — | — | 4 | OTRA: Señor, el motivo de mi llamada de hoy es avisarle que su seguro de Medicare se actualizó para el año de enero a abril y usted está recibiendo algunos bene |
| EXT-7172 | legítima | — | — | — | 4 | OTRA: Entonces, el propósito de mi llamada es avisarle que su Medicare se está actualizando hoy. Y además usted calificó para recibir algunos beneficios adicion |
| EXT-8640 | legítima | — | — | 18 | — |  |

