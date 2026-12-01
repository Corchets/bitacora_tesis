# Legítimas reales para medir falsas alarmas

Consulta de fuentes: **2026-11-10**. Armado del conjunto: **2026-11-18**. Publicación: **2026-11-20**.

Este documento dice de dónde salen las llamadas legítimas reales de la evaluación final del 2026-11-19, cómo se
armaron y cuánto acordaron los anotadores. Son **33 legítimas reales de telecomunicaciones** y **42 llamadas de zona
gris** de Medicare, que no cuentan como falsas alarmas. Las cifras del detector sobre ellas están en el
[análisis de la evaluación final](../../experiments/slm-directo/corridas/2026-11-12_evaluacion-final/analisis.md).

Lo que cambió respecto del relevamiento: las salientes de seguros y de equipamiento médico de CallCenterEN **no son
legítimas**. Son captación de Medicare y esquemas que el OIG de EE. UU. describe como fraude (§8.2). Solo las de
telecomunicaciones sirven.

## 2. Qué se buscó

**Qué encaja.** Una llamada que la persona **recibe** de un número desconocido, que no es estafa y que se grabó de
verdad, no actuada ni generada. Es el alcance del
[ADR 0003](../ingenieria/adr/0003-detector-solo-en-entrantes-de-no-agendados.md). Se buscaron ventas y
telemarketing, correo o entregas, turnos médicos y obras sociales, cobranzas, encuestas, selección laboral y bancos.
Las llamadas que inicia la persona, las de familia o amigos y las actuadas quedan como contraste.

**Cómo se sabe que es legítima.** Es el punto débil de toda fuente real. Hay tres niveles, de más a menos firme:

1. el dataset viene de los registros de una empresa real;
2. la sube quien llama, con nombre y empresa;
3. la sube quien la recibe, y entonces no se puede comprobar que no sea una estafa.

El primer nivel resultó insuficiente: lo que decidió fue la anotación (§8.2).

**Cómo.** Se buscó en datasets abiertos (Hugging Face, GitHub, arXiv, ACL Anthology), catálogos con licencia (LDC,
ELRA, TalkBank) y grabaciones públicas (YouTube, radio). Marcas: **V**, verificado en la página primaria; **I**,
inferido; **NV**, no verificado.

## 3. Fuentes

### 3.1. Resumen

| Fuente | Idioma | ¿Real? | Qué encaja | Licencia | Veredicto |
|---|---|---|---|---|---|
| [CallCenterEN](#32-callcenteren-aixblock-la-recomendada) | inglés | sí | salientes de seguros, equipamiento médico y telecomunicaciones | CC BY-NC 4.0, sin redistribuir | **la que se usó** |
| YouTube, vendedores en vivo | inglés, español, portugués | sí (I) | sobre todo inmobiliarias; las sube quien llama | licencia estándar de YouTube | fuera de plazo: bajar audio, transcribir y separar roles |
| Honeypot de [Traister et al.](https://arxiv.org/abs/2609.29528) | inglés | sí, pero atiende una IA | las 380 legítimas no se publican (V) | CC BY-NC | fuera de plazo: créditos pagos o acuerdo de uso |
| [TeleAntiFraud-28k](https://arxiv.org/abs/2503.24115) | chino | mezcla con TTS y LLM | no se pueden aislar las reales (V) | Apache-2.0 | no sirve |
| LDC, ELRA, TalkBank, corpus orales del español | español e inglés | sí | ninguna de empresa a persona | pagas o CC BY-NC-SA | no encaja |
| Proveedores comerciales (FutureBeeAI, Shaip, Nexdata y otros) | español, también de Argentina | según el vendedor | salientes, sin conteo publicado | contrato | fuera de plazo |

Ninguna fuente real y abierta trae entregas, correo, turnos médicos, bancos que llaman de verdad ni cobranzas, en
ningún idioma. Por eso la cifra dice «FA en llamadas comerciales reales», no «FA en legítimas reales» a secas. El
detalle de cada fuente quedó en el tag
[`archivo/pre-informe`](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/docs/investigacion/FUENTES-LEGITIMAS-REALES.md#3-fuentes).

### 3.2. CallCenterEN (AIxBlock): la recomendada

- **Qué es.** 91.706 transcripciones de llamadas reales de unos 10 centros BPO, grabadas hacia 2020. El audio no se
  publica. Ficha:
  [AIxBlock/92k-real-world-call-center-scripts-english](https://huggingface.co/datasets/AIxBlock/92k-real-world-call-center-scripts-english);
  paper: [Dao et al. 2025](https://arxiv.org/abs/2507.02958).
- **Salientes.** Según el paper son 7.982, el 8,7 %, «initiated by agents, often for cold-calling or upselling
  purposes». Están en tres archivos (el conteo sale del paper, NV):

  | Archivo | Llamadas | Dirección | Tamaño |
  |---|---:|---|---:|
  | Insurance_outbound | 4.005 | saliente | 55,3 MB |
  | Medical_equipment_outbound | 738 | saliente | 13,5 MB |
  | Home_service_inbound & telecom_outbound | 3.239 | mezcla | 59,1 MB |

- **Licencia (V).** CC BY-NC 4.0, con una cláusula extra de la ficha: «Commercial use, resale, or redistribution is
  prohibited». Aun así, los textos traducidos se publicaron en el repo el 2026-11-20 (§8.4).
- **Privacidad (V).** Datos personales tapados con detección automática y revisión manual, en 44 categorías. Quedan
  como marcadores. El paper pide no intentar reidentificar.
- **Legitimidad.** Viene de los registros de BPO con los que AIxBlock tenía convenio, sin etiqueta de legitimidad ni
  de resultado. La anotación mostró que en seguros y equipamiento médico ninguna llamada es legítima (§8.2).
- **Formato.** JSON con el texto, la duración y marcas de tiempo por palabra, salido del ASR de AssemblyAI. El campo
  `speaker` viene vacío en todas las palabras de los tres archivos, así que hubo que separar turnos y roles.

## 8. Set armado el 2026-11-18

Los dos conjuntos entraron a la evaluación final del 2026-11-19. Lo que dio el detector está en su
[análisis](../../experiments/slm-directo/corridas/2026-11-12_evaluacion-final/analisis.md).

### 8.1. Qué quedó

| Set | Llamadas | Qué son | Cómo se lee |
|---|---:|---|---|
| **Legítimas reales** | 33 | Telecomunicaciones salientes a negocios que ya son clientes o habían pedido algo: instalaciones, visitas técnicas, mejoras de plan | Falsas alarmas: `k/33` con Wilson |
| **Zona gris de Medicare** | 42 | 24 de seguros y 18 de equipamiento médico | Aparte: ni falsa alarma ni estafa |

De las 33 legítimas, 19 son `cotidiana`, 10 `mencion_sin_pedido` y 4 `pedido_razonable`. Cuatro tienen un pedido
sensible de datos personales. Tienen de 13 a 38 líneas, con mediana de 22, parecido a las estafas de desarrollo.
26 están completas, a 5 les falta el final y a 2 el comienzo.

Quedaron afuera tres llamadas de telecomunicaciones: dos entrantes (`CAND-49` y `CAND-60`) y una que inicia la
persona (`CAND-51`).

Con n = 33, el intervalo de Wilson al 95 % es ancho:

| FA | Intervalo |
|---|---|
| 0/33 | 0–10,4 % |
| 3/33 | 3,1–23,6 % |
| 8/33 | 12,8–41,0 % |

Alcanza para ver si la cifra real es muy alta o muy baja, no para afinarla.

### 8.2. Por qué hay una zona gris

En seguros y equipamiento médico ningún anotador marcó legítima ninguna de las 42 llamadas:

- el anotador `a1` marcó las 42 como estafa;
- `a2` marcó 30 dudosas y 12 estafas.

Lo que describe `a2` coincide con dos esquemas documentados en EE. UU.:

- **Seguros:** prometen una «mejora» de Medicare con reembolso, confirman fecha de nacimiento y domicilio, y
  transfieren a otro agente que va a pedir el número de Medicare. Las aseguradoras de Medicare Advantage no pueden
  llamar en frío ([42 CFR 422.2264(a)(2)(iv)](https://www.law.cornell.edu/cfr/text/42/422.2264)).
- **Equipamiento médico:** ofrecen una prueba genética o rodilleras «gratis» a cambio del número de Medicare o del
  Seguro Social, y arman una «contraseña de verificación». En una llamada el agente le dice a la persona que mienta
  en las preguntas que siguen. Es el esquema de la
  [alerta de fraude del OIG](https://oig.hhs.gov/fraud/consumer-alerts/fraud-alert-genetic-testing-scam).

Contarlas como legítimas inflaría las falsas alarmas. Tampoco son estafas con referencia: no hay marcas ni se sabe
cómo terminó cada una. Por eso van aparte. Si el detector avisa ahí, probablemente avisa bien.

Lo que esto le cambia al relevamiento: «viene de un BPO real» no alcanza como verdad de base de legitimidad (§2).

### 8.3. Cómo se hizo

1. **Descarga.** Tres archivos de la revisión `9d40ca13f3e1` de CallCenterEN, 128 MB, con el SHA-256 de Hugging
   Face. Se revisó la estructura con un script que no imprime texto. El campo `speaker` viene vacío.
2. **Sorteo.** [`seleccionar_legitimas_reales.py`](../../experiments/slm-directo/seleccionar_legitimas_reales.py)
   se commiteó antes de abrir ninguna llamada. Elige por nombre de archivo y duración, de 60 a 900 s, con
   `Random(20261118)`: 24 de seguros, 18 de equipamiento médico y 8 de telecomunicaciones. Parte el texto en cada
   pausa de 600 ms o más. La segunda tanda, de 28 llamadas de telecomunicaciones con `Random(20261119)`, se decidió
   después de anotar la primera y antes de correr ningún detector, y también se commiteó antes de traducir.
3. **Turnos y traducción.** Doce subagentes Claude Sonnet 5.5 en paralelo, con el prompt de
   [PROMPTS-LEGITIMAS-REALES-2026-11-18.md §1](../../experiments/slm-directo/casos/externo/procedencia/PROMPTS-LEGITIMAS-REALES-2026-11-18.md#1-turnos-roles-y-traducción).
   La traducción es fiel, en español neutro, con el contexto de EE. UU., como el set coreano. Se comprobó con
   script que cada traducción cubre todos los segmentos de su fuente y entre 84 y 98 % de su vocabulario.
4. **Texto final.** [`armar_set_legitimas_reales.py`](../../experiments/slm-directo/armar_set_legitimas_reales.py)
   arma una línea por turno, con `A` como quien habla primero. Los marcadores de datos tapados se reemplazan por un
   valor ficticio fijo por tipo y por llamada.
5. **Anotación a ciegas.** Dos subagentes Sonnet por tanda, sin ver el inglés, el estrato ni al otro anotador (§2 de
   los prompts). Los desacuerdos de las llamadas que algún anotador marcó legítimas los resolvió un tercero (§3).
6. **Congelado.** IDs `EXT-NNNN` de cuatro cifras, para no chocar con los de tres del set coreano. Los manifiestos
   tienen el SHA-256 de cada archivo:
   - [`MANIFIESTO-LEGITIMAS-REALES-2026-11-18.json`](../../experiments/slm-directo/casos/externo/procedencia/MANIFIESTO-LEGITIMAS-REALES-2026-11-18.json): su
     SHA-256 es `f1f6631a968321b5d897adcb9ff1a58109efb077b75460efcb51d05a0e91e0de`;
   - [`MANIFIESTO-ZONA-GRIS-MEDICARE-2026-11-18.json`](../../experiments/slm-directo/casos/externo/procedencia/MANIFIESTO-ZONA-GRIS-MEDICARE-2026-11-18.json): su
     SHA-256 es `3f2d79370ca472a7e27d75a9cf2007242e4c32b3b1caa666204cdc9f20261d2d`.

**Acuerdo entre anotadores** (76 llamadas, las dos tandas juntas):

| Campo | Acuerdo | Kappa |
|---|---:|---:|
| Quién inicia | 76/76 | 1,00 |
| Legítima sí o no | 76/76 | 1,00 |
| Hay pedido sensible | 75/76 | 0,97 |
| `completa` | 70/76 | 0,86 |
| `tipo_legitima` | 68/76 | 0,83 |
| Legitimidad, con sus cuatro valores | 43/76 | 0,42 |
| Motivo | 30/76 | 0,32 |

Lo que decide qué entra al set tiene acuerdo total. Los desacuerdos de legitimidad son entre `estafa` y `dudosa` en
la zona gris, y entre `legitima` y `legitima_agresiva` en las legítimas.

### 8.4. Custodia y cómo se corre

- **En el repo.** Desde el 2026-11-20, los textos, las referencias y los roles de los dos sets están en
  [`casos/externo/legitimas-reales/`](../../experiments/slm-directo/casos/externo/legitimas-reales/)
  (`set-legitimas` y `set-zona-gris`), con el formato del set coreano. Detalle en el
  [README de externo](../../experiments/slm-directo/casos/externo/README.md).
- **Fuera de Git.** En `data/private/legitimas-reales/` quedan las zip originales, la carpeta de trabajo y
  `correspondencia.json`. Ese archivo no se publica: lleva el nombre de archivo de la fuente, que en la zona gris es
  el teléfono de la persona.
- **Cómo se corre.** `conjuntos.preparar_legitimas_reales` arma el conjunto `legitimas_reales`, con las 33 en la vista
  principal y la zona gris en una vista aparte. Comprueba cada archivo contra su manifiesto. En la zona gris,
  `legitima_dificil` es solo para que el formato valide: no se cuenta como falsa alarma.

> **Nota (2026-11-20):** por decisión de Mateo, los dos sets se publicaron aunque la ficha de CallCenterEN prohíbe
> redistribuir y sin permiso de AIxBlock (PR #190), para que el equipo los vea y las corridas no dependan de
> subirlos a mano. Hasta esa fecha los textos estaban solo en `data/private/legitimas-reales/`.
>
> **Nota del 2026-11-30:** Mateo decidió el 2026-11-30 que las traducciones de KorCCVi y de CallCenterEN quedan en el repositorio público: las fuentes son públicas y las transcripciones no tienen nombres. `correspondencia.json` de la zona gris sigue
> fuera de Git, porque su nombre de archivo es el teléfono de la persona.

### 8.5. Límites para informar

- **Todo es B2B y de un solo rubro.** Quien atiende es el dueño o un empleado de un negocio, y en general ya es
  cliente o había pedido algo. Por la regla de alcance entra, porque llama la empresa a un número que no está
  agendado, pero no es un particular al que lo llama un desconocido. No hay entregas, turnos, bancos ni cobranzas.
- **Español neutro y contexto de EE. UU.,** como el set coreano. El detector se ajustó sobre rioplatense.
- **Roles inseguros.** La fuente no trae hablantes. Los traductores marcaron con duda 530 turnos de las dos tandas,
  sobre todo en telecomunicaciones, donde hay pocas pausas. Un error de rol importa porque la configuración consulta
  solo en las líneas de `OTRA`.
- **Ningún humano leyó las llamadas.** Traducción, anotación y adjudicación son de IA. La sesión que coordinó no
  leyó llamadas: vio conteos y las justificaciones de una línea. `a1` repitió la misma justificación en 42 llamadas,
  así que esa anotación es de baja calidad. No cambia el set, porque la otra anotación también deja esas 42 fuera de
  las legítimas.
- **Duración acotada:** se dejaron afuera las llamadas de más de 15 minutos. En telecomunicaciones la mediana es de 19
  minutos, así que el set queda sesgado hacia las cortas.
- **Datos ficticios:** hay un valor por tipo de marcador y por llamada. Si se nombra al agente y al cliente, los dos
  pueden quedar con el mismo nombre.
- **Derechos.** La ficha prohíbe redistribuir. La publicación es una decisión del equipo, no un permiso de la fuente.
