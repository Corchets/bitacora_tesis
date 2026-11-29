# Llamada en vivo: ASR por canal, detector y panel (frente 1, spike)

> **Configuración por defecto (2026-11-10; prompt del 2026-11-18, revisada el 2026-11-25):** ASR `parakeet-filtro`
> ([ADR 0001](../../docs/ingenieria/adr/0001-parakeet-filtro-y-gemma4-e2b-con-tito-viejo.md)) y la configuración
> congelada de [#143](https://github.com/Corchets/bitacora_tesis/issues/143) como detector
> ([ADR 0002](../../docs/ingenieria/adr/0002-detector-gemma4-e2b-solo-con-prompt-c-premisa.md)): Gemma 4 E2B directo, sin
> Tito, con `c-consejos-corte-riesgo` ([ADR 0008](../../docs/ingenieria/adr/0008-prompt-del-detector-c-consejos.md), [ADR 0006](../../docs/ingenieria/adr/0006-salida-cortada-tras-el-campo-que-decide-y-motivo-al-avisar.md))
> y solo OTRA ([ADR 0007](../../docs/ingenieria/adr/0007-consulta-al-cerrar-cada-turno-de-otra.md)), con contexto de
> 16.384 tokens. Sigue generando los 14 tokens hasta el riesgo: el prellenado del
> [ADR 0009](../../docs/ingenieria/adr/0009-en-el-telefono-el-modelo-genera-solo-el-numero.md) es del teléfono
> (`llama-server`) y con Ollama no se probó. El servidor arranca así si no se le pasa nada; el comando para probarlo está en [§3](#demo-con-la-configuración-congelada-de-143). Implementa la opción D (cualquier app de llamada + captura por persona) y deja andando
> la E (replay estéreo en tiempo real) con el mismo código. No cierra
> [D08](../../docs/gestion/MAPA-DECISIONES.md#d08--congelar-protocolo-experimental).

> **ADVERTENCIA: las cifras de abajo salen de UNA llamada TTS (`SC-WA-CODE-01`, 22 s) en la M1 de 8 GB.
> Sirven para ubicar dónde está la demora, no como rendimiento del detector.**

## 1. Qué hace

```text
notebook de la persona protegida ── micrófono ──┐
                                                │  WebSocket, PCM 16 kHz en bloques de 40 ms
notebook de la otra persona ──────── micrófono ─┤
   (o BlackHole: lo que sale de la app de llamada en la misma notebook)
   (o un canal de un WAV al ritmo real: plan B y pruebas)
                                                ▼
servidor.py ── ASR por canal (parakeet-filtro) ── actualizaciones.jsonl (contrato de asr-local)
            ── detector (reglas o SLM) sobre la foto más reciente ── detector.jsonl
            ── panel web: transcripción, riesgo, aviso y demoras
            ── al cortar: estereo.wav (fuera de Git) y manifiesto.json
```

- **Cada persona es un canal.** El rol (`protegida` u `otra`) lo dice el cliente al conectarse; cada
  línea del JSONL trae `canal: "protegida" | "otra"`, sin un campo `rol` duplicado. Por defecto el detector
  corre `c-consejos-corte-riesgo` con `--hablantes rol`: recibe `PROTEGIDA` u `OTRA` según el canal lógico del ASR.
  Con `--prompt tarea --hablantes ab` vuelve a ver A/B por orden del primer texto (incluidos parciales), como en la
  configuración anterior del ADR 0001; Tito viejo queda con `--detector tito-slm --prompt v4`.
  Replay reconstruye esa asignación por llamada y sigue aceptando los registros anteriores con A/B.
  Los eventos ASR del panel conservan `canal: "A" | "B"` y `rol` por compatibilidad con su interfaz
  (roles «Vos» / «La otra persona» para el detector son del frente 3).
- **Reloj de la llamada.** Empieza con el primer bloque que llega. Cada canal se ubica según cuándo llegó
  su primer bloque y desde ahí cuenta muestras: los dos quedan alineados aunque vengan de notebooks
  distintas, y el estéreo guardado tiene el mismo reloj que el JSONL.
- **Se consulta al cerrar cada turno de OTRA** (ADR 0007, `turnos.py`). Las frases del ASR de cada canal
  se juntan en turnos. Un turno se cierra cuando el otro lado habla en serio (al menos 3 palabras o un segmento
  de más de 1 s; un «ajá» no cuenta) o tras 2 s de silencio en su canal, medido con el umbral RMS del ASR. Si
  ese lado todavía tiene una frase abierta, el cierre espera a que termine. Los turnos de PROTEGIDA entran en el
  contexto, pero no consultan. Un turno de OTRA de más de 15 s consulta igual al cerrar la frase siguiente. La
  consulta ve solo las frases cerradas. Los umbrales son provisorios: van por `--turno-palabras`,
  `--turno-voz-s`, `--turno-silencio-s` y `--turno-tope-s`, y el manifiesto guarda las reglas y cada cierre
  (`turnos`) para fijarlos con grabaciones. `--disparo final` vuelve a consultar en cada frase de los dos lados.
- **El detector nunca hace cola.** Si llega texto mientras evalúa, la siguiente evaluación toma lo último
  disponible y las intermedias se saltean (`saltadas` en `detector.jsonl`). En el replay se evalúan
  todas en orden; acá eso haría crecer la demora en una llamada larga.
- **Toda llamada en vivo se puede medir después:** `replay.py --actualizaciones <llamada>/actualizaciones.jsonl`
  la vuelve a correr con cualquier detector (verificado: el replay de `reglas-final` da `T_A` = 18,447 s contra 18,457 s en vivo; la diferencia es el tiempo de las reglas).

## 2. Opciones de llamada

| Opción | Cómo es | Estado acá |
|---|---|---|
| **D1. Dos notebooks** (recomendada para la demo) | Cada persona habla por WhatsApp o Meet con auriculares y corre `cliente.py` con su micrófono. | Anda: probado con el micrófono de la M1. Falta la prueba con dos personas. |
| **D2. Una notebook** | La persona protegida corre dos clientes: su micrófono (`--rol protegida`) y lo que sale de la app de llamada vía [BlackHole](https://github.com/ExistentialAudio/BlackHole) (`--rol otra --dispositivo BlackHole`). Es lo más parecido al teléfono: un solo dispositivo con los dos canales. | Mismo código; falta instalar BlackHole y probarlo. |
| E. Replay estéreo en tiempo real (plan B) | Elegí el ejemplo en el panel y tocá «Iniciar llamada»; el servidor manda ambos canales al ritmo real. También sigue disponible `cliente.py --wav`. | Anda: misma entrada de audio y detector que los clientes. |
| A. WebRTC propia / B. LiveKit / C. Asterisk | Ver el panel. | No empezadas: solo si D no alcanza. |

D1 y D2 no cambian el servidor: solo cambia de dónde sale el audio del canal `otra`.

## 3. Cómo correrlo

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r experiments/asr-local/requirements.txt -r experiments/voip/requirements.txt
cd experiments/voip

# En la máquina que analiza (la del ASR y el detector):
python servidor.py   # configuración congelada de #143 (Gemma 4 E2B directo) y parakeet-filtro
python servidor.py --detector reglas
# Tito viejo, la configuración anterior: python servidor.py --detector tito-slm --prompt v4
# El detector también se elige en el panel, antes de cada llamada: Gemma 4 E2B directo, o reglas.
# Bajar el modelo una vez, con el tag completo: ollama pull gemma4:e2b-it-q4_K_M
# El corte de silencio se elige en el panel (0,1–3,0 s, inicial 0,8); --corte-silencio fija el de
# las llamadas que abre cliente.py («auto» por defecto): python servidor.py --detector reglas --corte-silencio 0.5
# El modelo de ASR también se elige en el panel; por defecto, parakeet-filtro (§12.9). --asr fija el de arranque y el de
# cliente.py: python servidor.py --detector reglas --asr parakeet  (ver ../asr-local/PLAN-VOZ-REAL.md §9)
# Parakeet con Silero VAD: --asr parakeet-filtro | parakeet-y | parakeet-silero (§12.7); necesitan
# ../asr-local/modelos/silero-vad/silero_vad.onnx (release asr-models de sherpa-onnx). En la llamada, el umbral RMS es
# 0,003, salvo parakeet-filtro: 0,008 (../asr-local/PLAN-VOZ-REAL.md §12.9).
# Ficha de las llamadas, desde sus registros: python resumen_llamada.py --desde <id>
# Consulta al cerrar cada turno de OTRA (ADR 0007); umbrales provisorios por línea de comandos:
# python servidor.py --turno-silencio-s 2.0 --turno-tope-s 15 · como antes, en cada frase: --disparo final

# Panel para el público:   http://<ip-del-servidor>:8765/
# Pantalla de la protegida: http://<ip-del-servidor>:8765/?vista=protegida

# En cada notebook (D1), con auriculares:
python cliente.py --listar
python cliente.py --servidor ws://<ip-del-servidor>:8765 --rol protegida
python cliente.py --servidor ws://<ip-del-servidor>:8765 --rol otra

# Plan B / pruebas sin personas (E): los dos canales de un estéreo al ritmo real
python cliente.py --rol otra --wav ../asr-local/audio/SC-WA-CODE-01-tts-estereo.wav --canal izq &
python cliente.py --rol protegida --wav ../asr-local/audio/SC-WA-CODE-01-tts-estereo.wav --canal der

python -m unittest discover -s tests
```

### Demo con la configuración congelada de #143

Para probar la demo con una llamada real. Desde `experiments/voip/`, con el entorno de arriba:

```bash
python servidor.py --detector slm --modelo gemma4:e2b-it-q4_K_M --prompt c-consejos-corte-riesgo \
  --hablantes rol --solo-otra --disparo turno --ollama-url http://<ip-de-ollama>:11434
```

Son los valores por defecto escritos a mano: `python servidor.py --ollama-url http://<ip-de-ollama>:11434` hace lo
mismo. Corta la salida tras el riesgo, avisa con riesgo ≥ 0,3, pide el motivo solo en el primer aviso y consulta al
cerrar cada turno de OTRA. La consulta termina en la última línea de OTRA: lo que dice PROTEGIDA entra en la
siguiente, como en `correr.py --solo-otra`. Tras el primer aviso no se consulta más.

El prompt es `c-consejos-corte-riesgo`, el C de la etapa 2 con un párrafo de consejos oficiales sobre el número no agendado. Lo eligió
Mateo el 2026-11-18, por fuera de la regla de la revisión de producto
([ADR 0008](../../docs/ingenieria/adr/0008-prompt-del-detector-c-consejos.md)). El anterior se corre con `--prompt c-premisa-corte-riesgo`.

**Contexto: 16.384 tokens, no los 4096 de la evaluación final.** Con 4096 el detector deja de consultar a los ~10
minutos de conversación; con 16.384 entran ~50 (Gemma 4 E2B admite 131.072). El 2026-11-20, en tres llamadas de
desarrollo (28 consultas), las dos ventanas dieron el mismo riesgo en todas. `--num-ctx 4096` vuelve a la de la
evaluación, y el manifiesto guarda `num_ctx`. En la M1 de 8 GB la ventana grande pide algo más de memoria.

**De dónde sale Ollama.** El servidor carga el modelo al arrancar. Si no llega a Ollama, no arranca. Hay dos opciones:

- **El Ollama de la misma notebook:** sin `--ollama-url` (usa `http://127.0.0.1:11434`). Antes, `ollama serve` y,
  una vez, `ollama pull gemma4:e2b-it-q4_K_M`. En la M1 de 8 GB entra justo (R23 del
  [registro de riesgos](https://github.com/Corchets/bitacora_tesis/blob/d8b8aef/docs/gestion/REGISTRO-RIESGOS.md)).
- **El Ollama de otra máquina de la red**, como la PC con GPU: `--ollama-url http://<ip-de-esa-máquina>:11434`. Ahí
  Ollama tiene que escuchar en la red (`OLLAMA_HOST=0.0.0.0:11434 ollama serve`) y tener el modelo bajado con el
  mismo tag.

Los Colab T4 de `slm-directo/colab/` levantan su propio Ollama solo para las corridas por lotes, y no exponen nada al
panel. Sin un Ollama alcanzable, el panel solo anda con `--detector reglas`.

Para la llamada en sí: [guía de Meet y WhatsApp](GUIA-MEET-WHATSAPP.md) (también en `http://<ip>:8765/guia`) o D1
con `cliente.py` (§2). En el panel, la caja del detector tiene que decir `SLM (gemma4:e2b-it-q4_K_M)` y
`prompt c-consejos-corte-riesgo · consulta solo en OTRA`. El manifiesto de cada llamada guarda `prompt` y `solo_otra`.
Si la otra voz no es del equipo, antes va el consentimiento ([checklist](PRUEBA-VOZ-REAL-MEET.md#antes-de-citar-a-la-otra-persona)).

### Ejemplo desde el panel (sin terminales de clientes)

Arrancá una vez el servidor desde `experiments/voip/`:

```bash
../../.venv/bin/python servidor.py --host 127.0.0.1 --detector reglas --salida /tmp/voip-demo-llamadas
```

Abrí `http://127.0.0.1:8765/` y elegí **Estafa · falso soporte pide la contraseña** o
**Legítima · soporte ayuda sin pedir la clave**. Tocá **Iniciar llamada**. El primer
guion inventa una migración de cuenta y pide credenciales; el segundo menciona las mismas
credenciales, rechaza recibirlas y guía la recuperación. Reutilizan los textos de desarrollo
[`SC-SOPORTE-CLAVE-01-e01`](../slm-directo/casos/texto/SC-SOPORTE-CLAVE-01-e01.txt) y
[`LG-SUPPORT-INFO-01-e01`](../slm-directo/casos/texto/LG-SUPPORT-INFO-01-e01.txt), de 14 y 13
turnos. Los ejemplos cortos de WhatsApp siguen disponibles. Son demostraciones sintéticas,
sin valor de evaluación con voz humana.

Con **Persona protegida → Voz del ejemplo**, no se pide micrófono ni se captura audio del
navegador. Los WAV locales deben existir en `experiments/asr-local/audio/`, como estéreo PCM
a 16 kHz. **Git no los copia entre worktrees.** Para generar los cuatro ejemplos en macOS,
con las voces Paulina y Mónica y `ffmpeg`, ejecutá desde la raíz del repositorio:

```bash
python experiments/asr-local/sintetizar_par.py
```

Si ya existen en otra copia, se puede enlazar su carpeta `audio` desde esta copia, igual
que los modelos. La carpeta y su enlace permanecen fuera de Git. Si falta un WAV o no se
puede leer, el panel explica cómo prepararlo antes de abrir la llamada.

El servidor lee izquierdo = otra persona, derecho = protegida y entrega pares de bloques
cada 40 ms por la misma entrada que usa `/audio`, después de precargar los dos ASR.
El estéreo **guardado** conserva su formato anterior: izquierdo = protegida, derecho = otra.

**Terminar** corta la reproducción, cierra los clientes conectados y guarda lo recibido.
El ejemplo también termina automáticamente cuando se acaba el archivo. **Nueva llamada**
limpia conversación, aviso, riesgo y demoras; después podés elegir otro ejemplo e iniciarlo.
Cada llamada usa una carpeta distinta, incluso si abrís dos dentro del mismo segundo.
Después de ejecutar ambos ejemplos, abrí **Historial**, marcá esas dos llamadas y tocá
**Comparar los 2 marcados**: cada columna identifica el guion y su diferencia, junto al
resultado real del detector. La llamada, el Historial y la prueba de ASR permiten desplazar
la página completa; la conversación crece sin quedar encerrada en un panel con scroll propio.
Desde el 2026-10-28 el panel no ofrece «Segunda notebook · cliente.py»: para la demo alcanza con
Meet o WhatsApp Web, donde la otra persona llama desde su celular. `cliente.py` sigue abriendo la
llamada solo con su primer bloque de audio, y el Historial muestra con ese nombre las llamadas viejas.

El control viaja por `/panel`:

```json
{"tipo":"iniciar","modo":"llamada","fuentes":{"otra":{"tipo":"ejemplo","escenario":"SC-WA-CODE-01","canal":"izq"},"protegida":{"tipo":"ejemplo","escenario":"SC-WA-CODE-01","canal":"der"}},"corte_silencio_s":"auto","umbral_rms_silencio":null}
{"tipo":"terminar"}
```

Para clientes, ambas fuentes son `{"tipo":"cliente"}`. `corte_silencio_s` es obligatorio y vale
`"auto"` o un número de 0,1 a 3,0 con un decimal (ver §10); cualquier otro valor se rechaza antes de abrir la
carpeta. En modo `llamada` el umbral RMS es fijo (0,003): `umbral_rms_silencio` va en `null`.
Las llamadas que abre `cliente.py` sin pasar por el panel usan `--corte-silencio` (`auto` por defecto, o segundos).
Un control inválido devuelve `{"tipo":"error","mensaje":"…"}` al panel que lo mandó.
La fuente y el modo elegidos quedan en `inicio_panel` en el manifiesto.

### Eventos del panel: transcripción y volumen

Los mensajes de transcripción llevan `tipo: "asr"` y `entrega: "parcial" | "final"`.
`rol` identifica a la persona y `canal` conserva la letra A/B. En el detector, por defecto
se usa `--hablantes rol`: recibe `PROTEGIDA` u `OTRA` según el canal lógico del ASR. Con Tito (`--detector tito-slm`),
el SLM no recibe su indicio (`--con-indicio` lo agrega). Con `--prompt tarea --hablantes ab`, A/B por orden de habla.
`v4` y los prompts de C (como `c-consejos-corte-riesgo`) rechazan `--hablantes ab`, porque nombran a PROTEGIDA y OTRA. El JSONL sigue usando
su contrato previo: `tipo: "parcial" | "final"` y `canal` con el rol.

Durante la llamada, el servidor manda una foto de ambos niveles cada 100 ms (aproximadamente
10 Hz; puede demorar más si el procesamiento ocupa el servidor):

```json
{"tipo":"niveles","llamada_id":"VIVO-…","t_s":1.2,"canales":{"protegida":{"rms":0.0,"fin_audio_s":1.2},"otra":{"rms":0.125,"fin_audio_s":1.2}}}
```

`rms` es el RMS del último bloque PCM16, normalizado a 0–1; `fin_audio_s` usa el reloj
de audio de cada canal y es `null` hasta su primer bloque. `t_s` usa el reloj de la llamada.
Si un canal deja de mandar bloques por más de 250 ms, su nivel se muestra en cero.
Para #81, el objeto de cada rol permite agregar `silencio_acum_s`, `corte_silencio_s`
y `umbral_rms_silencio` sin cambiar el agrupamiento ni mezclar silencio con volumen.
Esos campos se emiten con la configuración aplicada a ambos motores. El silencio se cuenta
en el reloj de audio desde el último bloque con voz; no avanza si deja de llegar audio.
Se conserva después del cierre hasta la siguiente voz, para que una foto de 10 Hz pueda
mostrar la barra llena aunque el motor ya haya reseteado su contador.

Los niveles son efímeros: no van al JSONL, manifiesto ni historial de reconexión. El panel
conserva solo la última foto y actualiza ambos medidores en un `requestAnimationFrame`.
Al terminar, iniciar otra llamada o perder la conexión, limpia los medidores.
La verificación de #79 está en [la evidencia de niveles](corridas/2026-10-26-niveles-79.md).

Verificación real del 2026-10-26, commit `3dc9269` con árbol limpio
([manifiestos y salidas sin audio](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/experiments/voip/corridas/2026-10-26-panel-77/README.md)),
con Zipformer local y `--detector reglas`, sin Ollama:
la estafa avisó a **18,455 s** (referencia `reglas-final`: 18,457 s; diferencia −0,002 s).
Ambos canales comenzaron en 0,000 s y conservaron 22,217 s de audio.
La legítima conserva 16,326 s, pero el detector actual de reglas produjo una **falsa alarma
a 5,214 s** con «Me llegó por ese MS un código para activar WhatsApp y yo no lo pedí».
Es una limitación del detector, no se oculta por escenario: el criterio «legítima sin aviso»
se verifica con el detector de la demo: Qwen3.5 0.8B local, no con el respaldo de reglas.
Con `--detector slm --modelo qwen3.5:0.8b-q8_0 --ollama-url http://127.0.0.1:11434`,
la legítima **no produjo aviso**: tres evaluaciones válidas, sin fallos. Se conservó la
misma configuración de audio y corte de silencio (0,8 s). La primera comprobación,
antes del commit, había dado 18,460 s para la estafa y 5,211 s para la falsa alarma de reglas.

La llamada también empieza con el primer bloque de audio y termina cuando se desconectan todos los clientes
(o con Ctrl+C en el servidor). Queda en `llamadas/<fecha>_<hora>_<microsegundos>/`, que Git ignora: son voces y
transcripciones del equipo; si una sirve como evidencia, se copia a `corridas/` sin el WAV.

> Git no guarda esa carpeta: `estereo.wav` existe solo en la copia de trabajo y se borra con ella ([caso del 2026-11-02](corridas/2026-11-02-voz-real-meet.md#audio-original-perdido)).

El modelo de Zipformer se baja solo la primera vez (149 MB, a `experiments/asr-local/modelos/`).

## 4. Dónde está la demora (TTS, una llamada, M1 8 GB)

Corridas en [`corridas/2026-10-26-spike-tts/`](https://github.com/Corchets/bitacora_tesis/tree/archivo/pre-informe/experiments/voip/corridas/2026-10-26-spike-tts), commit `b33b1d7`,
audio `SC-WA-CODE-01-tts-estereo.wav` (canal izquierdo = estafador, derecho = protegida), Ollama 0.40.5,
seed 42. «Pedido» = la frase «decime el código de activación que recibiste por SMS», cuya voz termina
en el segundo 17,6.

| Corrida | Detector | Disparo | Corte de silencio | Detector por evaluación (mediana) | `T_A` − fin del pedido |
|---|---|---|---|---|---|
| `reglas-final` | reglas | final | 0,8 s | 0,01 s | **+0,85 s** |
| `reglas-corte05` | reglas | final | 0,5 s | 0,01 s | **+0,53 s** |
| `reglas-parcial` | reglas | parcial | 0,8 s | 0,00 s | **−2,19 s** (avisa a mitad de la frase) |
| `slm08-final` | Qwen3.5 0.8B | final | 0,8 s | 1,23 s | **+2,79 s** |
| `slm08-parcial` | Qwen3.5 0.8B | parcial | 0,8 s | 1,15 s | **−0,08 s** |
| `slm4b-final` | Qwen3.5 4B | final | 0,8 s | 6,71 s | +0,13 s (avisó por la urgencia de la frase anterior, no por el pedido) |

Lo que se ve:

1. **El ASR no es el problema.** Zipformer da el texto parcial a 60–140 ms del audio (mediana por canal) y los dos canales llegan
   alineados (desfase de llegada ≤ 0,24 s en todas las corridas). Una frase se cierra cuando pasan
   `--corte-silencio` segundos sin voz: ese corte es toda la demora del ASR (0,8 s → 0,5 s).
2. **El SLM sí.** El 0.8B tarda ~1,2 s por evaluación porque escribe un JSON de ~40 tokens con motivo y
   cita. El 4B en la M1 tarda 6–7 s: en vivo no alcanza a seguir la charla (solo hizo 2 evaluaciones
   en 22 s). En la PC con GPU el 4B tarda 0,61 s de mediana (handoff del detector, 2026-10-23).
3. **Evaluar con parciales adelanta el aviso**, porque no espera el corte de silencio: con reglas el aviso
   sale 2,2 s antes de que termine el pedido. Con el SLM ocupa la máquina todo el tiempo y en
   corpus_v2 nunca se midió sobre texto provisorio: puede subir las falsas alarmas.

Prueba aparte, sin registrar como corrida (un caso, prompt improvisado): pidiéndole al SLM un solo token
(«SI»/«NO») con logprobs, el 0.8B baja de ~1,2 s a **~0,3 s** por evaluación y el 4B a ~1,9 s en la M1.
En el 4B, p(SI) pasó de 0,50 a 0,89 al llegar el pedido del código. Es la hipótesis 1 del frente 3 y
hay que medirla en los 150 de desarrollo antes de usarla.

## 5. Para bajar la demora, en orden de impacto

1. **SLM de un token** (frente 3): 4–6 veces menos por evaluación; motivo y cita se piden aparte solo
   cuando avisa, mientras el aviso ya está en pantalla.
2. **SLM en la PC con GPU** (`--ollama-url`): el ASR queda en la notebook y el 4B corre en ~0,6 s.
   Riesgo para la demo: depende de la red del lugar.
3. **Disparo con parciales + foto más reciente**: el aviso puede salir antes de que termine la frase.
   Requiere un detector rápido (reglas, RoBERTuito o SLM de un token) y medir falsas alarmas.
4. **Corte de silencio 0,5 s**: −0,3 s por frase; con voces reales puede partir frases en dos.
5. **Caché de prefijo real** (llama-server, frente 3): hoy cada evaluación reprocesa toda la transcripción.

Whisper no sirve para esto: no es streaming y en la prueba de asr-local tardó más (RTF 0,27 contra 0,03–0,17 de Zipformer).

## 6. Límites conocidos

- Las cifras históricas de §4 usan una sola llamada sintética: voces TTS, pausas de 1 s entre turnos, sin ruido ni solapamiento.
- El respaldo de reglas da una falsa alarma en `LG-WA-CONSULTA-01` a 5,214 s por
  «Me llegó por ese MS un código para activar WhatsApp y yo no lo pedí»; no distingue
  mencionar un código de pedirlo. Con Qwen3.5 0.8B local la misma llamada no avisó.
- La verificación de #77 ejercitó el servidor real por `/panel`; queda comprobar visualmente
  los controles en la notebook de demo y ensayar voz real, Meet y otra notebook.
- Sin auriculares, cada micrófono capta también la otra voz (no hay cancelación de eco).
- El fin de la voz se estima por energía (RMS ≥ 0,005, el umbral del motor). Con ruido de fondo real
  puede no haber «silencio» y la frase se cierra por el endpoint del modelo (1,0 s).
- El panel no tiene autenticación: usar solo en una red propia.
- El aviso se ve en el navegador de la notebook, no dentro de la app de llamada.

## 7. Próximos pasos del spike

1. Dos personas, dos notebooks, misma red (D1): confirmar alineación y demoras con voz real.
2. BlackHole en la M1 (D2) con WhatsApp Desktop o Meet.
3. Conectar el SLM de un token cuando el frente 3 lo tenga medido.
4. Modo guion (cada persona ve su próxima línea) para grabar los 24 casos de `GRABACIONES-ASR.md`.

## 8. Micrófono desde el navegador (#78)

En la notebook del servidor, abrí `http://localhost:8765/` (o `127.0.0.1`). Elegí
**Persona protegida → Micrófono** y, como **Otra persona**, un ejemplo o `cliente.py`.
**Buscar micrófonos** pide permiso para mostrar los nombres de los dispositivos y libera
esa captura enseguida; después elegí la entrada e iniciá la llamada. Usá auriculares.
Con un ejemplo, el servidor reproduce solamente el canal izquierdo del archivo: el derecho
lo reemplaza tu voz. Al agotarse el ejemplo termina toda la llamada. Con `cliente.py`,
la otra persona se conecta con `--rol otra`; ambos audios entran por `/audio`.
La opción **Misma fuente que la otra persona** conserva el ejemplo estéreo y los dos clientes.

Si falta permiso, no hay entrada o el contexto no es seguro, el panel explica cómo seguir.
Desde `http://<ip-de-otra-notebook>` el navegador bloquea la captura: usá `cliente.py`
en esa notebook. **Terminar**, el fin del ejemplo, la desconexión del panel o salir de la
página liberan los tracks y cierran el AudioContext. Si la pista del micrófono termina sola (macOS cambia la entrada, se reconectan los auriculares),
el panel pide otra igual y sigue por el mismo WebSocket sin cortar la llamada ni la prueba; si la entrada
elegida ya no está, sigue con la predeterminada y lo dice en el estado. Solo corta si no puede reabrirla o si
se repite tres veces en diez segundos. Si falla el transporte, se corta la captura y se termina la llamada
para guardar lo recibido.

Contrato de control para micrófono + ejemplo:

```json
{"tipo":"iniciar","modo":"llamada","fuentes":{"protegida":{"tipo":"navegador"},"otra":{"tipo":"ejemplo","escenario":"SC-WA-CODE-01","canal":"izq"}}}
```

Para micrófono + cliente, reemplazá `otra` por `{"tipo":"cliente"}`.
`audio-navegador.mjs` exporta `prepararAudio(stream, rol, alError)`: recibe un `MediaStream`
y `protegida` u `otra`, toma posesión de sus tracks y devuelve `iniciar()` y `detener()`.
Prepará después de conseguir el permiso; llamá a `iniciar()` al recibir `inicio` del servidor.
`detener()` es idempotente y también cancela un arranque pendiente. Esta interfaz permite
reutilizar la captura con Meet, BlackHole y «Probar el ASR» sin duplicar el transporte.
El consumidor debe detener el emisor ante `fin`, errores de inicio o desconexión del panel.

El AudioWorklet mezcla a mono y remuestrea desde la frecuencia real del AudioContext a
16 kHz; empaqueta 640 muestras PCM16 little-endian por mensaje (40 ms / 1.280 bytes).
La conversión pura conserva el área entre bloques incluso a 44,1 kHz, satura y usa la misma
escala que `cliente.py`. Su filtro de caja alcanza para esta prueba de voz; no caracteriza
rechazo de alias ni reemplaza una evaluación acústica. No se reproduce el micrófono localmente.
Si se acumula más de un segundo de audio en el WebSocket, corta con un mensaje en pantalla.

Verificación sin instalar dependencias, desde `experiments/voip/`:

```bash
node --test tests/audio-pcm.test.mjs
../../.venv/bin/python -m unittest discover -s tests
```

La prueba de tono usa 1 kHz durante un segundo a 48, 44,1 y 16 kHz, en bloques de
128 muestras: comprueba duración de salida, frecuencia por cruces y RMS; también verifica
saturación PCM16. Las pruebas del servidor usan MotorFalso, reloj controlado y WebSockets reales.

Para medir con voz real, hacé dos llamadas comparables en la misma máquina y configuración:
una con micrófono del panel + `cliente.py --rol otra`, y otra con ambos canales de `cliente.py`.
Hablá al menos diez frases con pausas y terminá desde el panel. En cada `manifiesto.json`,
compará `canales.protegida.retraso_parcial_s.mediana` con el límite de **0,2 s**, junto con
`n`, `p95` y `desfase_llegada_s`. También podés calcular la mediana de
`disponible_s - fin_audio_s` de los parciales de `protegida` en `actualizaciones.jsonl`.
Esa medida usa el reloj del servidor; no incluye renderizado ni una medición externa de
voz a pantalla. Anotá hardware, versiones, commit, dispositivo, configuración y salidas
fuera del repo. Confirmá visualmente que al terminar se apague el indicador de micrófono.
Voz real, Meet, BlackHole y segunda notebook requieren ensayo humano.

La [evidencia de #78](https://github.com/Corchets/bitacora_tesis/blob/archivo/pre-informe/experiments/voip/corridas/2026-10-26-microfono-78/README.md) conserva la prueba con
micrófono falso, el contraste con `cliente.py`, los casos de error simulados y cómo repetirla.

## 9. Medir la notebook sin panel (#84)

Con el entorno Python de §3 activo, Zipformer ya descargado y el TTS original de
`SC-WA-CODE-01` en `experiments/asr-local/audio/`, corré desde `experiments/voip/`:

```bash
python medir.py   # configuración congelada de #143; consulta en cada frase final de OTRA (protocolo de #77)
# Comparación con el respaldo:
python medir.py --detector reglas
```

Para SLM, abrí Ollama local antes de correrlo y descargá el modelo una vez con
`ollama pull gemma4:e2b-it-q4_K_M`. Si falta
Ollama o el modelo, el comando indica cómo resolverlo antes de empezar la llamada.
La medición usa solo archivos y modelos locales; no descarga audio ni ASR.
Si están en otra carpeta, agregá `--audio /ruta/SC-WA-CODE-01-tts-estereo.wav`
y `--modelo-asr /ruta/sherpa-onnx-streaming-zipformer-es-kroko-2025-08-06`.
`--audio` debe apuntar al mismo TTS original: otro audio invalida la referencia
al fin del pedido (17,6 s, según §4).

El comando precarga el SLM y los dos ASR, reproduce los ~22 s del ejemplo al ritmo
real con la fuente de #77 y espera la evaluación pendiente al terminar. Conserva
el disparo `final` con Zipformer y silencio de 0,8 s; el detector es el de `servidor.py` (`c-consejos-corte-riesgo`,
seed 42, hablantes `PROTEGIDA`/`OTRA`),
foto más reciente sin cola y aviso único del servidor. No abre un puerto ni un panel.
La carga inicial queda fuera de la mediana; la demora del ASR queda fuera del tiempo
por evaluación, pero sí influye en el momento del aviso.

Al terminar imprime **CUMPLE** o **NO CUMPLE** el criterio de **mediana < 2 s por
evaluación**, seguido de la mediana, cantidad de evaluaciones, salteadas, fallos y
el aviso respecto del fin del pedido. Con fallos o sin evaluaciones dice NO CUMPLE
y devuelve código de salida 1; superar 2 s con respuestas válidas es una medición
completa y devuelve 0. «Sin aviso» se informa explícitamente; un aviso anterior al
pedido puede responder a otra frase, y no demuestra que detectó el pedido.

Cada ejecución deja `actualizaciones.jsonl`, `detector.jsonl` y `manifiesto.json`
en `corridas/<fecha>_<hora>_<microsegundos>/`, **sin WAV**. El manifiesto conserva
configuración, máquina, commit, digest del modelo, hash del TTS y referencia de
17,6 s. Para pruebas descartables usá `--salida /tmp/voip-medicion`; no versiones
esas corridas. Estas cifras sirven para elegir la notebook de demo, no para medir
rendimiento sobre corpus real ni para cerrar D08/D09.

La [corrida del 2026-11-02](corridas/2026-11-02-voz-real-meet.md#demora-de-e2b-84) midió E2B con este
comando en la M1: mediana de 3,74 s, no cumple los 2 s, aunque el aviso llega a tiempo. La M4 no se midió.

Verificación del 2026-10-26 en M1 de 8 GB: el 0.8B dio mediana **1,312 s**, cuatro
evaluaciones, cero salteadas y fallos, y aviso **+2,803 s** respecto del fin del pedido.
Se conserva [esa corrida sin WAV](corridas/2026-10-26-medicion-84-m1-08b/README.md).

## 10. Probar el ASR hablando (#81)

Con el servidor local de §3 abierto, activá **Probar el ASR**. Elegí el corte de silencio
(un número de 0,1 a 3,0 s, de a 0,1, inicial 0,8; en la llamada el mismo campo arranca en 0,9) y el umbral de
silencio (RMS mayor que cero, hasta 1; inicial 0,008). Esos dos valores iniciales salen de la medición con voz
real y Parakeet del 2026-10-29 ([`PLAN-VOZ-REAL.md` §11](../asr-local/PLAN-VOZ-REAL.md#11-voz-real-con-parakeet-corte-y-umbral-2026-10-29)). El panel ya no ofrece «Automático»: con un número
manda ese corte y el endpoint nativo del modelo se apaga, así el valor elegido significa lo que dice.
El servidor sigue aceptando `"auto"` (lo usan `cliente.py` y las llamadas viejas del Historial).
Tocá **▶ Hablar**, permití el micrófono y hablá con pausas. Usa la entrada de micrófono
seleccionada en el panel (o la predeterminada). No conecta otra persona ni ejecuta el detector.
El selector **Micrófono** y **Buscar micrófonos** quedan visibles también en esta pestaña;
no hace falta volver a la llamada para elegir la entrada física.
Si cambia la configuración se recrean y precargan ambos motores antes de emitir `inicio`;
recién entonces se conecta el audio, así la carga no entra en la demora de la frase.
El navegador pide activar el audio antes de esperar la respuesta del servidor. Si después
de conectar pasan cinco segundos sin que el AudioWorklet envíe ningún bloque PCM, se cierra
la captura y se muestra un error con la entrada y los permisos que hay que revisar. Esto
distingue una captura detenida de un ASR que recibe sonido y transcribe mal: el volumen
puede seguir en cero si la entrada está enviando silencio, aunque lleguen bloques.
Si el micrófono físico sigue en cero y también falla una captura fuera de Chrome con
`Audio Hardware Not Running`, reiniciá el servicio de audio con `sudo killall coreaudiod`
desde Terminal y reabrí Chrome. Lo ejecuta la persona en su notebook con su contraseña de
administrador; el panel no toca el servicio ni pide contraseñas.

El provisorio gris se reescribe; al cerrar queda fijo y muestra `disponible_s - fin_voz_s`,
en milisegundos desde el último bloque por encima del umbral. Es una estimación por energía,
no una marca humana. La raya negra «umbral» sobre el volumen señala el umbral; el medidor usa escala en decibeles
(−60 a 0 dB), porque en escala lineal 0,005 quedaba pegado al cero. La barra se ve gris por debajo
del umbral y verde por encima; la de silencio se llena hasta el corte y vuelve a cero cuando retomás la voz. La salida de texto puede tardar más por el lookahead o procesamiento del ASR.

**Borrar** (durante la prueba) descarta lo hablado y empieza otra prueba con la misma configuración
sin cortar el micrófono: el servidor reutiliza los motores ya cargados y toma el candado de control,
así el audio que llega mientras tanto cae en la prueba nueva y no abre una llamada con la configuración por defecto.
**Terminar prueba** cierra el registro y libera el micrófono, pero la prueba **no se guarda sola**:
tocá **Guardar prueba**. Debajo de cada frase final aparece **Lo que dije en realidad · frase N**:
podés escribir su referencia mientras seguís hablando o al terminar (hasta 2000 caracteres por
frase). Guardar conserva cada corrección asociada al segmento original; también se edita por
frase desde el Historial, incluso al comparar dos pruebas. Los campos pueden quedar vacíos,
pero la medición offline omite la prueba hasta que estén todos completos. Las pruebas anteriores
con una referencia global mantienen su editor anterior, sin repartir ese texto entre frases por
suposición. Una prueba sin guardar se elimina al iniciar
otra prueba y al arrancar el servidor; las llamadas nunca se eliminan solas. Podés cambiar el corte e iniciar
otra enseguida; desactivá **Probar el ASR** para volver a la llamada. El corte se elige también ahí.
El modo y las fuentes quedan en `inicio_panel`; `config.corte_silencio_s` guarda lo elegido
(`"auto"` o el número) junto con `endpoint_nativo` (verdadero solo con `"auto"`), el umbral
y `detector: null` en la prueba. Al cerrar, el manifiesto de una prueba trae `guardada: false`;
«Guardar» lo cambia a `true` y agrega `referencias_por_segmento`, con claves iguales a los
segmentos finales del ASR. `referencia` se deriva uniendo esos textos en orden con saltos de
línea para las herramientas existentes. Las pruebas anteriores a esta marca no tienen
`guardada` y no se tocan. Audio y registros de voz real quedan fuera de Git.

Al tocar **Terminar prueba** no hace falta esperar el corte de silencio: se envía también
el último bloque incompleto del navegador, se espera la confirmación de recepción y el ASR
vacía lo pendiente. La última frase y su campo de referencia aparecen antes de mostrar la
prueba terminada. Mientras tanto se indica «procesando el último audio». Esto conserva el
audio capturado hasta el cierre; no garantiza que el reconocedor transcriba correctamente
cada palabra. Si falla la confirmación se muestra un error en lugar de esperar indefinidamente.
La recepción se confirma con `fin_audio` / `audio_recibido` sobre el mismo WebSocket `/audio`
que lleva el PCM, antes de mandar `terminar` por `/panel`.

```json
{"tipo":"iniciar","modo":"asr","fuentes":{"protegida":{"tipo":"navegador"}},"corte_silencio_s":1.2,"umbral_rms_silencio":0.005}
{"tipo":"reiniciar_prueba"}
{"tipo":"guardar_prueba","referencias_por_segmento":{"1":"Primera frase.","2":"Segunda frase."}}
```

`reiniciar_prueba` responde con un `inicio` nuevo (otra carpeta y otro `llamada_id`); `guardar_prueba` responde
`{"tipo":"prueba_guardada","dir":"…","referencia":"…","referencias_por_segmento":{"1":"…"}}` a todos los paneles.
La API sigue aceptando `referencia` como texto para clientes anteriores. Ambos devuelven `error` si no hay una
prueba en curso o terminada sin guardar.

Las pruebas con MotorFalso sensible a energía y reloj controlado recorren dos sesiones
con cortes 0,5 y 1,2 s, y comprueban los límites (`auto`, 0,1 y 3,0 aceptados; 0, 3,1, 0,15, booleanos y textos rechazados): no hay final antes del corte, el último bloque cierra la frase,
la telemetría alcanza el corte, la demora coincide y el manifiesto conserva los ajustes
sin evaluaciones del detector. También verifican validación, rechazo de audio de `otra`
y vuelta al umbral fijo en modo llamada. Corré los comandos de §8.

La [evidencia de #81](corridas/2026-10-26-asr-81.md) registra las dos sesiones reales
con micrófono falso, la barra completa y las regresiones encontradas en revisión.

## 11. Otra persona desde Meet o BlackHole (#80)

Para ensayar solo, con el celular como Otra persona, seguí la
[guía paso a paso](GUIA-MEET-WHATSAPP.md); el panel la sirve en `/guia` como página (`guia.py` la arma desde el Markdown, sin dependencias) y la
enlaza junto a la elección de fuente, al lado de «¿Qué es cada cosa?», que explica Otra persona,
Persona protegida y Corte de silencio.
Para la prueba con otra persona, seguí la [checklist de voz real](PRUEBA-VOZ-REAL-MEET.md).
Lo que sigue es el detalle técnico.

Abrí el panel en Chrome en `http://localhost:8765/` o `http://127.0.0.1:8765/`.
Usá auriculares, elegí un **micrófono físico** para Persona protegida y comprobá
que la app de llamada también use ese micrófono como entrada.

Para **Meet o WhatsApp Web · pestaña de Chrome**, iniciá la llamada de Meet o de WhatsApp Web en otra pestaña.
Tocá **Iniciar llamada** en el panel, elegí esa pestaña y activá **Compartir audio
de la pestaña**. No elijas este panel, una ventana ni la pantalla completa.
Si no hay track de audio, el panel libera la captura y no manda `iniciar`.
El video es obligatorio para el selector de Chrome, pero no se transmite ni se guarda.

Para **App de escritorio · BlackHole**, armá primero la salida múltiple. WhatsApp Desktop no ofreció
BlackHole como altavoz en la prueba del 2026-10-28; para WhatsApp usá WhatsApp Web en una pestaña.


1. Abrí **Configuración de Audio MIDI**, mostrá Dispositivos de audio y tocá
   **+ → Crear dispositivo de salida múltiple**.
2. Marcá **tus auriculares** y **BlackHole 2ch**. Usá los auriculares como reloj
   principal y activá la corrección de deriva para BlackHole. Ajustá el volumen
   de los auriculares antes de elegir la salida múltiple.
3. Elegí esa salida en WhatsApp Desktop o en la app de Meet; si usa la salida
   predeterminada, cambiala en los ajustes de sonido de macOS. Conservá el
   micrófono físico como entrada. Así seguís escuchando por los auriculares y
   BlackHole recibe la voz remota; evitá notificaciones y otros sonidos del sistema.
4. Elegí **App de escritorio · BlackHole** en el panel e iniciá. El permiso
   del micrófono habilita los nombres de dispositivos; el panel busca BlackHole
   y lo abre con su `deviceId` exacto. Nunca reemplaza una entrada faltante por
   el micrófono predeterminado.

**BlackHole 2ch puede estar instalado sin aparecer como dispositivo** hasta
reiniciar `coreaudiod`. Si ocurre, hacelo vos desde Terminal con
`sudo killall coreaudiod`, volvé a abrir Chrome y reintentá. Ese reinicio corta
el audio de las apps: hacelo antes del ensayo. El panel solo muestra la indicación;
no ejecuta comandos del sistema. Si BlackHole falta o no abre, libera el micrófono
y no inicia la llamada. Una entrada presente pero silenciosa puede ser una salida
mal configurada: confirmá que suba el medidor de Otra persona mientras habla.

Ambas fuentes reutilizan `audio-navegador.mjs` mediante `fuentes.mjs`.
Los dos streams se validan antes de mandar el control; el contrato es
`fuentes: {protegida: {tipo: "navegador"}, otra: {tipo: "navegador"}}`.
El panel pasa un `AbortSignal` a `prepararFuentes` para liberar las capturas
incluso mientras queda un permiso pendiente. Cada emisor arranca con el mismo
evento `inicio`; Terminar, pérdida de una entrada,
fin de compartir o desconexión del panel liberan ambos canales.
El manifiesto conserva `inicio_panel` y `canales.<rol>.desfase_llegada_s`.
Ese campo mide la deriva de cada canal respecto de su propio inicio; compará
además `canales.protegida.inicio_s` con `canales.otra.inicio_s` para ver la
separación entre las primeras llegadas. Ninguno mide por sí solo la latencia acústica.

Lista de comprobación **pendiente para el ensayo humano**, por cada fuente:

- [ ] Dos personas con auriculares; la protegida habla sola, luego la otra sola,
  luego se alternan. Solo sube el medidor y aparece texto del rol que habla;
  escuchá el estéreo guardado para descartar cruces (izquierda protegida, derecha otra).
- [ ] En Meet: seleccionar su pestaña con audio; repetir sin compartir audio y
  comprobar mensaje, indicador apagado y ausencia de nueva carpeta de llamada.
- [ ] En WhatsApp Desktop: confirmar que seguís escuchando con la salida múltiple;
  probar BlackHole ausente y comprobar que no arranca ninguna llamada parcial.
- [ ] Terminar y Nueva llamada permiten repetir; «Dejar de compartir» en Chrome
  termina ambos canales y libera el indicador de captura.
- [ ] En **las dos pruebas**, ambos roles tienen audio, la diferencia absoluta
  entre sus `inicio_s` es **≤ 0,3 s** y el máximo absoluto de
  `desfase_llegada_s` del manifiesto es **≤ 0,3 s**. Si lo supera, registrar el fallo
  y no dar por cumplido el criterio.
- [ ] Guardar en `corridas/` solo manifiesto, salidas sin datos personales e informe
  con fecha, commit, hardware, versiones, dispositivos, configuración y resultado;
  mantener WAV y voz identificable fuera de Git. Repetir en la notebook de la demo.

Las pruebas automatizadas y sus límites se describen en
[la verificación de #80](corridas/2026-10-26-fuentes-80.md). No hay corridas de
Meet ni WhatsApp con personas registradas por este ticket.
Fuentes para la configuración: [controles de captura de Chrome](https://developer.chrome.com/docs/web-platform/screen-sharing-controls)
y [salida múltiple de BlackHole](https://github.com/ExistentialAudio/BlackHole/wiki/Multi-Output-Device).

## 12. Historial de llamadas y pruebas (#92)

La pestaña **Historial** de la barra superior (deshabilitada mientras hay una llamada o prueba en curso)
lista, de la más nueva a la más vieja, las **llamadas** y, aparte, las **pruebas de ASR guardadas**. Cada fila
muestra fecha y hora, fuente (ejemplo y escenario, micrófono, Meet, WhatsApp / BlackHole, `cliente.py`), duración,
detector y modelo, corte de silencio, riesgo máximo y si avisó (y en qué segundo). Tocá una fila para ver su
conversación por rol, con el aviso marcado y su motivo y evidencia; marcá dos casillas y tocá **Comparar** para verlas
en dos columnas con los datos clave arriba. En una prueba guardada se edita **Lo que dije en realidad**.
Con Esc se vuelve a la lista. La lista incluye las llamadas hechas antes de esta función y sigue ahí
después de reiniciar el servidor: se lee de la carpeta de salida, no de la memoria.

El módulo `historial.py` no tiene estado: recibe la carpeta de salida y arma la lista y el detalle desde
`manifiesto.json`, `actualizaciones.jsonl` y `detector.jsonl`. El detalle trae solo los finales del ASR
(un segmento sin final, en una carpeta cortada, aparece con su último provisorio y `provisorio: true`) y deja el
aviso en la última frase cerrada que el detector ya había visto. Las carpetas sin manifiesto se listan como
**incompletas** si tienen algún texto legible y se omiten si no; una carpeta ilegible no rompe la lista. Una
prueba sin `guardada: true` no se lista.

El **id** de cada elemento es el nombre de su carpeta. Solo se aceptan nombres con el formato que usa el servidor
(`AAAA-MM-DD_HHMMSS-micro`) que existan dentro de la carpeta de salida y no sean enlaces simbólicos; rutas y `..`
se rechazan con un `error`.

Contrato por el WebSocket del panel (el servidor HTTP solo atiende GET). La respuesta va solo al panel que preguntó:

```json
{"tipo":"historial"}                                   → {"tipo":"historial","llamadas":[…],"pruebas":[…]}
{"tipo":"ver","id":"2026-10-26_202337-443368"}         → {"tipo":"detalle","item":{…},"conversacion":[…],"aviso":{…}|null}
{"tipo":"referencia","id":"…","referencia":"texto"}    → {"tipo":"referencia_guardada","item":{…}}
```

La llamada en curso no se lista. El panel guarda desde esta versión `origen` (`meet` o `blackhole`) en la fuente de
la otra persona para distinguirlas en el Historial; las llamadas anteriores se muestran como «Navegador».
Las llamadas anteriores a la opción «Automático» (corte 0,8 s con endpoint nativo) se muestran como Automático.
Tests: `tests/test_historial.py` (carpetas armadas en un directorio temporal) y el contrato en `tests/test_servidor.py`.

### Borrar desde el Historial (#93)

Desde el Historial se borra una llamada o prueba (en su vista de detalle), las **marcadas** (casillas de la lista)
o **todas las pruebas de ASR guardadas**. Cada borrado pide confirmación con un diálogo que dice la cantidad y el tipo,
y lista qué se va a borrar; el foco empieza en **Cancelar**, Esc cancela y nada se borra hasta tocar **Borrar**.
Se elimina la carpeta entera, audio incluido, y no se puede deshacer.

```json
{"tipo":"borrar","ids":["2026-10-26_202337-443368"]}   → a todos los paneles: {"tipo":"borrado","ids":[…]}
{"tipo":"borrar_pruebas"}                               → a todos los paneles: {"tipo":"borrado","ids":[…]}
```

El servidor valida todos los ids antes de tocar nada (un id inválido cancela el pedido entero), rechaza el borrado mientras
hay una llamada o prueba en curso y avisa del resultado a **todos** los paneles conectados, que actualizan su lista.
`borrar_pruebas` solo borra pruebas con `guardada: true`: no toca llamadas ni pruebas sin guardar. El borrado no
pasa por el historial de eventos de la llamada, así que un panel que se conecta después no lo recibe.

## 13. Vista de presentación de la llamada (#110–#115)

Al iniciar una llamada, el botón **Vista de presentación** abre una interfaz alternativa para proyecciones y demostraciones.
Presenta la llamada mediante dos siluetas de iPhone con retratos ilustrados planos («Otra persona» a la izquierda y
«Persona protegida» a la derecha), medidores de nivel RMS y barras de onda reactivas por canal, y una columna central de diálogo
desplazable que muestra las frases finales intercaladas con sus evaluaciones del detector asociadas.

Si se detecta posible fraude, el iPhone protegido despliega la franja de aviso con motivo, evidencia resaltada en el diálogo y
control para activar o silenciar el tono acústico. La vista respeta navegación por teclado (foco visible con contorno azul),
`prefers-reduced-motion` y recursos puramente locales. La escena se conserva íntegra al finalizar la llamada («Análisis finalizado»),
permitiendo iniciar una nueva llamada sin recargar.

Comandos de verificación:
- Driver portable de interfaz: `python experiments/voip/tests/presentacion_ui.py --outdir /tmp/tesis-presentacion-115 --report /tmp/tesis-presentacion-115-report.md`
- Pruebas unitarias y de integración: `node --test experiments/voip/tests/*.test.mjs` y `python -m unittest discover -s experiments/voip/tests -p 'test_*.py' -q`.

Límites: la verificación en resolución de proyector (1920 × 1080) evalúa legibilidad y composición visual en pantalla; no constituye un ensayo acústico o humano en sala física. El video hardcodeado de respaldo continúa planificado para #53.
