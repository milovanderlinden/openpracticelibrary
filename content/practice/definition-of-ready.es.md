---
title: Definición de Listo (Definition of Ready)
template: practice.html
lang: es
date: '2018-08-16T03:38:19+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Un conocimiento compartido de lo que significa que un elemento de trabajo esté listo para empezar a trabajar en él
  authors:
  - mtakane
  - ilaria66
  - milovanderlinden
  contributors:
  - author: mtakane
    date: '2018-08-16'
  - author: ilaria66
    date: '2018-08-16'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - culture
  mobiusTag: foundation
  icon: /images/definition-of-ready-illustration.webp
  jumbotronAlt: Una nota adhesiva amarilla, un elemento del backlog, pasa por un portapapeles con cinco puntos marcados hasta dos personas del equipo que empiezan con él
  participants:
  - Product Owner
  - El equipo
  area: foundation-culture-and-collaboration
  people: 2+
  time: 15 minutos
  perspectives:
  - facilitation-tips-for-remote-sessions
  difficulty: easy
---

## Introducción

Una Definición de Listo (Definition of Ready) es una lista breve de criterios que un elemento de trabajo debe cumplir antes de que el equipo lo incorpore y empiece a trabajar en él. El equipo la crea junto con el Product Owner, la mantiene al día y se compromete a cumplirla.

Responde a una pregunta: ¿sabemos lo suficiente de este elemento para empezar? Un elemento que cumple la definición tiene un objetivo claro, criterios de aceptación, y es lo bastante pequeño para terminarlo. Uno que no la cumple vuelve primero a [refinamiento](/es/practice/backlog-refinement/).

{% <example img="/images/definition-of-ready-flow.webp" alt="Un tablero con tres columnas de notas adhesivas: backlog, en curso y terminado. Entre las dos primeras columnas hay un portapapeles con una flecha azul debajo, la Definición de Listo; entre las dos últimas, un portapapeles con una flecha naranja, la Definición de Terminado" wide={true}> %}
#### Listo al principio, terminado al final

La Definición de Listo protege el inicio del trabajo: lo que necesita un elemento antes de que el equipo lo coja. Su contrapartida, la [Definición de Terminado](/es/practice/definition-of-done/), protege el final: lo que necesita un elemento antes de que el equipo lo dé por acabado. En el dibujo, la flecha azul marca la Definición de Listo y la flecha naranja la Definición de Terminado.
{% </example> %}

## ¿Por qué?

- **Menos sorpresas.** El equipo entiende el elemento cuando lo incorpora, en lugar de descubrir a mitad de camino que el objetivo no está claro.
- **Menos crecimiento del alcance.** Los elementos que están claros al principio cambian menos mientras el equipo trabaja en ellos.
- **Mejores conversaciones.** Los criterios dan al equipo y al Product Owner una lista de comprobación compartida para el [refinamiento del backlog](/es/practice/backlog-refinement/).
- **Un flujo más fluido.** Los elementos no se quedan atascados en curso esperando respuestas que se podrían haber encontrado antes.

## En la práctica

{% <example img="/images/definition-of-ready-invest.webp" alt="Seis tarjetas, una por cada letra de INVEST: un eslabón de cadena para independiente, un bocadillo para negociable, una gema para valioso, una calculadora para estimable, un cuadrado pequeño junto a uno grande discontinuo para pequeño, y un matraz para comprobable" wide={true}> %}
#### Un ejemplo: INVEST

Cada equipo escribe su propia Definición de Listo, pero ayuda ver lo que usan otros equipos. Un equipo de AXA PPP Healthcare usaba esta:

> Las historias de usuario cumplen los criterios [INVEST](https://en.wikipedia.org/wiki/INVEST_(mnemonic)) {{ <en /> }}:
>
> - **Independent**, independientes (de todas las demás)
> - **Negotiable**, negociables (no un contrato concreto de funcionalidades)
> - **Valuable**, valiosas
> - **Estimable**, estimables (con una buena aproximación)
> - **Small**, pequeñas (para que quepan en una iteración)
> - **Testable**, comprobables (en principio, aunque todavía no haya una prueba para ellas)
>
> Y *deben tener criterios de aceptación*.

Bill Wake presentó los criterios INVEST en [INVEST in Good Stories, and SMART Tasks](https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/) {{ <en /> }}.

<p class="practice-credit">INVEST de Bill Wake; dibujo basado en una sketchnote de Jordann Gross</p>
{% </example> %}

{% <stages> %}
{% <stage img="/images/definition-of-ready-brainstorm.webp" label="1 · Lluvia de ideas"> %}
¿Qué necesitamos saber antes de empezar?
{% </stage> %}
{% <stage img="/images/definition-of-ready-agree.webp" label="2 · Acordar"> %}
Comprueba que todo el mundo puede comprometerse.
{% </stage> %}
{% <stage img="/images/definition-of-ready-refine.webp" label="3 · Usarla"> %}
Compara los elementos con ella en el refinamiento.
{% </stage> %}
{% <stage img="/images/definition-of-ready-revisit.webp" label="4 · Revisar"> %}
Mejórala a medida que el equipo aprende.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Reúne al equipo y al Product Owner** durante unos quince minutos.
2. **Pregunta: ¿qué necesitamos saber de un elemento antes de empezar con él?** Todos escriben ideas en notas adhesivas: un objetivo claro, criterios de aceptación, dependencias conocidas, una estimación aproximada, diseños o datos disponibles.
3. **Agrupad y comentad** las notas, y quitad los duplicados. INVEST es un buen punto de partida.
4. **Acordad** una lista breve con la que todos puedan comprometerse. Comprobadlo con una votación romana (todo el mundo muestra a la vez el pulgar hacia arriba, de lado o hacia abajo), una [votación de confianza](/practice/confidence-voting/) {{ <en /> }}, o una nota adhesiva con el nombre de cada persona.
5. **Usadla** en el [refinamiento del backlog](/es/practice/backlog-refinement/) y en la planificación: un elemento que no cumple la definición todavía no se incorpora.
6. **Revisadla** con regularidad, por ejemplo en una [retrospectiva](/es/practice/retrospectives/).
{% </steps> %}

### Consejos

- **Mantenedla ligera.** La Definición de Listo es una ayuda para la conversación, no una barrera. Si se convierte en una larga lista de aprobaciones, el equipo espera en lugar de aprender haciendo.
- **Dejad abierto el cómo.** Un elemento está listo cuando el qué y el porqué están claros. Cómo construirlo es algo que descubre el equipo.
- **Aspirad a no necesitarla.** Bill Wake propone invertir en historias lo bastante buenas como para que una Definición de Listo formal deje de ser necesaria.

### Consejos para el trabajo en remoto

- Es bastante fácil acordar una Definición de Listo y una Definición de Terminado en remoto.
- Una persona puede facilitar y anotarla a partir de las aportaciones de todos, o todos pueden editarla juntos.
- Usad una pizarra virtual, y técnicas como la votación romana o añadir una nota adhesiva con vuestro nombre, para llegar a un consenso. Consulta también los [consejos para facilitar en remoto](/es/blog/facilitation-tips-for-remote-sessions/).

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de la Definición de Listo con tu equipo, clientes o partes interesadas.

- [INVEST in Good Stories, and SMART Tasks](https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/) {{ <en /> }}, de Bill Wake
- [INVEST en Wikipedia](https://en.wikipedia.org/wiki/INVEST_(mnemonic)) {{ <en /> }}
- [Definición de Terminado](/es/practice/definition-of-done/)
- [Refinamiento del backlog](/es/practice/backlog-refinement/)
- [Consejos para facilitar en remoto](/es/blog/facilitation-tips-for-remote-sessions/)
