---
title: Matriz de priorización impacto y esfuerzo
template: practice.html
lang: es
date: '2018-11-08T12:44:41.212000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Priorización de experimentos
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-11-08'
  - author: milovanderlinden
    date: '2026-12-25'
  tags: []
  mobiusTag: options
  icon: /images/impact-effort-prioritization-matrix-illustration.webp
  participants:
  - Product owner o product manager
  - Diseñadores y diseñadoras UX
  - Miembros del equipo
  - Partes interesadas, e incluso clientes reales
  area: options
  people: 2+
  time: 30 a 60 minutos
  perspectives:
  - product-ownership
  difficulty: easy
  jumbotronAlt: Una matriz de dos por dos dibujada con ejes. Arriba a la izquierda verde con una cara sonriente, rodeado de verde. Arriba a la derecha amarillo y abajo a la izquierda azul, cada uno con una cara neutra. Abajo a la derecha rojo con una cara triste
---
## Introducción

La matriz de priorización impacto y esfuerzo ayuda a un equipo a decidir en qué ideas trabajar primero, como ideas de funcionalidades, de rendimiento o de crecimiento. Es una matriz de dos por dos: el eje vertical muestra el impacto de una idea, el horizontal el esfuerzo que requiere. Una variante usa esfuerzo más coste, o complejidad, en el eje horizontal.

{% <panel page> %}
#### Cuatro cuadrantes

- **Enfoque** (impacto alto, esfuerzo bajo, la cara sonriente): las mejores ideas. Empieza aquí.
- **Investigar** (impacto alto, esfuerzo alto): prometedoras, pero investígalas antes de comprometerte.
- **Seguimiento** (impacto bajo, esfuerzo bajo): fáciles, pero no marcarán mucha diferencia. Hazlas más adelante, si acaso.
- **Ni hablar** (impacto bajo, esfuerzo alto, la cara triste): malas ideas. Evítalas.
{% </panel> %}

## ¿Por qué?

Desarrollar nuevos productos va de la mano de generar ideas e hipótesis, y de probarlas. Casi nunca es posible probar todas las ideas e hipótesis que se te ocurren, así que hay que filtrar y priorizar.

- **Sencilla y visual.** La matriz es fácil de entender, y todo el equipo puede participar abiertamente en elegir las ideas en las que trabajar primero.
- **Abre el desarrollo de producto** a todo el equipo, no solo al product owner.
- **Apoya al product owner** a priorizar, construir la hoja de ruta y el backlog, y explicar las prioridades a las partes interesadas.
- **Muestra hacia dónde pivotar** cuando una idea resulta menos valiosa de lo esperado.

## En la práctica

{% <example img="/images/impact-effort-prioritization-matrix-flow.webp" alt="Seis notas adhesivas, una flecha naranja hacia una matriz de dos por dos con notas repartidas y el cuadrante de arriba a la izquierda rodeado de verde, y otra flecha naranja hacia un backlog con elementos verdes, amarillos, azules y grises"> %}
#### De las ideas al backlog

1. **Recoge ideas e hipótesis.** Vienen de prácticas como la [Tormenta de eventos](/es/practice/event-storming/), el [Mapa de impacto](/es/practice/impact-mapping/), las preguntas [¿Cómo podríamos...?](/es/practice/hmw/), la investigación de usuarios y el [Mapa de empatía](/es/practice/empathy-mapping/).
2. **Coloca cada idea en la matriz.** Como equipo, conversad sobre su impacto y su esfuerzo, y ponedla donde corresponde.
3. **Prioriza.** Empieza por el cuadrante de enfoque, y decide qué investigar.
4. **Añade el trabajo elegido al backlog.**
{% </example> %}

Antes de que las ideas e hipótesis se conviertan en elementos del backlog del producto, normalmente necesitan algo de investigación, análisis y elaboración. Todo equipo tiene un tiempo y una atención limitados, así que prioriza primero.

Una vez priorizada, una idea puede llevar a:

- nuevas historias de usuario;
- una funcionalidad nueva completa, dividida en historias;
- investigación de usuarios;
- un experimento, mira el [Diseño de experimentos](/es/practice/design-of-experiments/);
- un spike: una investigación corta y acotada en el tiempo.

{% <example img="/images/impact-effort.webp" alt="Una foto de una matriz de impacto y esfuerzo dibujada a mano en una pizarra, con contornos de notas adhesivas en cada cuadrante y caras: una cara sonriente en enfoque (impacto alto, esfuerzo bajo), caras neutras en investigar y seguimiento, y una cara triste en ni hablar (impacto bajo, esfuerzo alto)"> %}
#### En una pizarra

Basta con un boceto rápido en una pizarra.
{% </example> %}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de la matriz de priorización impacto y esfuerzo con tu equipo, clientes o partes interesadas.

- [Impact & Effort Matrix](https://gamestorming.com/impact-effort-matrix-2/) {{ <en /> }} en Gamestorming
- [Matriz de priorización How-Now-Wow](/es/practice/how-now-wow-prioritization-matrix/)
