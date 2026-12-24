---
title: Empezar por el final (Start At The End)
template: practice.html
lang: es
date: '2018-12-18T18:26:48.625000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Describe cómo es el éxito y úsalo para definir el objetivo del esfuerzo
  authors:
  - sherl0cks
  - infosec812
  - mtakane
  - milovanderlinden
  contributors:
  - author: sherl0cks
    date: '2018-12-18'
  - author: infosec812
    date: '2018-12-18'
  - author: mtakane
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - discovery
  - value
  - insight
  mobiusTag: discovery
  icon: /images/start-at-the-end-illustration.webp
  jumbotronAlt: Una persona dibujada con una chincheta de mapa verde sobre la cabeza, al principio de un camino punteado que sube serpenteando hasta una bandera roja con una estrella amarilla; una flecha naranja vuelve de la bandera hacia la persona
  area: discovery-loop-why
  people: 3+
  time: De 1 a 2 horas
  perspectives:
  - domain-driven-design
  difficulty: easy
  participants:
  - Facilitador o facilitadora
  - Product Owner
  - Patrocinadores de negocio y técnicos
  - Arquitectos
---

## Introducción

Empezar por el final es un ejercicio rápido para acordar el objetivo de un trabajo, y para encontrar las suposiciones que necesitas probar para llegar a él. Viene del capítulo 4 de [Sprint](https://www.thesprintbook.com) {{ <en /> }}, el libro de Jake Knapp y otros.

Los participantes describen primero cómo es el éxito, normalmente dentro de 12 meses, aunque puede ser un plazo más largo o más corto. Después imaginan todas las formas en que el proyecto podría fracasar, y usan ambas cosas para enumerar las preguntas clave y las suposiciones que hay que examinar al principio.

Al final, tienes:

- una comprensión compartida del objetivo de tu trabajo;
- una lista de preguntas clave y suposiciones que examinar pronto, para que el equipo pueda alcanzar ese objetivo;
- las preguntas clave en orden de prioridad.

## ¿Por qué?

- **El valor en el centro:** la mayor parte de la planificación hace malabares con una "lista de la compra de funcionalidades", como la llama Gojko Adzic en [Mapa de impacto](/es/practice/impact-mapping/). Las funcionalidades se entregan, pero a menudo no se alcanza el objetivo de negocio. Empezar por el final pone el valor de negocio en el centro, y hace visibles las suposiciones que podrían llevar al fracaso.
- **Rápido y fácil:** es fácil de facilitar, y a menudo da muy buenos resultados. Eso lo convierte en una buena opción para quien empieza a facilitar, o cuando hay poco tiempo.
- **Una imagen compartida del éxito:** el equipo imagina en conjunto cómo es el futuro cuando tiene éxito.
- **Aprender del miedo:** muchos equipos nunca hablan del fracaso. Sorprende cuánto aprendes sobre un dominio dejando que la gente comparta sus miedos.

## En la práctica

Los participantes no necesitan preparación. Las notas adhesivas y los rotuladores ayudan si quieres que cada persona escriba primero por su cuenta, y luego lo presente.

{% <stages count={5}> %}
{% <stage img="/images/start-at-the-end-success.webp" label="Éxito"> %}
¿Cómo es?
{% </stage> %}
{% <stage img="/images/start-at-the-end-failure.webp" label="Fracaso"> %}
¿Qué podría salir mal?
{% </stage> %}
{% <stage img="/images/start-at-the-end-questions.webp" label="Preguntas"> %}
¿Qué debemos saber?
{% </stage> %}
{% <stage img="/images/start-at-the-end-assumptions.webp" label="Suposiciones"> %}
¿Qué creemos?
{% </stage> %}
{% <stage img="/images/start-at-the-end-prioritise.webp" label="Priorizar"> %}
¿Qué va primero?
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Imagina el éxito.** Pregunta: "Han pasado 12 meses y esta iniciativa ha tenido un éxito enorme. ¿Cómo es eso?" Míralo primero desde el punto de vista del cliente, y luego desde el del negocio.
2. **Imagina el fracaso.** Pregunta: "Han pasado 12 meses y esta iniciativa ha sido un fracaso total. ¿Qué pasó?"
3. **Enumera las preguntas.** A partir de las historias de éxito y de fracaso, pregunta: ¿qué necesitamos saber para asegurarnos de tener éxito? Anota las preguntas que descubren lo desconocido y las incertidumbres.
4. **Enumera las suposiciones.** ¿En qué creencias te apoyas que todavía no has comprobado? Anótalas como suposiciones que verificar.
5. **Prioriza.** Elige las preguntas y las suposiciones que abordar primero, por ejemplo con [dot voting](/practice/dot-voting/) {{ <en /> }}.
{% </steps> %}

{% <example img="/images/start-at-the-end-board-drawing.webp" alt="Un tablero dibujado en cuatro partes: arriba a la izquierda en verde, con una bandera, una estrella y notas adhesivas verdes; arriba a la derecha en rojo, con una señal de advertencia y notas rosas; abajo a la izquierda en azul, con un signo de interrogación y notas azules; abajo a la derecha en amarillo, con un signo de exclamación y notas amarillas; puntos rojos de votación en algunas notas"> %}
### El tablero

Divide una pared o un tablero digital en cuatro áreas: éxito, fracaso, preguntas y suposiciones. Llena primero las dos de arriba, y luego úsalas para llenar las dos de abajo. Los puntos muestran qué preguntas y suposiciones abordará primero el equipo.

Mantén el tablero a la vista en el espacio del equipo durante todo el trabajo. También puedes usar el objetivo como punto de partida de los [Target Outcomes](/practice/target-outcomes/) {{ <en /> }} o de un [Mapa de impacto](/es/practice/impact-mapping/).
{% </example> %}

{% <example img="/images/start-at-the-end-board-template.webp" alt="Una captura de pantalla del tablero digital de Start at the End de la Open Practice Library, con los pasos, consejos y materiales a la izquierda, y áreas para éxito, fracaso, preguntas y suposiciones"> %}
### La plantilla digital

El tablero de la Open Practice Library para sesiones en remoto tiene los pasos y los consejos a la izquierda, y espacio para el éxito, el fracaso, las preguntas y las suposiciones a la derecha. Hay una copia disponible en [Miroverse](https://miro.com/miroverse/start-at-the-end/) {{ <en /> }}. Consulta también los [consejos para sesiones en remoto](/es/blog/facilitation-tips-for-remote-sessions/).
{% </example> %}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de Empezar por el final con tu equipo, clientes o partes interesadas.

- [Sprint](https://www.thesprintbook.com) {{ <en /> }}, el libro de Jake Knapp, John Zeratsky y Braden Kowitz
- [How to apply a design thinking, HCD, UX or any creative process from scratch](https://web.archive.org/web/20261124183404/https://medium.com/digital-experience-design/how-to-apply-a-design-thinking-hcd-ux-or-any-creative-process-from-scratch-b8786efbf812) {{ <en /> }}, sobre el Double Diamond (copia archivada)
- [Why and how visioning works](https://www.zingtrain.com/content/why-and-how-visioning-works) {{ <en /> }} en ZingTrain
- [Plantilla de Start at the End](https://miro.com/miroverse/start-at-the-end/) {{ <en /> }} en Miroverse
- [Backcasting / Pre-mortem](/practice/backcasting-pre-mortem-premortem/) {{ <en /> }}
