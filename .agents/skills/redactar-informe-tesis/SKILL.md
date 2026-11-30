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
- Usar tablas para comparar casos con las mismas dimensiones. Elegir columnas que respondan preguntas, por ejemplo qué se mide, con qué datos y qué limita la interpretación. Presentar la tabla antes de mostrarla, rotularla en APA 7 (ver Figuras) y explicar después la diferencia que importa. Desarrollar en prosa las relaciones y los argumentos que necesitan contexto.
- Conservar el sistema de citas del documento. Un dato externo debe tener una fuente y una cifra propia, una corrida o análisis identificable. Al trasladar una referencia entre secciones, revisar las remisiones y la bibliografía.

## Figuras

- Hay dos tipos de figura. Los diagramas (arquitectura, recorridos, etapas) son `docs/tesis/figura-N-M.html` con el
  estilo de `docs/tesis/figuras.css`, que se pasan a PNG con `python3 docs/tesis/dibujar_figuras.py`. Los gráficos de
  datos salen de `docs/tesis/figuras/generar_figuras.py`, que lee cada cifra de su corrida (reglas en el §1 del
  esqueleto). No usar Mermaid ni imágenes hechas a mano.
- El estilo: cajas redondeadas con el nombre en negrita y una o dos líneas de detalle debajo, flechas negras con una
  etiqueta corta que dice qué pasa de una caja a la otra, grupos con borde punteado y título, y una leyenda al pie
  que explica cada color. Los colores tienen el mismo significado en todas las figuras (por ejemplo, verde es siempre
  lo que ve la persona).
- La figura se inserta a ancho completo (`{width=100%}`) y tiene que leerse impresa en A4 sin ampliar.
- Nombrar componentes y etapas con los mismos términos que el texto, y presentar la figura en el texto antes de
  mostrarla. Toda la letra de la figura queda entre 8 y 14 pt impresa: con el ancho de 900 px, al menos 16 px.
- Rótulos en APA 7, para figuras y tablas, con numeración por capítulo. Arriba van el número en negrita y, en la
  línea siguiente, el título en cursiva, sin punto final. Las aclaraciones van debajo, después de *Nota.*:

  ```
  **Figura 4.1**

  *Pipeline del sistema, desde el audio hasta el aviso*

  ![](figura-4-1.png){width=100%}

  *Nota.* La línea punteada es la segunda consulta al detector.
  ```

  Las tablas siguen el mismo formato: `**Tabla 4.1**`, el título en cursiva y la tabla debajo.
- Al cambiar una figura, volver a dibujar el PNG y mirarlo antes de entregar.

## Antes de entregar

Comprobar que cada corrección pedida aparece en el apartado correspondiente. Verificar que las afirmaciones distinguen lo
medido de lo propuesto, que los ejemplos tienen una función y que las tablas se leen sin perder información. Si se pide
una versión para leer, abrir y revisar la exportación. Aplicar esta voz al texto académico. Para ensayos personales o
reflexivos en primera persona, usar la preferencia de estilo que corresponda a ese encargo.
