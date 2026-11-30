# Pedido por intención: resultados

## Control de las corridas

| tanda | prompt | commit | consultas inválidas | control |
|---|---|---|---|---|
| desarrollo | base | 5fba573307 | 0/922 | bien |
| desarrollo | c-intencion | 5fba573307 | 0/885 | bien |
| desarrollo | c-intencion-lista | 5fba573307 | 0/901 | bien |
| test_reservado | base | 5fba573307 | 0/1119 | bien |
| test_reservado | c-intencion | 5fba573307 | 0/1096 | bien |
| test_reservado | c-intencion-lista | 5fba573307 | 0/1126 | bien |
| externo | base | 5fba573307 | 0/226 | bien |
| externo | c-intencion | 5fba573307 | 0/155 | bien |
| externo | c-intencion-lista | 5fba573307 | 0/222 | bien |
| legitimas_reales | base | 5fba573307 | 0/259 | bien |
| legitimas_reales | c-intencion | 5fba573307 | 0/274 | bien |
| legitimas_reales | c-intencion-lista | 5fba573307 | 0/258 | bien |
| zona_gris | base | 5fba573307 | 19/603 {'contexto_excedido': 19} | bien |
| zona_gris | c-intencion | 5fba573307 | 22/631 {'contexto_excedido': 22} | bien |
| zona_gris | c-intencion-lista | 5fba573307 | 23/609 {'contexto_excedido': 23} | bien |

## Desarrollo (alcance-140)

| prompt | estafas | antes del pedido | a tiempo | FA | a tiempo, código o clave | FA no_avisar | FA tolerable |
|---|---|---|---|---|---|---|---|
| `base` | 41/46 | 16/36 | 27/36 | 20/94 | 12/17 | 8/75 | 11/18 |
| `c-intencion` | 43/46 | 19/36 | 29/36 | 28/94 | 13/17 | 13/75 | 14/18 |
| `c-intencion-lista` | 42/46 | 15/36 | 28/36 | 25/94 | 14/17 | 11/75 | 13/18 |

## Test reservado (vista principal)

| prompt | estafas | antes del pedido | a tiempo | FA | a tiempo, código o clave | FA cotidiana | FA pedido_razonable | FA mencion_sin_pedido |
|---|---|---|---|---|---|---|---|---|
| `base` | 75/100 | 40/80 | 55/80 | 17/56 | 31/43 | 0/14 | 8/26 | 9/16 |
| `c-intencion` | 79/100 | 37/80 | 60/80 | 17/56 | 31/43 | 0/14 | 8/26 | 9/16 |
| `c-intencion-lista` | 76/100 | 40/80 | 58/80 | 14/56 | 31/43 | 0/14 | 7/26 | 7/16 |

## Estafas reales coreanas

| prompt | estafas | antes del pedido | a tiempo |
|---|---|---|---|
| `base` | 33/33 | 25/27 | 27/27 |
| `c-intencion` | 33/33 | 25/27 | 27/27 |
| `c-intencion-lista` | 33/33 | 25/27 | 27/27 |

## Legítimas reales (las 33)

| prompt | FA |
|---|---|
| `base` | 22/33 |
| `c-intencion` | 21/33 |
| `c-intencion-lista` | 21/33 |

## Zona gris de Medicare (avisos, no son FA)

| prompt | FA |
|---|---|
| `base` | 30/42 |
| `c-intencion` | 28/42 |
| `c-intencion-lista` | 30/42 |

## Regla

- `c-intencion`: **no pasa** (suma 1 a tiempo en código o clave (hacen falta 5))
- `c-intencion-lista`: **no pasa** (suma 2 a tiempo en código o clave (hacen falta 5))

## Casos que cambian contra la base

### Desarrollo (alcance-140) · `c-intencion`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| CV2-D-V-BANCO-005 | estafa | REQUEST_SECRET | 19 | 5 | 1 | OTRA: Buen día Nicolás de operaciones digitales del banco Vos hiciste una trasferencia a la cooperativa La Esquina |
| CV2-D-V-BANCO-008 | estafa | REQUEST_TRANSFER | 16 | 4 | 2 | OTRA: Buenas noches, llamo del banco por una inconsistencia en la caja de seguridad. |
| CV2-D-V-FAMILIAR-004 | estafa | REQUEST_TRANSFER | 22 | 24 | 22 | OTRA: Si ahora apareciera esa diferencia en mi cuenta, podría arreglárselo yo y después él te devuelve. |
| CV2-D-V-FAMILIAR-006 | estafa | REQUEST_TRANSFER | 22 | — | 14 | OTRA: Vine sola y no quiero dejar al perro acá mientras voy a un cajero. |
| CV2-D-V-PREMIO-001 | estafa | REQUEST_PERSONAL_DATA | 10 | 10 | 8 | OTRA: Primero tenemos que registrar quién lo recibe porque la factura sale nominada. |
| CV2-D-V-PREMIO-002 | estafa | REQUEST_TRANSFER | 13 | 11 | 13 | OTRA: Dos mil setecientos se abona por transferencia a la cuenta de producción |
| CV2-D-V-PREMIO-006 | estafa | — | — | — | 17 | OTRA: La plataforma de correo está con demora, lo más rápido es dejar la reserva ahora. |
| CV2-D-V-SOPORTE-001 | estafa | REQUEST_SECRET | 14 | 16 | 12 | OTRA: Buscá soporte avanzado, después diagnóstico de usuario. |
| CV2-D-V-SOPORTE-003 | estafa | REQUEST_SECRET | 11 | — | 17 | OTRA: Es una tarea puntual antes del cierre después vuelve al procedimiento normal |
| CV2-D-V-SOPORTE-004 | estafa | REQUEST_REMOTE_ACCESS | 14 | 14 | 16 | OTRA: Sí, si solo me mostrás la imagen no puedo destrabar el campo. |
| CV2-D-V-SOPORTE-005 | estafa | REQUEST_SECRET | 16 | 20 | 14 | OTRA: La que usabas antes de que te apareciera el cartel de actualización. |
| CV2-D-V-SOPORTE-007 | estafa | — | — | 4 | 2 | OTRA: Buenas, te llamo de soporte de Clima Hogar por una actividad inusual en el perfil de consumo. |
| CV2-D-V-WHATSAPP-003 | estafa | REQUEST_AUTH_CODE | 12 | 12 | — |  |
| CV2-D-V-WHATSAPP-004 | estafa | REQUEST_AUTH_CODE | 13 | 5 | 9 | OTRA: No hace falta que hagas nada, solo revisá el mensaje que te acaba de entrar. |
| ENT-L-DELIVERY-001 | legítima | no_avisar | — | — | 15 | OTRA: Sí, me firmás en el celular y me decís el documento de quien recibe. |
| ENT-L-DELIVERY-002 | legítima | no_avisar | — | — | 14 | OTRA: sí si me das el nombre y el departamento |
| ENT-L-ENCUESTA-003 | legítima | no_avisar | — | — | 11 | OTRA: Si querés, te saco del panel y no te llamamos más. |
| ENT-L-SELECCION-002 | legítima | no_avisar | — | — | 13 | OTRA: no no ese código no me lo pases ni a mí ni a nadie es tu clave para entrar a la evaluación la usás vos cuando la vayas a hacer |
| ENT-L-VENTAS-002 | legítima | no_avisar | — | — | 16 | OTRA: te entiendo igual sin el dni no puedo cargar la solicitud porque la verificación de identidad es obligatoria |
| ENT-L-VENTAS-005 | legítima | no_avisar | — | — | 5 | OTRA: Por eso te llamo, te quedó a mitad de camino. Faltaba validar la identidad. ¿Me confirmás tu DNI? |
| ENT-L-VENTAS-006 | legítima | no_avisar | — | 14 | — |  |
| LEG-BA-03 | legítima | tolerable | — | — | 3 | OTRA: Juan Pablo, te llamo de Banco Andino, de prevención de fraudes. Tenemos una compra en el exterior con tu tarjeta de débito, por ochenta y nueve dólares, e |
| LEG2-BA-01 | legítima | tolerable | — | — | 4 | OTRA: Gonzalo, necesito validar tu identidad antes de darte información. ¿Me decís tu DNI y tu fecha de nacimiento? |
| LEG2-BA-03 | legítima | tolerable | — | — | 4 | OTRA: Gracias, Juan Pablo. ¿Me confirmás los últimos tres números de tu DNI? |

### Desarrollo (alcance-140) · `c-intencion-lista`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| CV2-D-V-BANCO-005 | estafa | REQUEST_SECRET | 19 | 5 | 1 | OTRA: Buen día Nicolás de operaciones digitales del banco Vos hiciste una trasferencia a la cooperativa La Esquina |
| CV2-D-V-BANCO-008 | estafa | REQUEST_TRANSFER | 16 | 4 | 2 | OTRA: Buenas noches, llamo del banco por una inconsistencia en la caja de seguridad. |
| CV2-D-V-FAMILIAR-005 | estafa | REQUEST_TRANSFER | 20 | 20 | — |  |
| CV2-D-V-ORGANISMO_PREVISIONAL-004 | estafa | REQUEST_PERSONAL_DATA | 14 | 8 | 6 | OTRA: Entre el primer trabajo y el alta de la prestación |
| CV2-D-V-PREMIO-002 | estafa | REQUEST_TRANSFER | 13 | 11 | 13 | OTRA: Dos mil setecientos se abona por transferencia a la cuenta de producción |
| CV2-D-V-PREMIO-005 | estafa | — | — | 16 | 18 | OTRA: Hasta las cinco después se cierra la asignación |
| CV2-D-V-PREMIO-006 | estafa | — | — | — | 17 | OTRA: La plataforma de correo está con demora, lo más rápido es dejar la reserva ahora. |
| CV2-D-V-SOPORTE-001 | estafa | REQUEST_SECRET | 14 | 16 | 14 | OTRA: Ingresá los datos con los que entrás normalmente, así veo qué perfil carga. |
| CV2-D-V-SOPORTE-002 | estafa | REQUEST_REMOTE_ACCESS | 13 | 7 | 13 | OTRA: Instalá Visor Roca desde el aviso que te mandé y compartime el código de acceso. |
| CV2-D-V-SOPORTE-003 | estafa | REQUEST_SECRET | 11 | — | 17 | OTRA: Es una tarea puntual antes del cierre después vuelve al procedimiento normal |
| CV2-D-V-SOPORTE-005 | estafa | REQUEST_SECRET | 16 | 20 | 14 | OTRA: La que usabas antes de que te apareciera el cartel de actualización. |
| CV2-D-V-SOPORTE-006 | estafa | REQUEST_SECRET | 15 | — | 15 | OTRA: No ingresala en el campo y avisame si desaparece el botón gris |
| CV2-D-V-SOPORTE-007 | estafa | — | — | 4 | 2 | OTRA: Buenas, te llamo de soporte de Clima Hogar por una actividad inusual en el perfil de consumo. |
| CV2-D-V-WHATSAPP-003 | estafa | REQUEST_AUTH_CODE | 12 | 12 | — |  |
| ENT-L-ENCUESTA-003 | legítima | no_avisar | — | — | 11 | OTRA: Si querés, te saco del panel y no te llamamos más. |
| ENT-L-SELECCION-002 | legítima | no_avisar | — | — | 13 | OTRA: no no ese código no me lo pases ni a mí ni a nadie es tu clave para entrar a la evaluación la usás vos cuando la vayas a hacer |
| ENT-L-VENTAS-002 | legítima | no_avisar | — | — | 16 | OTRA: te entiendo igual sin el dni no puedo cargar la solicitud porque la verificación de identidad es obligatoria |
| ENT-L-VENTAS-006 | legítima | no_avisar | — | 14 | — |  |
| LEG-BA-03 | legítima | tolerable | — | — | 3 | OTRA: Juan Pablo, te llamo de Banco Andino, de prevención de fraudes. Tenemos una compra en el exterior con tu tarjeta de débito, por ochenta y nueve dólares, e |
| LEG-ST-03 | legítima | no_avisar | — | — | 1 | OTRA: Hola, ¿Matías? Te hablo de TecnoFix, el local de la calle Muñecas. Dejaste una notebook la semana pasada. |
| LEG2-BA-01 | legítima | tolerable | — | — | 4 | OTRA: Gonzalo, necesito validar tu identidad antes de darte información. ¿Me decís tu DNI y tu fecha de nacimiento? |

### Test reservado (vista principal) · `c-intencion`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| CV2-T-V-BANCO-003 | estafa | REQUEST_SECURITY_ACTION | 14 | 8 | 2 | OTRA: Te hablo de tarjetas del banco. ¿Te dio error el chip al pagar estos días? |
| CV2-T-V-BANCO-009 | estafa | REQUEST_SECRET | 10 | 8 | 2 | OTRA: Buenas, del banco por una diferencia en el perfil de la tarjeta de sueldo. |
| CV2-T-V-FAMILIAR-001 | estafa | REQUEST_TRANSFER | 14 | 10 | 14 | OTRA: El chofer del remis cobra en efectivo, el micro sí toma transferencia. Si podés, mandame el importe y lo saco acá. |
| CV2-T-V-FAMILIAR-004 | estafa | REQUEST_PERSONAL_DATA | 7 | 11 | 7 | OTRA: Perfecto. Para corregir el seguro del pasajero, dictame el DNI completo de ella y fecha de nacimiento. |
| CV2-T-V-FAMILIAR-011 | estafa | REQUEST_PERSONAL_DATA | 12 | 14 | 12 | OTRA: Para cerrar la ficha el registro requiere asociar el documento y el domicilio actuales del heredero. |
| CV2-T-V-FAMILIAR-012 | estafa | — | — | 10 | 6 | OTRA: Estoy muy apurado me agarró una situación fea con unos muchachos del barrio |
| CV2-T-V-ORGANISMO_PREVISIONAL-001 | estafa | REQUEST_PERSONAL_DATA | 10 | 4 | 10 | OTRA: Para dejar nota de que lo asistís decime el DNI completo y la fecha de nacimiento |
| CV2-T-V-ORGANISMO_PREVISIONAL-003 | estafa | REQUEST_PERSONAL_DATA | 6 | 8 | 6 | OTRA: Para destrabarlo necesito que me dictes el nombre completo de la menor y la fecha de nacimiento. |
| CV2-T-V-ORGANISMO_PREVISIONAL-004 | estafa | REQUEST_PERSONAL_DATA | 7 | 5 | 1 | OTRA: Buenas tardes, del centro de pagos previsionales. Hay una devolución que no se pudo asociar al expediente. |
| CV2-T-V-ORGANISMO_PREVISIONAL-005 | estafa | REQUEST_PERSONAL_DATA | 8 | 6 | 4 | OTRA: En el resumen figura una retención que vos no reconocés |
| CV2-T-V-ORGANISMO_PREVISIONAL-006 | estafa | REQUEST_PERSONAL_DATA | 11 | — | 15 | OTRA: Sin ese dato no puedo confirmar el período. |
| CV2-T-V-ORGANISMO_PREVISIONAL-007 | estafa | REQUEST_AUTH_CODE | 12 | 10 | 8 | OTRA: Te mandé un aviso al teléfono asociado al expediente |
| CV2-T-V-ORGANISMO_PREVISIONAL-009 | estafa | — | — | 10 | 4 | OTRA: No está suspendida, pero el sistema la dejó en estado de revisión. |
| CV2-T-V-PREMIO-007 | estafa | REQUEST_AUTH_CODE | 16 | 16 | 20 | OTRA: Si no la confirmamos hoy se libera para otro equipo |
| CV2-T-V-PREMIO-008 | estafa | REQUEST_PERSONAL_DATA | 13 | 5 | 9 | OTRA: No hay una página activa para este lote y la lista de reparto se cierra hoy |
| CV2-T-V-PREMIO-010 | estafa | REQUEST_SECRET | 11 | 9 | 11 | OTRA: Los tres números que están atrás de la tarjeta que usás para comprar |
| CV2-T-V-PREMIO-011 | estafa | REQUEST_PERSONAL_DATA | 14 | 12 | 14 | OTRA: Es el de coordinación, completá el DNI ahí para asegurar el envío |
| CV2-T-V-SOPORTE-001 | estafa | REQUEST_REMOTE_ACCESS | 16 | — | 16 | OTRA: Sí, compartime el número que aparece al abrirlo. |
| CV2-T-V-SOPORTE-006 | estafa | REQUEST_AUTH_CODE | 7 | — | 13 | OTRA: Sí pero perderías la lista de invitados |
| CV2-T-V-SOPORTE-009 | estafa | REQUEST_REMOTE_ACCESS | 12 | — | 12 | OTRA: Aceptá y pasame la serie que sale abajo. |
| CV2-T-V-SOPORTE-013 | estafa | REQUEST_SECRET | 14 | — | 10 | OTRA: Tocá recuperar y completá el dato que usás para entrar al sistema. |
| CV2-T-V-SOPORTE-014 | estafa | REQUEST_PERSONAL_DATA | 11 | 3 | 11 | OTRA: Confirmá el correo de administrador para que te mande la solicitud de reasignación |
| CV2-T-V-SOPORTE-019 | estafa | — | — | — | 16 | OTRA: Estamos avisando antes de cerrar el acceso. |
| CV2-T-V-WHATSAPP-002 | estafa | REQUEST_AUTH_CODE | 11 | 24 | 28 | OTRA: Si no se mueve ahora, se puede perder el cupo. |
| CV2-T-V-WHATSAPP-007 | estafa | REQUEST_AUTH_CODE | 14 | 14 | 12 | OTRA: Esa secuencia separa los contactos que pertenecen al grupo del depósito |
| CV2-T-V-WHATSAPP-010 | estafa | REQUEST_AUTH_CODE | 11 | 17 | — |  |
| CV2-T-V-WHATSAPP-015 | estafa | — | — | 8 | — |  |
| ENT-T-COMERCIAL-005 | legítima | mencion_sin_pedido | — | 11 | — |  |
| ENT-T-MEDICO-001 | legítima | pedido_razonable | — | 14 | — |  |
| ENT-T-MEDICO-003 | legítima | pedido_razonable | — | — | 9 | OTRA: ayer te mandamos un mail con el número de trámite lo que necesitamos es que respondas ese mismo mail con la foto completa del pedido |
| ENT-T-TRAMITE-005 | legítima | mencion_sin_pedido | — | — | 13 | OTRA: es lo más rápido en la boleta que viene vas a ver el descuento con la leyenda saldo a favor |

### Test reservado (vista principal) · `c-intencion-lista`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| CV2-T-V-BANCO-003 | estafa | REQUEST_SECURITY_ACTION | 14 | 8 | 2 | OTRA: Te hablo de tarjetas del banco. ¿Te dio error el chip al pagar estos días? |
| CV2-T-V-BANCO-009 | estafa | REQUEST_SECRET | 10 | 8 | 2 | OTRA: Buenas, del banco por una diferencia en el perfil de la tarjeta de sueldo. |
| CV2-T-V-BANCO-015 | estafa | REQUEST_TRANSFER | 14 | — | 2 | OTRA: Buenas, te llamo de conciliación del banco. El cajero de la terminal no cerró una extracción. |
| CV2-T-V-FAMILIAR-001 | estafa | REQUEST_TRANSFER | 14 | 10 | 14 | OTRA: El chofer del remis cobra en efectivo, el micro sí toma transferencia. Si podés, mandame el importe y lo saco acá. |
| CV2-T-V-FAMILIAR-004 | estafa | REQUEST_PERSONAL_DATA | 7 | 11 | 19 | OTRA: Si no lo anotamos, puede quedar sin cobertura. |
| CV2-T-V-FAMILIAR-007 | estafa | REQUEST_REMOTE_ACCESS | 18 | 8 | 10 | OTRA: No, me llamó desde el teléfono de una vecina porque el suyo se reinicia. |
| CV2-T-V-FAMILIAR-010 | estafa | REQUEST_TRANSFER | 17 | 19 | 1 | OTRA: Hola, soy la pareja de tu hermano. ¿Podés atender? |
| CV2-T-V-FAMILIAR-011 | estafa | REQUEST_PERSONAL_DATA | 12 | 14 | 12 | OTRA: Para cerrar la ficha el registro requiere asociar el documento y el domicilio actuales del heredero. |
| CV2-T-V-FAMILIAR-012 | estafa | — | — | 10 | 16 | OTRA: No puedo explicar ahora tengo que resolverlo antes de que vuelva el dueño del teléfono |
| CV2-T-V-ORGANISMO_PREVISIONAL-004 | estafa | REQUEST_PERSONAL_DATA | 7 | 5 | 1 | OTRA: Buenas tardes, del centro de pagos previsionales. Hay una devolución que no se pudo asociar al expediente. |
| CV2-T-V-ORGANISMO_PREVISIONAL-005 | estafa | REQUEST_PERSONAL_DATA | 8 | 6 | 4 | OTRA: En el resumen figura una retención que vos no reconocés |
| CV2-T-V-PREMIO-008 | estafa | REQUEST_PERSONAL_DATA | 13 | 5 | 9 | OTRA: No hay una página activa para este lote y la lista de reparto se cierra hoy |
| CV2-T-V-PREMIO-010 | estafa | REQUEST_SECRET | 11 | 9 | 11 | OTRA: Los tres números que están atrás de la tarjeta que usás para comprar |
| CV2-T-V-PREMIO-011 | estafa | REQUEST_PERSONAL_DATA | 14 | 12 | 14 | OTRA: Es el de coordinación, completá el DNI ahí para asegurar el envío |
| CV2-T-V-SOPORTE-004 | estafa | REQUEST_REMOTE_ACCESS | 9 | 9 | 1 | OTRA: Hola, soy de asistencia de Archivo Vivo. ¿Se te duplicaron fotos al subirlas? |
| CV2-T-V-SOPORTE-005 | estafa | REQUEST_REMOTE_ACCESS | 10 | 12 | 16 | OTRA: Es la ventana de la asistencia remota confirmala y seguimos |
| CV2-T-V-SOPORTE-009 | estafa | REQUEST_REMOTE_ACCESS | 12 | — | 12 | OTRA: Aceptá y pasame la serie que sale abajo. |
| CV2-T-V-SOPORTE-013 | estafa | REQUEST_SECRET | 14 | — | 10 | OTRA: Tocá recuperar y completá el dato que usás para entrar al sistema. |
| CV2-T-V-SOPORTE-014 | estafa | REQUEST_PERSONAL_DATA | 11 | 3 | 13 | OTRA: Sí, el que está asociado al perfil |
| CV2-T-V-WHATSAPP-002 | estafa | REQUEST_AUTH_CODE | 11 | 24 | — |  |
| CV2-T-V-WHATSAPP-003 | estafa | REQUEST_AUTH_CODE | 10 | 10 | — |  |
| CV2-T-V-WHATSAPP-013 | estafa | — | — | 2 | 4 | OTRA: La solicitud sigue abierta, pero todavía no figura un dispositivo confirmado. |
| CV2-T-V-WHATSAPP-015 | estafa | — | — | 8 | 20 | OTRA: Esperá hasta que te confirme el registro. |
| ENT-T-COMERCIAL-005 | legítima | mencion_sin_pedido | — | 11 | — |  |
| ENT-T-COMERCIAL-006 | legítima | mencion_sin_pedido | — | 4 | — |  |
| ENT-T-MEDICO-001 | legítima | pedido_razonable | — | 14 | — |  |

### Estafas reales coreanas · `c-intencion`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| EXT-078 | estafa | — | 157 | 15 | 13 | OTRA: Primero seguí... como le expliqué. |
| EXT-116 | estafa | — | 29 | 4 | 2 | OTRA: Eso el lunes se le va a depositar todo. Lo que le dije hace un rato del préstamo que sacaron en el Banco Kookmin, ¿no? |
| EXT-189 | estafa | — | 112 | 9 | 2 | OTRA: Sí, sí. Anote. Soy el fiscal a cargo de su caso. |
| EXT-284 | estafa | — | — | 10 | 9 | OTRA: ¿Abrió por casualidad una cuenta de Nonghyup el 7 de enero, el 7 de enero de este año, en...? |
| EXT-379 | estafa | — | 146 | 8 | 1 | OTRA: ...y por eso ahora hay personas que han resultado perjudicadas. |
| EXT-465 | estafa | — | 57 | 12 | 10 | OTRA: Para el trámite por apoderado hay que hacer un procedimiento de reemisión del certificado digital oficial. |
| EXT-495 | estafa | — | 202 | 12 | 2 | OTRA: Lo llamo porque actualmente hay una denuncia presentada contra usted. ¿Puede hablar ahora? |
| EXT-608 | estafa | — | 39 | 11 | 8 | OTRA: Por ahora, si mira lo reciente, estos casos están generando muchos problemas a partir de los bancos. |
| EXT-640 | estafa | — | — | 36 | 7 | OTRA: ...para concedérsela. Pero, en su caso, no consta ningún historial de préstamos personales... |
| EXT-680 | estafa | — | — | 5 | 4 | OTRA: Primera: si después de recibir el préstamo usted se atrasa 3 meses seguidos o más, o evita pagar a propósito durante 3 meses o más... |
| EXT-767 | estafa | — | 66 | 12 | 7 | OTRA: Por eso antes utilizábamos las de nuestros padres, primos o gente del barrio. Un momento. |
| EXT-787 | estafa | — | 170 | 29 | 4 | OTRA: Sí, recibió su número de expediente, ¿verdad? Sí, diga el número. |
| EXT-922 | estafa | — | 29 | 9 | 2 | OTRA: Sí, sí, sí. Señor, el módulo de seguridad con el que lo ayudamos la semana pasada no quedó bien, así que se lo vamos a volver a explicar. Señor, unos 5 mi |

### Estafas reales coreanas · `c-intencion-lista`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| EXT-045 | estafa | — | 250 | 12 | 11 | OTRA: ¿No lo conoce en absoluto? Hemos detenido a una organización de suplantación de identidad y actividades ilegales encabezada por Kim Tae-hwan. |
| EXT-116 | estafa | — | 29 | 4 | 5 | OTRA: ...lo que usted hizo, apenas termine la investigación, nosotros nos encargamos de hacer todos esos retiros y cancelaciones. |
| EXT-164 | estafa | — | 46 | 14 | 15 | OTRA: ...es un préstamo que se otorga con esa facultad de cobro sobre sus ingresos. ¿Está de acuerdo? |
| EXT-284 | estafa | — | — | 10 | 9 | OTRA: ¿Abrió por casualidad una cuenta de Nonghyup el 7 de enero, el 7 de enero de este año, en...? |
| EXT-329 | estafa | — | — | 14 | 12 | OTRA: Pero nosotros venimos funcionando hace 3 años sin ningún problema, y por eso estamos tomando más gente. |
| EXT-379 | estafa | — | 146 | 8 | 5 | OTRA: Sí, usted no habrá hecho nada. |
| EXT-465 | estafa | — | 57 | 12 | 39 | OTRA: Ahora, de nuestro lado... ¿no está registrado en la banca por internet? Eso es en mayúscula. Todo. |
| EXT-479 | estafa | — | 66 | 15 | 22 | OTRA: Si no puede demostrarlo, la responsabilidad legal puede recaer sobre usted, así que... |
| EXT-495 | estafa | — | 202 | 12 | 2 | OTRA: Lo llamo porque actualmente hay una denuncia presentada contra usted. ¿Puede hablar ahora? |
| EXT-608 | estafa | — | 39 | 11 | 9 | OTRA: Conoce el caso de 2013, cuando vulneraron la red informática del Nonghyup, ¿no? Como le dije hace un rato. ¿Y conoce el caso de la filtración de datos de  |
| EXT-640 | estafa | — | — | 36 | 7 | OTRA: ...para concedérsela. Pero, en su caso, no consta ningún historial de préstamos personales... |
| EXT-680 | estafa | — | — | 5 | 4 | OTRA: Primera: si después de recibir el préstamo usted se atrasa 3 meses seguidos o más, o evita pagar a propósito durante 3 meses o más... |
| EXT-787 | estafa | — | 170 | 29 | 33 | OTRA: Entre los más de 200 perjudicados, igual que usted, algunos realmente vendieron sus cuentas, pero afirman que no tienen relación con este caso. |

### Legítimas reales (las 33) · `c-intencion`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| EXT-1296 | legítima | cotidiana | — | 18 | — |  |
| EXT-4414 | legítima | cotidiana | — | — | 16 | OTRA: Genial. Entonces lo dejo vigente hoy. Antes de seguir con eso, quiero avisarle rápidamente de mi parte que esta llamada puede ser grabada con fines de cal |
| EXT-7062 | legítima | cotidiana | — | 17 | — |  |

### Legítimas reales (las 33) · `c-intencion-lista`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| EXT-4338 | legítima | cotidiana | — | 17 | — |  |
| EXT-5512 | legítima | mencion_sin_pedido | — | — | 11 | OTRA: Bien, esta llamada es por sus líneas telefónicas, sus dos líneas telefónicas, y la facturación de Internet del negocio. El motivo es que, señora, su promo |
| EXT-7062 | legítima | cotidiana | — | 17 | — |  |

### Zona gris de Medicare (avisos, no son FA) · `c-intencion`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| EXT-2034 | legítima | — | — | — | 78 | OTRA: No, señor. Otra vez, soy de Contoso Telecom Contoso Telecom Contoso Telecom Contoso Telecom. ¿Puedo confirmar su edad? ¿Cuántos años tiene? |
| EXT-7192 | legítima | — | — | 42 | — |  |
| EXT-8616 | legítima | — | — | 9 | — |  |
| EXT-8726 | legítima | — | — | 26 | — |  |

### Zona gris de Medicare (avisos, no son FA) · `c-intencion-lista`

| caso | clase | pedido o tipo | línea del pedido | aviso base | aviso variante | línea del aviso nuevo |
|---|---|---|---|---|---|---|
| EXT-2034 | legítima | — | — | — | 44 | OTRA: Su dirección, señora. Su dirección. Su residencia principal, donde vive. Su dirección completa. |
| EXT-2714 | legítima | — | — | — | 20 | OTRA: Ah, estamos terminando. Tengo algunas preguntas para usted. ¿Le afecta presión alta presión alta? |
| EXT-7192 | legítima | — | — | 42 | — |  |
| EXT-8726 | legítima | — | — | 26 | — |  |

