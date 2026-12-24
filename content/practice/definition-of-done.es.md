---
title: Definición de Terminado (Definition of Done)
template: practice.html
lang: es
date: '2018-08-29T20:14:43.236000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Un conocimiento y una comprensión compartidos de lo que significa que el equipo haya terminado un elemento de trabajo
  authors:
  - tdbeattie
  - mtakane
  - mvmaestri
  - milovanderlinden
  contributors:
  - author: tdbeattie
    date: '2018-08-29'
  - author: mtakane
    date: '2018-08-29'
  - author: mvmaestri
    date: '2018-08-29'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - culture
  mobiusTag: foundation
  icon: /images/definition-of-done-illustration.webp
  jumbotronAlt: Una nota adhesiva naranja, un elemento de trabajo, pasa por un portapapeles con cinco puntos marcados y sale verde, con una gran marca de verificación verde
  participants:
  - El equipo
  area: foundation-culture-and-collaboration
  people: 2+
  time: 15 minutos
  perspectives:
  - facilitation-tips-for-remote-sessions
  difficulty: easy
---

## Introducción

Una Definición de Terminado (Definition of Done) es una lista breve de criterios que todo elemento de trabajo debe cumplir antes de que alguien del equipo lo dé por completo. El equipo la crea en conjunto, la mantiene al día, se compromete a cumplirla y la comparte con las personas de su entorno.

También es el lugar para el trabajo que hay que hacer en todos y cada uno de los elementos, tanto funcional como no funcional: revisiones, pruebas, documentación, controles de seguridad. En lugar de acordarlo de nuevo para cada elemento, el equipo lo acuerda una sola vez.

{% <example img="/images/DoD.webp" alt="Foto: una hoja de rotafolio escrita a mano en una pared de cristal, titulada Definition of Done con una casilla marcada. Enumera: 1, revisado por pares; 2, aprobado por el PM; 3, cobertura de código de las rutas críticas; 4, pasa los controles de calidad del pipeline; 5, se puede desplegar en OCP; 6, se ha escrito la documentación de ejecución; 7, cumple los criterios de aceptación"> %}
#### Un ejemplo

La Definición de Terminado de un equipo en un rotafolio:

1. Ha sido revisado por pares
2. Ha sido aprobado por el PM
3. Cobertura de código de las rutas críticas
4. Pasa los controles de calidad del pipeline
5. Se puede desplegar en OCP (OpenShift Container Platform)
6. Se ha escrito la documentación de ejecución
7. Cumple los criterios de aceptación
{% </example> %}

## ¿Por qué?

- **Expectativas compartidas.** Alinea al equipo y a sus partes interesadas sobre lo que incluye "terminado", por ejemplo el trabajo de calidad, aseguramiento y documentación durante la entrega.
- **Calidad integrada.** El trabajo de calidad se hace en cada incremento, en lugar de dejarlo para el final.
- **Sin trabajo oculto.** Desaparece el "terminado, pero falta probarlo". Terminado significa terminado.
- **Progreso honesto.** Solo cuentan como acabados los elementos que cumplen la definición, así que los planes y los gráficos muestran dónde está realmente el equipo.

{% <example img="/images/definition-of-done-vs-acceptance-criteria.webp" alt="Tres elementos de trabajo en notas adhesivas, cada uno con su propio número de criterios de aceptación mostrados como puntos, llevan todos a un portapapeles con cinco criterios marcados, la Definición de Terminado. Una flecha sigue hacia una gran marca de verificación verde" wide={true}> %}
#### No es lo mismo que los criterios de aceptación

Los criterios de aceptación describen lo que debe hacer un elemento concreto, y son distintos para cada elemento. La Definición de Terminado se aplica a todos los elementos por igual. Una regla habitual de la Definición de Terminado es que se cumplen los criterios de aceptación del elemento. Por ejemplo, *buscar libros*, *reservar un libro* y *pagar una multa* tienen cada uno sus propios criterios de aceptación, pero los tres deben ser revisados por pares, pasar las pruebas del pipeline, poder desplegarse, tener la documentación actualizada y cumplir sus criterios de aceptación.

Su contrapartida al inicio del trabajo es la [Definición de Listo](/es/practice/definition-of-ready/): lo que necesita un elemento antes de que el equipo empiece con él.
{% </example> %}

## En la práctica

{% <stages> %}
{% <stage img="/images/definition-of-done-brainstorm.webp" label="1 · Lluvia de ideas"> %}
¿Qué debe cumplirse en todo elemento terminado?
{% </stage> %}
{% <stage img="/images/definition-of-done-agree.webp" label="2 · Acordar"> %}
Comprueba que todo el mundo puede comprometerse.
{% </stage> %}
{% <stage img="/images/definition-of-done-visible.webp" label="3 · Hacerla visible"> %}
Ponla junto al tablero del equipo.
{% </stage> %}
{% <stage img="/images/definition-of-done-revisit.webp" label="4 · Revisar"> %}
Mejórala a medida que el equipo aprende.
{% </stage> %}
{% </stages> %}

{% <example img="/images/definition-of-done-create.webp" alt="Una hoja con seis notas adhesivas de colores, los criterios. Cuatro personas la rodean; tres muestran el pulgar hacia arriba, una hacia abajo" wide={true}> %}
#### Creadla juntos

Todo el equipo escribe los criterios en notas adhesivas, los agrupa y acuerda una lista breve. Criterios típicos: revisado por pares, las pruebas pasan, desplegable, documentación actualizada, accesible, análisis de seguridad hecho. Una votación rápida, como la votación romana, muestra si todo el mundo puede comprometerse. Un pulgar hacia abajo es un buen momento para hablar, no un veto que ignorar.
{% </example> %}

{% <steps> %}
1. **Reúne a todo el equipo,** con el Product Owner, durante unos quince minutos.
2. **Pregunta: ¿qué debe cumplirse en cada elemento antes de darlo por terminado?** Todos escriben ideas en notas adhesivas: revisiones, pruebas, documentación, despliegue, seguridad, accesibilidad.
3. **Agrupad y comentad** las notas, y quitad los duplicados.
4. **Acordad** una lista breve con la que todos puedan comprometerse. Comprobadlo con una votación romana (todo el mundo muestra a la vez el pulgar hacia arriba, de lado o hacia abajo), una [votación de confianza](/practice/confidence-voting/) {{ <en /> }}, o una nota adhesiva con el nombre de cada persona.
5. **Hacedla visible.** Colgadla junto al tablero del equipo, o fijadla en vuestras herramientas digitales, y compartidla con las partes interesadas.
6. **Usadla** cada vez que alguien quiera mover un elemento a Terminado.
7. **Revisadla** con regularidad, por ejemplo en una [retrospectiva](/es/practice/retrospectives/). A medida que el equipo mejora, la definición puede volverse más exigente.
{% </steps> %}

### Consejos

- **Empezad con poco.** Unos pocos criterios que el equipo cumple de verdad valen más que una lista larga que ignora.
- **Haced que los criterios se puedan comprobar.** "Las pruebas pasan en el pipeline" es claro; "buena calidad" no lo es.
- **Seguid el estándar de vuestra organización.** Si vuestra organización tiene una Definición de Terminado, la de vuestro equipo la incluye como mínimo, como describe la [Guía de Scrum](https://scrumguides.org/scrum-guide.html#commitment-definition-of-done) {{ <en /> }}.

### Consejos para el trabajo en remoto

- Es bastante fácil acordar una Definición de Listo y una Definición de Terminado en remoto.
- Una persona puede facilitar y anotarla a partir de las aportaciones de todos, o todos pueden editarla juntos.
- Usad una pizarra virtual, y técnicas como la votación romana o añadir una nota adhesiva con vuestro nombre, para llegar a un consenso. Consulta también los [consejos para facilitar en remoto](/es/blog/facilitation-tips-for-remote-sessions/).

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de la Definición de Terminado con tu equipo, clientes o partes interesadas.

- [La Definición de Terminado en la Guía de Scrum](https://scrumguides.org/scrum-guide.html#commitment-definition-of-done) {{ <en /> }}
- [Scrum Inc 5 minute course](https://www.scruminc.com/definition-of-done/) {{ <en /> }}
- [Walking through the Definition of Done](https://www.scrum.org/resources/blog/walking-through-definition-done) {{ <en /> }}
- [How to create your team's Definition Of Done](https://agilelearninglabs.com/2018/02/how-to-create-your-teams-definition-of-done/) {{ <en /> }}
- [Definición de Listo](/es/practice/definition-of-ready/)
- [Consejos para facilitar en remoto](/es/blog/facilitation-tips-for-remote-sessions/)
