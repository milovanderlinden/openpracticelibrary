---
title: Mapa de impacto (Impact Mapping)
template: practice.html
lang: es
date: '2017-09-06T05:00:00+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Una técnica de planificación estratégica, gráfica y participativa
  authors:
  - sherl0cks
  - mtakane
  - rdebeasi
  - valyonchev
  - milovanderlinden
  contributors:
  - author: sherl0cks
    date: '2017-09-06'
  - author: mtakane
    date: '2017-09-06'
  - author: rdebeasi
    date: '2017-09-06'
  - author: valyonchev
    date: '2017-09-06'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - value
  mobiusTag: discovery
  icon: /images/impact-mapping-illustration.webp
  jumbotronAlt: Un mapa de impacto dibujado sobre un tablero. Una diana roja a la izquierda se ramifica en tres personas, cada persona se ramifica en flechas verdes para los impactos, y cada flecha se ramifica en paquetes naranjas para los entregables
  participants:
  - Facilitador o facilitadora
  - Product owner
  - Patrocinadores del proyecto, técnicos y de negocio
  - Arquitectos
  area: discovery-loop-why
  people: 2+
  time: Unas 4 horas, en sesiones de 60 a 90 minutos, más la preparación
  perspectives:
  - domain-driven-design
  - facilitation-tips-for-remote-sessions
  difficulty: moderate
---

## Introducción

El mapa de impacto es una técnica gráfica y participativa de planificación estratégica. Gojko Adzic la presentó en 2012. Construye un mapa mental que responde a cuatro preguntas: por qué, quién, cómo y qué.

{% <example img="/images/impact-mapping-map.webp" alt="Un mapa de impacto dibujado. Una diana roja a la izquierda se ramifica en tres personas. Cada persona se ramifica en una o dos flechas verdes, y cada flecha se ramifica en uno o más paquetes naranjas"> %}
#### Cuatro niveles

- **Objetivo: ¿por qué?** ¿Por qué hacemos esto? (la diana)
- **Actores: ¿quién?** ¿Quién puede ayudarnos a alcanzar el objetivo, o ponerse en el camino? (las personas)
- **Impactos: ¿cómo?** ¿Cómo debería cambiar el comportamiento de los actores? (las flechas)
- **Entregables: ¿qué?** ¿Qué podemos construir o hacer para apoyar esos impactos? (los paquetes)
{% </example> %}

Al final de una sesión de mapa de impacto tienes:

- una comprensión compartida del objetivo o del planteamiento del problema;
- una lista de cambios en el comportamiento de las personas que deben ocurrir (o no deben ocurrir) para que el esfuerzo tenga éxito: estos son los *impactos* que dan nombre a la técnica;
- opcionalmente, una lista de entregables que podrían lograr esos impactos;
- alguna forma de priorización de los entregables y los impactos;
- un mapa físico o digital con todo esto.

## ¿Por qué?

- **Valor, no funcionalidades.** La mayor parte de la planificación hace malabares con una "lista de la compra de funcionalidades", como la llama Gojko. Las funcionalidades se entregan, pero a menudo no se alcanza el objetivo de negocio. El mapa de impacto pone el foco en entregar valor.
- **El diseño centrado en las personas, hecho sencillo.** Es una forma ligera de poner en práctica el design thinking.
- **Fácil de empezar.** Es un mapa mental gráfico, así que es fácil empezar tanto para participantes como para facilitadores.
- **Adaptable.** El núcleo es tan sencillo que la técnica tiene infinitas variantes. El libro de Gojko describe un taller de planificación estratégica a nivel de dirección de unas cuatro semanas. También puedes hacerlo en una sesión de 4 a 6 horas con los patrocinadores del proyecto al principio del desarrollo del producto.
- **Una conversación sobre estrategia.** La dirección y los equipos autónomos pueden hablar de las prioridades estratégicas y de cómo se traducen en el trabajo del equipo. El foco en los impactos para los actores clave se traduce bien en resultados.
- **Liderazgo por intención.** La dirección expresa la intención, y los equipos encuentran el camino (ver [David Marquet](https://www.davidmarquet.com/) {{ <en /> }}).

## En la práctica

{% <stages count={5}> %}
{% <stage img="/images/impact-mapping-goal.webp" label="1. Objetivo"> %}
¿Por qué hacemos esto?
{% </stage> %}
{% <stage img="/images/impact-mapping-actors.webp" label="2. Actores"> %}
¿Quién puede ayudarnos u obstaculizarnos?
{% </stage> %}
{% <stage img="/images/impact-mapping-impacts.webp" label="3. Impactos"> %}
¿Cómo debería cambiar su comportamiento?
{% </stage> %}
{% <stage img="/images/impact-mapping-deliverables.webp" label="4. Entregables"> %}
¿Qué podemos hacer para apoyarlo?
{% </stage> %}
{% <stage img="/images/impact-mapping-prioritise.webp" label="5. Priorizar"> %}
Encuentra el camino más corto.
{% </stage> %}
{% </stages> %}

### Prepara

Dedica de 2 a 4 horas *antes* de la sesión a establecer el objetivo o el planteamiento del problema. Es importante, ¡o tu sesión se irá por las ramas! Opcionalmente, dedica otras 2 horas a esbozar el mapa con lo que sabes, para presentar el tema a los participantes.

Invita a un facilitador o facilitadora, al product owner, a los patrocinadores del proyecto (técnicos y de negocio) y a arquitectos. Facilitar tiene una dificultad moderada; participar es fácil.

### Haz la sesión

La variante corta dura unas 4 horas, sin contar las pausas. Divídela en sesiones de 60 a 90 minutos; pueden ser en días distintos. Para el formato a nivel de dirección, consulta el libro de Impact Mapping en Enlaces que nos encantan.

Trabaja de izquierda a derecha: acordad el objetivo, luego enumerad los actores, los impactos para cada actor y los entregables para cada impacto.

{% <example img="/images/impact-mapping-shortest-path.webp" alt="El mismo mapa de impacto, con un camino resaltado en verde: de la diana a la primera persona, a un impacto y a un paquete. Todas las demás ramas están atenuadas"> %}
#### Encuentra el camino más corto

No implementes todo el mapa. Prioriza los impactos y los entregables, y busca el camino más corto hacia tu objetivo (el camino verde). El resto del mapa muestra las opciones a las que puedes volver.
{% </example> %}

{% <example img="/images/impact-mapping-questions.webp" alt="Una foto de un rotafolio dibujado a mano titulado Impact Mapping, atribuido a Adzic. Muestra un mapa de por qué a quién a cómo a qué, con las preguntas: por qué hacemos esto, quién puede ayudarnos u obstaculizarnos, cómo cambiará su comportamiento y qué hará el producto para apoyar los impactos deseados. Un bocadillo dice: no implementes todo el mapa, encuentra el camino más corto hacia tu objetivo"> %}
#### Las preguntas en un rotafolio

Un rotafolio con las cuatro preguntas ayuda a los participantes durante la sesión.
{% </example> %}

### Materiales

- **En remoto:** una herramienta para visuales tipo mapa mental, como [Miro](https://www.miro.com) {{ <en /> }}, [Mural](https://www.mural.co) {{ <en /> }} o [Coggle](https://coggle.it) {{ <en /> }}.
- **En la sala:** una pizarra grande, rotuladores de pizarra, notas adhesivas y rotuladores para las notas.

El mapa de impacto suele encajar en el área del Por qué del bucle de Descubrimiento.

### Consejos para sesiones en remoto

Facilitar en remoto no es muy distinto de facilitar en la sala, pero el product owner debe preparar el borrador del objetivo con aún más claridad.

- Con partes interesadas y un equipo multifuncional, puede ser difícil reunirlo todo en una sesión. Plantéate hacer la práctica 2 o 3 veces, con tiempo entre medias para que la gente revise el mapa y complete lo que falta.
- Si el facilitador o facilitadora es la única persona que actualiza el mapa, se convierte en un punto único de fallo.
- Probablemente necesitarás más tiempo que en la sala.
- Asegúrate de que todo el mundo sabe mover varias notas adhesivas a la vez en un mapa grande.

Consulta también [Consejos para facilitar sesiones en remoto](/es/blog/facilitation-tips-for-remote-sessions/).

### Prácticas relacionadas

[Start At The End](/es/practice/start-at-the-end/) lleva a resultados parecidos. Comparado con Start At The End, el mapa de impacto da una comprensión más profunda del dominio, pero es más difícil de facilitar. En general, el mapa de impacto encaja mejor cuando construyes productos o servicios, y Start At The End encaja mejor para el cambio organizativo u otros esfuerzos poco definidos. Usa preguntas [¿Cómo podríamos…?](/es/practice/hmw/) para buscar entregables.

{{ <youtube id="pmSS69Dh71Q" title="Impact Mapping for Graphical Strategic Mapping" lang="es" /> }}

{{ <youtube id="N8fxzeZh4Kc" title="Product development with enterprise DevOps teams" lang="es" /> }}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica del Mapa de impacto con tu equipo, clientes o partes interesadas.

- [Impact Mapping](https://www.impactmapping.org/) {{ <en /> }}, el sitio web
- [Impact Mapping](https://www.impactmapping.org/book.html) {{ <en /> }}, el libro de Gojko Adzic
- [Facilitation games](https://github.com/impactmapping/open-impact-mapping-workshop/tree/master/facilitation-games) {{ <en /> }} del taller abierto de Impact Mapping
- [Using Impact Mapping to foster innovation](https://opensource.com/open-organization/17/6/experiment-impact-mapping) {{ <en /> }} en Opensource.com
- [How to apply a design thinking, HCD, UX or any creative process from scratch](https://medium.com/digital-experience-design/how-to-apply-a-design-thinking-hcd-ux-or-any-creative-process-from-scratch-b8786efbf812) {{ <en /> }}, sobre el modelo de diseño Double Diamond
- [Consejos para facilitar sesiones en remoto](/es/blog/facilitation-tips-for-remote-sessions/)
