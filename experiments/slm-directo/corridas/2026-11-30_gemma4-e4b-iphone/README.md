# Gemma 4 E4B en el iPhone 15 Pro Max — 2026-11-30

> **Estado al 2026-11-30: preparado, sin medir.** Lo corre Mateo con el teléfono. Este README está escrito antes de
> medir; los resultados van en `analisis.md` cuando estén.

E4B pasó la regla de la [corrida en Colab](../2026-11-30_gemma4-e4b/analisis.md) (test: 88/100 estafas contra 75,
14/56 avisos en legítimas contra 17). Esa corrida dejó como condición para adoptarlo que ande en el teléfono. Esta
corrida mide eso: **demora por línea y memoria de E4B en el iPhone, contra E2B en la misma sesión.** No mide detección.
La configuración del sistema y los ADR no cambian por esta corrida: se decide después de medir.

## Qué se mide

Lo mismo que se midió con E2B, con los mismos scripts y la configuración del teléfono
([ADR 0009](../../../../docs/ingenieria/adr/0009-en-el-telefono-el-modelo-genera-solo-el-numero.md): el modelo genera
solo el número, 6 tokens):

1. **Detector solo** (como [`iphone-numero`](../2026-11-21_solo-el-numero/README.md#en-el-iphone-15-pro-max)): las
   seis conversaciones de desarrollo de
   [`conversaciones-sub-6.json`](../2026-11-11_a56-latencia-172/conversaciones-sub-6.json) (83 consultas), una línea
   detrás de otra, por Wi-Fi. Da la demora por línea, procesar y generar, y la memoria.
2. **Reconocedor de voz y detector a la vez** (como
   [`asr-y-detector`](../2026-11-21_iphone-15-pro-max-asr-y-detector/README.md)): Parakeet sobre el audio sintético de
   las mismas seis conversaciones, a ritmo real (12 min 18 s), y el detector consultando cada línea de OTRA cuando
   termina. Da si iOS cierra la app por memoria, cuánta memoria queda y si el reconocedor sigue a tiempo real.
   Esta vez, con solo el número (la pasada del 2026-11-21 fue con 14 tokens).

**E2B vuelve a medirse en la misma sesión**, intercalado con E4B, para comparar en el mismo estado térmico. Los
0,54 s del 2026-11-21 quedan como referencia histórica, no como la comparación principal: se midieron con el teléfono
en `serious`.

## Con qué archivos

Los dos GGUF son la capa de modelo de Ollama, bajada del registro sin Ollama, como el de E2B desde el
[2026-11-20](../2026-11-20_iphone-15-pro-max-latencia/README.md#configuración). Verificado el 2026-11-30:

| Modelo | Etiqueta de Ollama | Digest del manifiesto | Capa de modelo (SHA-256) | Bytes |
|---|---|---|---|---:|
| E4B | `gemma4:e4b-it-q4_K_M` | `dc35e8d9c606…`, el mismo que corrió en Colab | `370c2879f17648d337b0ab4e208fdce348e24d1060064e93d7645daafd56d39c` | 5.493.439.296 |
| E2B | `gemma4:e2b-it-q4_K_M` | — | `6dd7ac24fe13a238898e16e253ebc7a72fa27fb83f2658c2f6c241df3af5937d` | 3.502.493.472 |

- **Cómo se verificó:** se pidió el manifiesto de `gemma4:e4b-it-q4_K_M` a `registry.ollama.ai`; su SHA-256 es
  `dc35e8d9c6061baa…`, el digest que registra la corrida de Colab. La capa `application/vnd.ollama.image.model` de ese
  manifiesto es la de la tabla; el registro informa ese tamaño (`content-length`).
- **Los 6,6 GB de Ollama** son la capa de modelo (5,49 GB) más el proyector de imagen (0,99 GB) y un modelo borrador
  (0,10 GB), que `llama-server` no usa. Con E2B también se copió solo la capa de modelo.
- **Es el equivalente de E2B:** leídos los metadatos de los primeros 16 MB de cada archivo, los dos son
  `general.architecture = gemma4`, `general.file_type = 15` (Q4_K_M), con la misma mezcla de tipos de tensor (F32, Q4_K,
  Q6_K y uno BF16) y la misma matriz de importancia del mismo publicador. Cambia el tamaño: 42 capas contra 35,
  embedding 2560 contra 1536.
- **No está comprobado que el `llama-server` de `6c01da62` cargue E4B.** Carga E2B, y E4B es la misma arquitectura.
  Lo único que difiere en los metadatos además de los tamaños es que `feed_forward_length` es un número y no una lista
  por capa; el código de ese commit lo lee con `get_key_or_arr`, que acepta las dos formas (`src/llama-model.cpp`).
  Hasta que corra no se sabe. Lo comprueba el paso 3, en la Mac, antes de tocar el teléfono. El comando de compilación
  para la Mac del paso 3 se probó el 2026-11-30: compila.

## Regla de lectura, escrita antes de medir

> **Estado: propuesta sin discutir.** El umbral de 1,5 s y los criterios de memoria los propuse yo en la
> [corrida de Colab](../2026-11-30_gemma4-e4b/README.md#regla-escrita-antes-de-correr); no son una decisión del
> equipo. La decisión de adoptar E4B es de Mateo.

**E4B anda en el teléfono** si se cumplen las dos:

1. **Demora:** en cada corrida de E4B con el detector solo (`e4b-1` y `e4b-2`), la mediana por línea no supera
   **1,5 s**.
2. **Memoria:** en `asr-e4b`, iOS no cierra la app, las 83 consultas son válidas y el reconocedor termina el audio sin
   ningún bloque con más de 1 s de atraso.

Se informa además, sin que decida:

- E4B contra E2B en la misma sesión, por pares en el mismo momento térmico: `e4b-1` contra `e2b-1` y `e4b-2` contra
  `e2b-2` (mediana y p95 por línea, procesar, generar).
- E4B contra los 0,54 s de E2B del 2026-11-21.
- Memoria de E4B contra E2B, con y sin reconocedor: pico de `footprint`, pico residente y mínimo disponible.
- Estado térmico de cada corrida.
- Líneas en que el riesgo de E4B difiere del de E2B (dato del modelo, no de detección: la detección de E4B se midió en
  Colab).

Si no cumple, E4B queda como mejora futura y sigue E2B. `resumir.py` aplica la regla y la imprime.

## Pasos para Mateo

La app de medición se firmó con la cuenta gratuita, que vence a los 7 días, y no está instalada en el teléfono: hay
que compilarla e instalarla de nuevo. Una sola app sirve para todo: la del reconocedor sin la variable `ASR_WAV` corre
solo `llama-server`.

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

Después de instalar la app hay un solo paso en el teléfono: Ajustes → General → VPN y gestión de dispositivos →
confiar en el certificado de desarrollador.

### Antes, en la Mac (sin el teléfono)

1. **Probar que los scripts andan**, contra un servidor y un `xcrun` falsos (unos segundos):

   ```sh
   cd experiments/slm-directo/corridas/2026-11-30_gemma4-e4b-iphone
   python3 -I prueba_en_seco.py
   ```

   Tiene que terminar en `prueba en seco: bien`.

2. **Bajar y verificar los dos modelos** (en una carpeta fuera del repo, por ejemplo `~/modelos-iphone`):

   ```sh
   curl -L -o gemma-e4b.gguf https://registry.ollama.ai/v2/library/gemma4/blobs/sha256:370c2879f17648d337b0ab4e208fdce348e24d1060064e93d7645daafd56d39c
   curl -L -o gemma.gguf https://registry.ollama.ai/v2/library/gemma4/blobs/sha256:6dd7ac24fe13a238898e16e253ebc7a72fa27fb83f2658c2f6c241df3af5937d
   shasum -a 256 gemma-e4b.gguf gemma.gguf
   ```

   Los SHA-256 tienen que ser los de la tabla.

3. **Compilar la app y comprobar que el runtime carga E4B.** `construir.sh` del 2026-11-20 compila llama.cpp
   `6c01da62` para iOS; `construir.sh` del 2026-11-21 agrega el reconocedor. `TEAM_ID` y el identificador de la app
   son los de la vez anterior; el UDID sale de `xcrun devicectl list devices`. Para la Mac se compila el servidor del
   mismo commit con la misma copia de llama.cpp:

   ```sh
   ../2026-11-20_iphone-15-pro-max-latencia/construir.sh CARPETA_DE_TRABAJO TEAM_ID ID.DE.LA.APP UDID
   ../2026-11-21_iphone-15-pro-max-asr-y-detector/construir.sh CARPETA_DE_TRABAJO TEAM_ID ID.DE.LA.APP UDID
   cmake -S CARPETA_DE_TRABAJO/llama.cpp -B CARPETA_DE_TRABAJO/llama-mac -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF -DLLAMA_BUILD_TESTS=OFF -DLLAMA_BUILD_EXAMPLES=OFF -DLLAMA_BUILD_SERVER=ON -DLLAMA_BUILD_UI=OFF -DLLAMA_USE_PREBUILT_UI=OFF -DLLAMA_OPENSSL=OFF
   cmake --build CARPETA_DE_TRABAJO/llama-mac --target llama-server -j 8
   ```

   Con E4B levantado en la Mac, en otra terminal, el recorrido entero de las seis conversaciones:

   ```sh
   CARPETA_DE_TRABAJO/llama-mac/bin/llama-server -m ~/modelos-iphone/gemma-e4b.gguf --host 127.0.0.1 --port 18080 -c 4096 -np 1 --no-webui -ngl 99
   ```

   ```sh
   cd experiments/slm-directo
   python3 correr_android_latencia.py --conversaciones corridas/2026-11-11_a56-latencia-172/conversaciones-sub-6.json --salida corridas/2026-11-30_gemma4-e4b-iphone/seco-mac-e4b --prompt c-consejos-corte-riesgo --consulta numero --prefijo salto --servidor "llama-server -m gemma-e4b.gguf -c 4096 -np 1 --no-webui -ngl 99 (Mac, Metal, 6c01da62)"
   ```

   Tiene que cargar el modelo y dejar 83 consultas válidas en `seco-mac-e4b/turnos.jsonl`. Si `llama-server` no carga
   E4B, se para acá: el teléfono corre el mismo runtime.

   El `construir.sh` del 2026-11-21 se corrió entero por primera vez el 2026-11-30 (antes, sus pasos se habían
   corrido a mano): le faltaba indicarle a sherpa-onnx dónde está onnxruntime para iOS, y se corrigió. Con eso los dos
   `construir.sh` compilaron, firmaron e instalaron la app. La primera firma pide permiso para usar la clave del
   certificado en el llavero: contraseña de la Mac y «Permitir siempre».

4. **El audio y los modelos del reconocedor**, como el 2026-11-21 ([Repetir](../2026-11-21_iphone-15-pro-max-asr-y-detector/README.md#repetir)):
   `python3 -I ../2026-11-21_iphone-15-pro-max-asr-y-detector/sintetizar.py audio.wav` (con `say` y `afconvert`, sin
   ffmpeg), `silero_vad.onnx` y los cuatro archivos de Parakeet del release `asr-models` de sherpa-onnx. El WAV y los
   modelos no van al repo.

### Con el teléfono

5. **Instalar y copiar.** Con el teléfono desbloqueado, confiar en el certificado (Ajustes → General → VPN y gestión de
   dispositivos) después de instalar. En el teléfono tienen que entrar unos 10 GB.

   ```sh
   xcrun devicectl device install app --device UDID CARPETA_DE_TRABAJO/app-asr/Release-iphoneos/DetectorLab.app
   ```

   Después, con `xcrun devicectl device copy to --device UDID --domain-type appDataContainer --domain-identifier
   ID.DE.LA.APP --source ARCHIVO --destination DESTINO`: `gemma.gguf` → `Documents/gemma.gguf`, `gemma-e4b.gguf` →
   `Documents/gemma-e4b.gguf`, `audio.wav` → `Documents/audio.wav`, `silero_vad.onnx` → `Documents/asr/silero_vad.onnx`
   y los cuatro de Parakeet → `Documents/asr/parakeet/`.

6. **Preparar el teléfono:** desenchufado, Modo de bajo consumo apagado, VPN apagada, en la misma Wi-Fi que la Mac,
   frío (sin usarlo un rato antes), desbloqueado y con la app en pantalla todo el tiempo. La IP está en Ajustes → Wi-Fi →
   (i). La app anota estado térmico, batería y si está enchufado; la VPN no.

7. **Bloque 1, detector solo** (unos 10 min). Las cuatro corridas seguidas, en este orden (E2B, E4B, E4B, E2B: cada
   modelo tiene una corrida más fría y una más caliente):

   ```sh
   sh medir.sh detector IP UDID ID.DE.LA.APP
   ```

8. **Esperar 20 minutos con la app cerrada.**

9. **Bloque 2, reconocedor y detector con E4B** (unos 15 min):

   ```sh
   sh medir.sh asr-e4b IP UDID ID.DE.LA.APP
   ```

10. **Esperar 20 minutos con la app cerrada.**

11. **Bloque 3, reconocedor y detector con E2B** (unos 15 min):

    ```sh
    sh medir.sh asr-e2b IP UDID ID.DE.LA.APP
    ```

12. **Resumir:**

    ```sh
    python3 -I resumir.py e2b-1 e4b-1 e4b-2 e2b-2 asr-e4b asr-e2b
    ```

Si una corrida falla (el 2026-11-21 `devicectl` no pudo relanzar la app una vez, error 10004), se borra su carpeta y se
repite esa sola con el comando que imprime `medir.sh`, anotando que se repitió. Si iOS cierra la app con E4B, eso es
un resultado: no se repite, se anota (`app_viva_al_final` en `medir.json`, y el `runtime.log`).

## Qué tiene que quedar

En esta carpeta:

- `e2b-1/`, `e4b-1/`, `e4b-2/`, `e2b-2/`, `asr-e4b/`, `asr-e2b/`: cada una con `turnos.jsonl`, `manifiesto.json`,
  `medir.json`, `recursos.log`, `runtime.log` y `ejecucion.log`; las de ASR, además `asr.jsonl`.
- `seco-mac-e4b/`: la prueba en la Mac del paso 3 (no es medición del teléfono).
- `resumen.json`, de `resumir.py`.
- Antes de subir: reemplazar la IP del teléfono por `IP_DEL_TELEFONO` en los `manifiesto.json` de las pasadas con ASR
  (`base`), como el 2026-11-21. En `medir.json` y en las de detector solo no queda.

Con eso se escribe `analisis.md`. Las salidas no se copian a otros documentos.

## Cómo se mide

- **Los mismos scripts de E2B, con el modelo como parámetro.** [`medir_iphone.py`](../2026-11-21_solo-el-numero/medir_iphone.py)
  (detector solo) y [`medir.py`](../2026-11-21_iphone-15-pro-max-asr-y-detector/medir.py) con
  [`ejecutar_agenda.py`](../2026-11-21_iphone-15-pro-max-asr-y-detector/ejecutar_agenda.py) (con reconocedor) aceptan
  desde esta corrida `--modelo-archivo` (el GGUF que carga `llama-server`), `--modelo` (lo que se anota en el
  manifiesto) y `--carpeta` (dónde quedan los resultados); los de la pasada con reconocedor, además `--consulta numero`.
  Sin esas opciones hacen lo mismo que antes: contra el servidor falso, la salida de `medir_iphone.py` con E2B es igual
  campo por campo a la de antes del cambio, salvo los tiempos. [`medir.sh`](medir.sh) los llama en el orden de los
  pasos.
- **El modelo de cada corrida queda registrado tres veces:** el `-m` de la línea del servidor en `medir.json`,
  `props.model_path` (lo que informa `llama-server`) y `configuracion.modelo` en `manifiesto.json`.
- **[`resumir.py`](resumir.py)** pasa cada corrida por `resumen()` del
  [`resumir.py` del 2026-11-20](../2026-11-20_iphone-15-pro-max-latencia/resumir.py) y por `extra()` del
  [del 2026-11-21](../2026-11-21_iphone-15-pro-max-asr-y-detector/resumir.py): las definiciones de las mediciones de
  E2B. «Por línea» incluye la Wi-Fi; «servidor por línea» (procesar + generar) no.
- **[`prueba_en_seco.py`](prueba_en_seco.py)** levanta un `llama-server` falso en el puerto 18080 y un `xcrun` falso
  que imita `devicectl` (lanzar, copiar, detalles, cerrar), corre `medir.sh detector` en una carpeta temporal y
  `resumir.py`, y verifica que cada corrida cargue su archivo, que el manifiesto lo registre y que las 83 consultas
  sean válidas con 6 tokens. Con `--con-asr` corre además `medir.sh asr-e4b` (unos 15 min, a ritmo real).

## Límites, sabidos antes de medir

- **Seis conversaciones y una o dos pasadas por condición:** alcanza para diferencias grandes, no para estimar
  variabilidad.
- **Audio sintético leído de un archivo,** y el detector consulta sobre el texto original, no sobre la transcripción
  (como el 2026-11-21).
- **Otro modelo mueve el riesgo:** las diferencias de riesgo entre E4B y E2B en el teléfono no dicen si E4B detecta
  mejor; eso lo dice la corrida de Colab, que fue con Ollama y 14 tokens. Que E4B en `llama-server` con solo el número
  avise igual que en Ollama no se comprueba acá
  ([H11](../../../../docs/hallazgos/H11-el-riesgo-cambia-con-el-runtime.md)).
- **El estado térmico no se controla, se anota.** El orden intercalado y las pausas buscan que E2B y E4B corran en
  condiciones parecidas, no iguales.

## Archivos

- [`medir.sh`](medir.sh): los tres bloques.
- [`resumir.py`](resumir.py): la tabla y la regla.
- [`prueba_en_seco.py`](prueba_en_seco.py): la prueba sin teléfono.
