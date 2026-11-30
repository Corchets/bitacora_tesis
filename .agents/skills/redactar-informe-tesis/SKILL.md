---
name: redactar-informe-tesis
description: Redacta y revisa tesis, trabajos finales e informes experimentales de ingeniería en español de Argentina. Aplica una voz académica directa, ejemplos concretos y trazabilidad entre afirmaciones, pruebas y fuentes.
---

# Redacción académica de ingeniería

## Partir de la evidencia

- Leer el apartado, las decisiones vigentes y las fuentes primarias de lo que se afirma. Tomar una guía de estilo dada por el usuario como referencia de redacción en su ubicación original.
- Identificar qué se evaluó, con qué datos y en qué entorno. Distinguir las mediciones experimentales, la demostración y el despliegue previsto. Si se ensayaron componentes por separado, nombrar qué se midió en cada ensayo.
- Usar el pasado para lo realizado, el presente para conceptos vigentes y el condicional para una integración propuesta. Preferir sujetos concretos y formas impersonales como «se compararon» o «el estudio evalúa».

## Desarrollar el argumento

- Abrir con una situación concreta cuando ayude a entender la decisión de ingeniería. Pasar de la escena al problema, a sus consecuencias observables y a la pregunta evaluada. Dejar el recorrido por capítulos al índice.
- Darle a cada párrafo una tarea. Definir los términos y siglas al introducirlos. Si una definición sigue siendo abstracta, dar un ejemplo breve y explicar qué cambio permite distinguir.
- Formular objetivos con verbos que se puedan verificar, como comparar, estimar, medir o caracterizar. En el alcance, explicar el criterio de inclusión, dar un caso límite y decir qué implicación tiene. Ubicar las ampliaciones y los ensayos aún pendientes en mejoras futuras.
- Ajustar la extensión al argumento. Desarrollar una explicación hasta que se entienda, con independencia de un número orientativo de páginas. Conservar el vocabulario técnico que aporta precisión.

## Ubicar fuentes y tablas

- En el marco teórico, explicar los mecanismos y citar sus fuentes. En antecedentes, describir el aporte y el límite de cada trabajo para la pregunta actual. En mejoras futuras, vincular el antecedente con una propuesta, las pruebas necesarias y qué habría que medir.
- Usar tablas para comparar casos con las mismas dimensiones. Elegir columnas que respondan preguntas, por ejemplo qué se mide, con qué datos y qué limita la interpretación. Presentar la tabla antes de mostrarla, poner el título arriba y explicar después la diferencia que importa. Desarrollar en prosa las relaciones y los argumentos que necesitan contexto.
- Conservar el sistema de citas del documento. Un dato externo debe tener una fuente y una cifra propia, una corrida o análisis identificable. Al trasladar una referencia entre secciones, revisar las remisiones y la bibliografía.

## Figuras

- Todas las figuras comparten un estilo: el de `docs/tesis/figuras.css`. Cada figura es un `docs/tesis/figura-N-M.html`
  que se pasa a PNG con `python3 docs/tesis/dibujar_figuras.py`. No usar Mermaid ni otro estilo de diagrama.
- El estilo: cajas redondeadas con el nombre en negrita y una o dos líneas de detalle debajo, flechas negras con una
  etiqueta corta que dice qué pasa de una caja a la otra, grupos con borde punteado y título, y una leyenda al pie
  que explica cada color. Los colores tienen el mismo significado en todas las figuras (por ejemplo, verde es siempre
  lo que ve la persona).
- La figura se inserta a ancho completo (`{width=100%}`) y tiene que leerse impresa en A4 sin ampliar.
- Nombrar componentes y etapas con los mismos términos que el texto. Poner el título debajo, como
  *Figura N.M. Título.*, y presentarla en el texto antes de mostrarla. Las tablas llevan el título arriba.
- Al cambiar una figura, volver a dibujar el PNG y mirarlo antes de entregar.

## Antes de entregar

Comprobar que cada corrección pedida aparece en el apartado correspondiente. Verificar que las afirmaciones distinguen lo
medido de lo propuesto, que los ejemplos tienen una función y que las tablas se leen sin perder información. Si se pide
una versión para leer, abrir y revisar la exportación. Aplicar esta voz al texto académico. Para ensayos personales o
reflexivos en primera persona, usar la preferencia de estilo que corresponda a ese encargo.
