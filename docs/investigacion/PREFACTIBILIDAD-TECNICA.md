# Criterios de prefactibilidad técnica

**Fecha de definición:** 2026-09-17

**Alcance:** prototipo de laboratorio y eventual demo Android

**Issue:** [#24](https://github.com/Corchets/bitacora_tesis/issues/24)

> **Nota del 2026-11-21:** [#24](https://github.com/Corchets/bitacora_tesis/issues/24) está cerrado y los capítulos usan estos umbrales como criterio interno del proyecto ([capítulo 3](../tesis/CAP-03-REQUISITOS-Y-ANALISIS.md#33-requisitos-no-funcionales), [capítulo 7](../tesis/CAP-07-VERIFICACION-Y-PRUEBAS.md)).

Este documento define cómo decidir si el pipeline incremental `audio → ASR → detector → alerta`
es técnicamente prefactible. Fija umbrales de aceptación; no afirma que los modelos ya los cumplan.
La evidencia de cumplimiento debe provenir de un benchmark reproducible.

## 1. Referencia de hardware

La referencia pasó de la gama media a la gama alta. En un Samsung A56 (gama media) se midió el
detector con el prompt anterior: 3,74 s por línea con CPU
([corrida](../../experiments/slm-directo/corridas/2026-11-11_a56-latencia-172/README.md)). En un
iPhone 15 Pro Max (gama alta) se midió la configuración final: 0,79 s por línea con GPU y 2,01 s
con CPU ([corrida](../../experiments/slm-directo/corridas/2026-11-20_iphone-15-pro-max-latencia/README.md)).
El techo de memoria no se cumplió ([RNF-02](../tesis/CAP-03-REQUISITOS-Y-ANALISIS.md#33-requisitos-no-funcionales)).
La batería y la temperatura no se midieron.

## 2. Gates de aceptación

| Dimensión | Criterio de aceptación | Evidencia mínima |
|---|---|---|
| Flujo incremental | ASR produce parciales y el detector actualiza el riesgo por turno, sin esperar el fin de la conversación. | log monotónico con timestamps de audio, cierre de turno, inferencia y alerta |
| Ritmo sostenido | `RTF` conjunto del pipeline **< 1,00** en cada conversación y en el agregado. No puede crecer una cola de audio pendiente. | `RTF` por conversación, media, p95 y máximo |
| Latencia por turno | Desde el cierre de turno hasta el riesgo actualizado: **p95 ≤ 1,5 s** (objetivo) y ninguna configuración se declara aceptable si **p95 > 2,0 s**. El intervalo `(1,5; 2,0] s` se reporta como degradado, no como cumplimiento pleno. | distribución de latencia y definición exacta de inicio/fin |
| Dependencias | Inferencia local, sin envío de audio o transcripciones y sin descarga de modelos durante la corrida. | configuración, log de red o inspección equivalente |
| Calidad mínima | Reportar WER y recall de términos críticos; una reducción de latencia o memoria no es aceptable si elimina pedidos críticos del texto. | salida por conversación y errores sobre términos críticos |

Los umbrales de latencia y de `RTF` son criterios internos del proyecto. No se presentan como
límites universales ni como resultados publicados por terceros.

**Por qué estos umbrales.** `RTF < 1` es la condición mínima para que el procesamiento sostenido
avance más rápido que el audio entrante; por sí sola no garantiza un aviso oportuno. El p95 de
1,5 s por turno es un objetivo inicial de respuesta: exige que casi todos los turnos produzcan una
actualización poco después de terminar. El corte de 2 s distingue una configuración degradada.
Ninguno de esos dos tiempos proviene de un promedio de dispositivos o de una norma clínica: deberán
contrastarse con el margen real entre la alerta y la solicitud o entrega riesgosa (`T_A`, `T_R`,
`T_C`) y con pruebas de uso. Si los resultados muestran que el aviso llega tarde, se revisa el
criterio y se registra la revisión; no se cambia retroactivamente para declarar éxito una corrida.
