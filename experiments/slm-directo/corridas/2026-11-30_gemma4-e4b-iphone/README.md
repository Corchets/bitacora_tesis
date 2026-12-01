# Gemma 4 E4B en el iPhone 15 Pro Max — 2026-11-30

> **Estado al 2026-11-30: medidas las dos pasadas.** La primera (`asr-e4b`, opciones por defecto) no cumple la regla:
> abortó a los 3 min de audio (`std::bad_alloc` en `llama-server`), después de 20 de las 83 consultas. La segunda
> (`asr-e4b-2`, `--cache-ram 0 --ctx-checkpoints 8`, ver [Segunda prueba](#segunda-prueba-escrita-antes-de-medir))
> la cumple: 83/83, 1,04 s por línea. Ver [`analisis.md`](analisis.md). Lo demás (escrito antes de la primera) no se cambió, salvo
> los pasos ya hechos y la nota de la IP.

E4B pasó la regla de la [corrida en Colab](../2026-11-30_gemma4-e4b/analisis.md) (test: 88/100 estafas contra 75,
14/56 avisos en legítimas contra 17). Esa corrida dejó como condición para adoptarlo que ande en el teléfono. Esta
corrida mide eso: **demora por línea y memoria de E4B en el iPhone, con el reconocedor de voz corriendo a la vez.** No
mide detección. La configuración del sistema y los ADR no cambian por esta corrida: se decide después de medir.

## Segunda prueba, escrita antes de medir

> **Estado: propuesta sin discutir.** La pidió Mateo el 2026-11-30, después de la primera pasada. Las opciones de
> `llama-server` que cambian son una decisión de medición; si se adoptan para el teléfono, eso se decide aparte.
>
> **Nota del 2026-11-30, después de medir:** Mateo aceptó adoptar esas opciones para el teléfono (ADR 0011).

**Por qué:** la primera pasada (`asr-e4b`) se cayó con `std::bad_alloc` justo cuando empezó la segunda conversación
([análisis](analisis.md)). En la Mac, con el mismo `llama-server` y las mismas seis conversaciones
([`memoria_mac.sh`](memoria_mac.sh) → [`memoria-mac.json`](memoria-mac.json)), las opciones por defecto hacen crecer
la memoria del proceso unos 900 MiB por dos mecanismos que este uso no necesita:

- **Caché de prompts en RAM** (`--cache-ram`, 8192 MiB por defecto): al cambiar de conversación guarda la anterior
  entera, 453 MiB con E4B (45 MiB de estado más 21 checkpoints).
- **Checkpoints de contexto** (`--ctx-checkpoints`, 32 por defecto): unos dos por consulta, de 20 MiB cada uno con
  E4B, que solo se descartan al llegar a 32.

**Qué cambia:** la misma pasada, `asr-e4b-2`, con `--cache-ram 0 --ctx-checkpoints 8`. En la Mac, con esas opciones,
el riesgo es el mismo en las 83 líneas y los primeros avisos son los mismos. La memoria crece unos 260 MiB en vez de
900. La mediana por línea no cambió en una primera ronda; en la segunda fue más alta, pero también fue más lento
generar, que no depende de estas opciones ([análisis](analisis.md#causa-probable-lo-que-se-vio-en-la-mac)). El costo: al empezar cada conversación ya no queda el estado del prompt del
sistema y se reprocesan unos 550 tokens (5 consultas de 83 en la Mac; la mediana no se mueve, el máximo sí).

**Además,** la app anota en `recursos.log` la memoria virtual del proceso (`virtual_kb`) y, en la cabecera, el rango de
direcciones que tiene la app (`espacio_virtual_kb`). Si se cae de nuevo con la memoria física lejos del límite, eso
permite ver si se quedó sin espacio de direcciones. El permiso de Apple que lo amplía («Extended Virtual Addressing»)
no está disponible con la cuenta gratuita ([tabla de Apple](https://developer.apple.com/help/account/reference/supported-capabilities-ios),
leída el 2026-11-30: solo las columnas ADP y ADEP lo tienen marcado).

**Regla:** la misma de abajo, sin cambios, sobre `asr-e4b-2`.

**Pasos:** los mismos 6 a 8, con `sh medir.sh asr-e4b-2 IP UDID ID.DE.LA.APP` y
`python3 -I resumir.py asr-e4b asr-e4b-2`. La app nueva se instala encima de la anterior (`xcrun devicectl device
install app`), y los archivos de `Documents/` quedan.

## Qué se mide

Una pasada, como [`asr-y-detector`](../2026-11-21_iphone-15-pro-max-asr-y-detector/README.md) del 2026-11-21 pero
con E4B: Parakeet sobre el audio sintético de las seis conversaciones de desarrollo de
[`conversaciones-sub-6.json`](../2026-11-11_a56-latencia-172/conversaciones-sub-6.json), a ritmo real (12 min 18 s),
y el detector consultando cada línea de OTRA cuando termina (83 consultas), con la configuración del teléfono
([ADR 0009](../../../../docs/ingenieria/adr/0009-en-el-telefono-el-modelo-genera-solo-el-numero.md): el modelo genera
solo el número, 6 tokens). Da la demora por línea, procesar y generar, si iOS cierra la app por memoria, cuánta
memoria queda, si el reconocedor sigue a tiempo real y el estado térmico.

**E2B no se vuelve a medir.** Lo decidió Mateo el 2026-11-30, para que salga más rápido: la referencia son las
corridas de E2B del 2026-11-21, que `resumir.py` pone al lado:

| Referencia de E2B | Qué tiene de distinto respecto de esta pasada |
|---|---|
| [`asr-y-detector`](../2026-11-21_iphone-15-pro-max-asr-y-detector/asr-y-detector/) (2026-11-21) | Misma pasada con reconocedor, pero con 14 tokens (antes del ADR 0009). |
| [`iphone-numero`](../2026-11-21_solo-el-numero/iphone-numero/) (2026-11-21) | Solo el número, pero sin reconocedor, una línea detrás de otra y con el teléfono en `serious`: 0,54 s por línea. |

## Con qué archivo

El GGUF es la capa de modelo de Ollama, bajada del registro sin Ollama, como el de E2B desde el
[2026-11-20](../2026-11-20_iphone-15-pro-max-latencia/README.md#configuración). Verificado el 2026-11-30:

| Modelo | Etiqueta de Ollama | Digest del manifiesto | Capa de modelo (SHA-256) | Bytes |
|---|---|---|---|---:|
| E4B | `gemma4:e4b-it-q4_K_M` | `dc35e8d9c606…`, el mismo que corrió en Colab | `370c2879f17648d337b0ab4e208fdce348e24d1060064e93d7645daafd56d39c` | 5.493.439.296 |
| E2B (referencia) | `gemma4:e2b-it-q4_K_M` | — | `6dd7ac24fe13a238898e16e253ebc7a72fa27fb83f2658c2f6c241df3af5937d` | 3.502.493.472 |

- **Cómo se verificó:** se pidió el manifiesto de `gemma4:e4b-it-q4_K_M` a `registry.ollama.ai`; su SHA-256 es
  `dc35e8d9c6061baa…`, el digest que registra la corrida de Colab. La capa `application/vnd.ollama.image.model` de ese
  manifiesto es la de la tabla; el registro informa ese tamaño (`content-length`).
- **Los 6,6 GB de Ollama** son la capa de modelo (5,49 GB) más el proyector de imagen (0,99 GB) y un modelo borrador
  (0,10 GB), que `llama-server` no usa. Con E2B también se copió solo la capa de modelo.
- **Es el equivalente de E2B:** leídos los metadatos de los primeros 16 MB de cada archivo, los dos son
  `general.architecture = gemma4`, `general.file_type = 15` (Q4_K_M), con la misma mezcla de tipos de tensor (F32, Q4_K,
  Q6_K y uno BF16) y la misma matriz de importancia del mismo publicador. Cambia el tamaño: 42 capas contra 35,
  embedding 2560 contra 1536.
- **El `llama-server` de `6c01da62` carga E4B, comprobado en la Mac** (paso 3,
  [`seco-mac-e4b/`](seco-mac-e4b/)): 83/83 consultas válidas. Lo único que difiere en los metadatos además de los
  tamaños es que `feed_forward_length` es un número y no una lista por capa, y ese commit lo lee con `get_key_or_arr`,
  que acepta las dos formas. En el teléfono corre el mismo commit compilado para iOS; ahí todavía no se cargó.

## Regla de lectura, escrita antes de medir

> **Estado: propuesta sin discutir.** El umbral de 1,5 s y los criterios de memoria los propuse yo en la
> [corrida de Colab](../2026-11-30_gemma4-e4b/README.md#regla-escrita-antes-de-correr); no son una decisión del
> equipo. La decisión de adoptar E4B es de Mateo.

**E4B anda en el teléfono** si, en `asr-e4b`, se cumplen todas:

1. **Demora:** la mediana por línea no supera **1,5 s**.
2. Las 83 consultas son válidas.
3. **Memoria:** iOS no cierra la app.
4. El reconocedor termina el audio sin ningún bloque con más de 1 s de atraso.

Se informa además, sin que decida: p95 y máximo por línea, «servidor por línea» (procesar + generar, sin la red),
memoria (pico de `footprint`, pico residente, mínimo disponible), estado térmico, y las dos referencias de E2B con sus
diferencias. Las líneas en que el riesgo de E4B difiere del de E2B son un dato del modelo, no de detección: la
detección de E4B se midió en Colab.

Si no cumple, E4B queda como mejora futura y sigue E2B. `resumir.py` aplica la regla y la imprime.

## Pasos para Mateo

**Lo que queda son los pasos 6 a 8, con el teléfono.** Los pasos 1 a 5 se hicieron el 2026-11-30 desde la Mac y
quedan escritos para repetir desde cero:

- la app compilada con los dos `construir.sh`, firmada e instalada (Mateo confió en el certificado en el teléfono);
- E4B bajado a `~/modelos-iphone/` y verificado (SHA-256 y tamaño de la tabla);
- E4B cargado en la Mac con el `llama-server` de `6c01da62` (`build_info` `b12177-6c01da627`): las 83 consultas
  válidas, en [`seco-mac-e4b/`](seco-mac-e4b/);
- el audio sintetizado de nuevo: el WAV salió igual byte a byte al del 2026-11-21 (SHA-256 `07682ffe…`, el de
  `agenda.json`);
- Silero (SHA-256 `9e2449e1…`, el del proyecto) y los cuatro archivos de Parakeet bajados del release `asr-models` de
  sherpa-onnx, y copiados al teléfono junto con el audio y E4B.

### Lo de desarrollador

Hace falta lo mismo que el 2026-11-20 ([Qué hizo Mateo a mano](../2026-11-20_iphone-15-pro-max-latencia/README.md#qué-hizo-mateo-a-mano)):
Xcode con el componente de iOS, la cuenta de Apple en Xcode con un certificado «Apple Development», el iPhone
emparejado con la Mac y el Modo de desarrollador activado en el teléfono. Se comprueba desde la Mac:

```sh
xcodebuild -version
security find-identity -v -p codesigning
xcrun devicectl list devices
xcrun devicectl device info details --device UDID | grep "Developer Mode"
```

Tienen que salir Xcode, un certificado «Apple Development» válido, el iPhone `available (paired)` y `Developer Mode
Status: Enabled`. El 2026-11-30 estaban las cuatro cosas. El equipo de firma (`TEAM_ID`) es el `OU` del certificado:
`security find-certificate -c "Apple Development" -p | openssl x509 -noout -subject`. Conviene reusar el
identificador de la app de la vez anterior (está en el perfil de aprovisionamiento vencido, en
`~/Library/Developer/Xcode/UserData/Provisioning Profiles/`), para no registrar otro en la cuenta.

### Antes, en la Mac (sin el teléfono)

1. **Probar que los scripts andan**, contra un servidor y un `xcrun` falsos. Tarda lo que la pasada real (unos 15 min):

   ```sh
   cd experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone
   python3 -I prueba_en_seco.py
   ```

   Tiene que terminar en `prueba en seco: bien`.

2. **Bajar y verificar E4B** (en una carpeta fuera del repo, por ejemplo `~/modelos-iphone`):

   ```sh
   curl -L -o gemma-e4b.gguf https://registry.ollama.ai/v2/library/gemma4/blobs/sha256:370c2879f17648d337b0ab4e208fdce348e24d1060064e93d7645daafd56d39c
   shasum -a 256 gemma-e4b.gguf
   ```

   El SHA-256 tiene que ser el de la tabla.

3. **Compilar la app y comprobar que el runtime carga E4B.** `construir.sh` del 2026-11-20 compila llama.cpp
   `6c01da62` para iOS; `construir.sh` del 2026-11-21 agrega el reconocedor y arma la app que se usa. El UDID sale de
   `xcrun devicectl list devices`. Para la Mac se compila el servidor del mismo commit con la misma copia de llama.cpp:

   ```sh
   ../2026-11-20_iphone-15-pro-max-latencia/construir.sh CARPETA_DE_TRABAJO TEAM_ID ID.DE.LA.APP UDID
   ../2026-11-21_iphone-15-pro-max-asr-y-detector/construir.sh CARPETA_DE_TRABAJO TEAM_ID ID.DE.LA.APP UDID
   cmake -S CARPETA_DE_TRABAJO/llama.cpp -B CARPETA_DE_TRABAJO/llama-mac -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_BUILD_SERVER=ON -DLLAMA_BUILD_UI=OFF -DLLAMA_USE_PREBUILT_UI=OFF -DLLAMA_OPENSSL=OFF
   cmake --build CARPETA_DE_TRABAJO/llama-mac --target llama-server -j 8
   ```

   El `construir.sh` del 2026-11-21 se corrió entero por primera vez el 2026-11-30 (antes, sus pasos se habían
   corrido a mano): le faltaba indicarle a sherpa-onnx dónde está onnxruntime para iOS, y se corrigió. Con eso los dos
   `construir.sh` compilaron y firmaron la app, y se instaló en el teléfono. La primera firma pide permiso para usar la
   clave del certificado en el llavero: contraseña de la Mac y «Permitir siempre». El comando de la Mac también se
   probó ese día: compila. Si `xcodebuild` no encuentra el iPhone (pasa cuando el teléfono figura `unavailable` en
   `xcrun devicectl list devices`), con un perfil vigente que ya incluye el teléfono alcanza con repetir el último
   paso con `-destination "generic/platform=iOS"`; así se recompiló la app de la segunda prueba.

   Con E4B levantado en la Mac, en otra terminal, el recorrido entero de las seis conversaciones:

   ```sh
   CARPETA_DE_TRABAJO/llama-mac/bin/llama-server -m ~/modelos-iphone/gemma-e4b.gguf --host 127.0.0.1 --port 18080 -c 4096 -np 1 --no-webui -ngl 99
   ```

   ```sh
   cd experiments/slm-directo
   python3 correr_android_latencia.py --conversaciones corridas/2026-11-11_a56-latencia-172/conversaciones-sub-6.json --salida corridas/2026-11-30_gemma4-e4b-iphone/seco-mac-e4b --prompt c-consejos-corte-riesgo --consulta numero --prefijo salto --servidor "llama-server -m gemma-e4b.gguf -c 4096 -np 1 --no-webui -ngl 99 (Mac, Metal, 6c01da62)"
   ```

   Tiene que cargar el modelo y dejar 83 consultas válidas en `seco-mac-e4b/turnos.jsonl`, con 6 tokens generados (7
   cuando el riesgo tiene dos decimales, como `0.05`). Si `llama-server` no carga E4B, se para acá: el teléfono corre
   el mismo runtime. El 2026-11-30 cargó y dio 83/83; sus tiempos son de la Mac y no van a ninguna tabla.

4. **El audio y los modelos del reconocedor**, como el 2026-11-21 ([Repetir](../2026-11-21_iphone-15-pro-max-asr-y-detector/README.md#repetir)):
   `python3 -I ../2026-11-21_iphone-15-pro-max-asr-y-detector/sintetizar.py audio.wav` (con `say` y `afconvert`, sin
   ffmpeg), `silero_vad.onnx` y los cuatro archivos de Parakeet del release `asr-models` de sherpa-onnx. El WAV y los
   modelos no van al repo.

### Con el teléfono

5. **Instalar y copiar.** Instalar la app y, con el teléfono desbloqueado, confiar en el certificado (Ajustes →
   General → VPN y gestión de dispositivos). En el teléfono tienen que entrar unos 6,5 GB.

   ```sh
   xcrun devicectl device install app --device UDID CARPETA_DE_TRABAJO/app-asr/Release-iphoneos/DetectorLab.app
   ```

   Después, con `xcrun devicectl device copy to --device UDID --domain-type appDataContainer --domain-identifier
   ID.DE.LA.APP --source ARCHIVO --destination DESTINO`: `gemma-e4b.gguf` → `Documents/gemma-e4b.gguf`, `audio.wav` →
   `Documents/audio.wav`, `silero_vad.onnx` → `Documents/asr/silero_vad.onnx` y los cuatro de Parakeet →
   `Documents/asr/parakeet/`.

6. **Preparar el teléfono:** desenchufado, Modo de bajo consumo apagado, VPN apagada, en la misma Wi-Fi que la Mac,
   frío (sin usarlo un rato antes), desbloqueado y con la app en pantalla todo el tiempo. La IP está en Ajustes → Wi-Fi →
   (i), y hay que mirarla justo antes de medir: con la dirección Wi-Fi privada rotativa cambia. El 2026-11-30 el
   primer intento falló así («llama-server no respondió a tiempo»; el teléfono ya no estaba en la IP anotada, aunque
   había cargado el modelo). La app anota estado térmico, batería y si está enchufado; la VPN no. Es como el 2026-11-21, que empezó en
   `nominal` y desenchufado.

7. **Medir** (unos 15 min):

   ```sh
   sh medir.sh asr-e4b IP UDID ID.DE.LA.APP
   ```

8. **Resumir:**

   ```sh
   python3 -I resumir.py asr-e4b
   ```

Si la pasada falla por algo ajeno al modelo (el 2026-11-21 `devicectl` no pudo relanzar la app una vez, error 10004),
se borra `asr-e4b/` y se corre de nuevo, anotando que se repitió. Si iOS cierra la app con E4B, eso es un resultado: no
se repite, se anota (`app_viva_al_final` en `medir.json`, y el `runtime.log`).

## Qué tiene que quedar

En esta carpeta:

- `asr-e4b/`: `turnos.jsonl`, `manifiesto.json`, `medir.json`, `recursos.log`, `runtime.log`, `ejecucion.log` y
  `asr.jsonl`.
- `seco-mac-e4b/`: la prueba en la Mac del paso 3 (no es medición del teléfono).
- `resumen.json`, de `resumir.py`.
- Antes de subir: reemplazar la IP del teléfono por `IP_DEL_TELEFONO` en `asr-e4b/manifiesto.json` (`base`), como el
  2026-11-21.

Con eso se escribe `analisis.md`. Las salidas no se copian a otros documentos.

## Cómo se mide

- **Los mismos scripts de E2B, con el modelo como parámetro.** [`medir.py`](../2026-11-21_iphone-15-pro-max-asr-y-detector/medir.py)
  y [`ejecutar_agenda.py`](../2026-11-21_iphone-15-pro-max-asr-y-detector/ejecutar_agenda.py) aceptan desde esta
  corrida `--modelo-archivo` (el GGUF que carga `llama-server`), `--modelo` (lo que se anota en el manifiesto),
  `--consulta numero` (solo el número, ADR 0009) y `--carpeta` (dónde quedan los resultados);
  [`medir_iphone.py`](../2026-11-21_solo-el-numero/medir_iphone.py), las mismas salvo `--consulta`, que ya tenía. Sin
  esas opciones hacen lo mismo que antes: contra el servidor falso, la salida con los valores por defecto es igual
  campo por campo a la de antes del cambio, salvo los tiempos y el hash del archivo cambiado. [`medir.sh`](medir.sh)
  llama a `medir.py` con las opciones de esta pasada.
- **El modelo de la corrida queda registrado tres veces:** el `-m` de la línea del servidor en `medir.json`,
  `props.model_path` (lo que informa `llama-server`) y `configuracion.modelo` en `manifiesto.json`.
- **[`resumir.py`](resumir.py)** pasa la corrida y las dos referencias de E2B por `resumen()` del
  [`resumir.py` del 2026-11-20](../2026-11-20_iphone-15-pro-max-latencia/resumir.py) y por `extra()` del
  [del 2026-11-21](../2026-11-21_iphone-15-pro-max-asr-y-detector/resumir.py): las definiciones de las mediciones de
  E2B. «Por línea» incluye la Wi-Fi; «servidor por línea» no.
- **[`prueba_en_seco.py`](prueba_en_seco.py)** levanta un `llama-server` falso en el puerto 18080 y un `xcrun` falso
  que imita `devicectl` (lanzar, copiar, detalles, cerrar), corre `medir.sh` en una carpeta temporal y `resumir.py`, y
  verifica que la app se lance con `gemma-e4b.gguf` y el reconocedor, que el manifiesto registre el modelo, que las 83
  consultas sean válidas con 6 tokens y que salga la regla.

## Límites, sabidos antes de medir

- **La comparación con E2B no es en la misma sesión.** Las referencias son del 2026-11-21, con otra batería, otro
  estado térmico de partida y otra red. Además ninguna es la misma condición: la de reconocedor fue con 14 tokens y la
  de solo el número, sin reconocedor. La regla no depende de esa comparación: se lee contra el umbral.
- **Una pasada y seis conversaciones:** alcanza para diferencias grandes, no para estimar variabilidad.
- **Audio sintético leído de un archivo,** y el detector consulta sobre el texto original, no sobre la transcripción
  (como el 2026-11-21).
- **Otro modelo mueve el riesgo:** las diferencias de riesgo entre E4B y E2B en el teléfono no dicen si E4B detecta
  mejor; eso lo dice la corrida de Colab, que fue con Ollama y 14 tokens. Que E4B en `llama-server` con solo el número
  avise igual que en Ollama no se comprueba acá
  ([H11](../../../../docs/hallazgos/H11-el-riesgo-cambia-con-el-runtime.md)).
- **El estado térmico no se controla, se anota.**

## Archivos

- [`medir.sh`](medir.sh): las pasadas (`asr-e4b` y `asr-e4b-2`).
- [`memoria_mac.sh`](memoria_mac.sh) y [`memoria_mac.py`](memoria_mac.py) → [`memoria-mac.json`](memoria-mac.json): la memoria de
  `llama-server` en la Mac con distintas opciones.
- [`analisis.md`](analisis.md): el análisis de la primera pasada.
- [`resumir.py`](resumir.py): la tabla, las referencias y la regla.
- [`prueba_en_seco.py`](prueba_en_seco.py): la prueba sin teléfono.
