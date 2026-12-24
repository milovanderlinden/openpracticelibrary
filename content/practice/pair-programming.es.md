---
title: Programación en pareja (Pair Programming)
template: practice.html
lang: es
date: '2019-05-09T21:15:43.697000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Más conocimiento compartido y más comunicación entre los miembros del equipo
  authors:
  - syvanen
  - trncb
  - mabulgu
  - hsavolai
  - mvmaestri
  - ilaria66
  - jonathanjohnston
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2019-05-09'
  - author: trncb
    date: '2019-05-09'
  - author: mabulgu
    date: '2019-05-09'
  - author: hsavolai
    date: '2019-05-09'
  - author: mvmaestri
    date: '2019-05-09'
  - author: ilaria66
    date: '2019-05-09'
  - author: jonathanjohnston
    date: '2019-05-09'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - methods
  - culture
  - delivery
  mobiusTag: foundation
  icon: /images/pair-programming-illustration.webp
  jumbotronAlt: Dos personas dibujadas en una mesa con una pantalla que muestra llaves de código; la persona de la izquierda tiene el teclado, junto a la persona de la derecha hay una brújula, y una flecha sobre la pantalla muestra que se intercambian
  people: '2'
  time: De una hora a un día entero, con pausas
  participants:
  - Dos miembros del equipo
  area: foundation-culture-and-collaboration
  perspectives: []
  difficulty: easy
---

## Introducción

En la programación en pareja, dos miembros del equipo trabajan juntos en una tarea en un solo puesto de trabajo: una pantalla, un teclado y un ratón. Una persona teclea, la otra piensa por adelantado y revisa, y se intercambian los papeles a menudo.

## ¿Por qué?

- **Compartir conocimiento:** lo que sabe una persona, la otra lo aprende sobre la marcha, así que el conocimiento no se queda en una sola persona.
- **Más calidad:** el trabajo se revisa y se mejora mientras se hace.
- **Confianza:** trabajar tan de cerca crea confianza entre los miembros del equipo.
- **Un flujo más rápido:** no hay que esperar una revisión después. La revisión ocurre mientras se escribe el código, así que el trabajo se termina antes.

{% <example img="/images/pair-programming-async-vs-pair.webp" alt="Dos líneas de tiempo dibujadas. Arriba, dos personas con una barra larga cada una: pequeños trozos de trabajo van y vienen entre ellas con líneas discontinuas, con largas esperas entre medias, y una larga flecha doble debajo. Abajo, un grupo trabaja en una barra sin interrupciones, con una flecha doble corta y una marca verde" wide={true}> %}
#### Esperar revisiones, o trabajar en pareja

Arriba, una persona escribe código y pide a la otra una revisión. Cada pregunta y cada cambio van y vienen, con esperas entre medias, así que el trabajo tarda mucho en terminarse. Abajo, la pareja revisa mientras trabaja, y termina mucho antes.
{% </example> %}

## En la práctica

{% <example img="/images/pair-programming-driver-navigator.webp" alt="Dos personas dibujadas en una mesa con una pantalla. Sobre la persona de la izquierda, que tiene el teclado, un bocadillo con llaves de código; sobre la persona de la derecha, un bocadillo con una brújula, una bandera y una ruta punteada"> %}
#### Conductor y navegante

- **El conductor** (izquierda) tiene el teclado y el ratón, y se centra en el trabajo inmediato: escribir el código.
- **El navegante** (derecha) se centra en el panorama general: revisa el código mientras se escribe, tiene presente el objetivo y se asegura de que la tarea actual avanza hacia él.
{% </example> %}

{% <stages count={5}> %}
{% <stage img="/images/pair-programming-task.webp" label="Elegir una tarea"> %}
De una en una.
{% </stage> %}
{% <stage img="/images/pair-programming-roles.webp" label="Repartir papeles"> %}
Conductor y navegante.
{% </stage> %}
{% <stage img="/images/pair-programming-review.webp" label="Revisar"> %}
Sobre la marcha.
{% </stage> %}
{% <stage img="/images/pair-programming-switch.webp" label="Intercambiar"> %}
Cada 15 minutos más o menos.
{% </stage> %}
{% <stage img="/images/pair-programming-integrate.webp" label="Integrar"> %}
En pequeño, a menudo.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Elegid una tarea** juntos, y acordad cómo es estar terminado.
2. **Repartid los papeles.** Una persona conduce, al teclado; la otra navega.
3. **Revisad sobre la marcha.** El navegante revisa el trabajo mientras se hace, hace preguntas y no pierde de vista el objetivo.
4. **Intercambiad los papeles a menudo**, por ejemplo cada 15 minutos, para que ambas personas vivan los dos lados del trabajo.
5. **Integrad a menudo.** Haced commit e integrad cambios pequeños; la revisión ya se ha hecho.
{% </steps> %}

### Lo que no es trabajar en pareja

Trabajar en pareja consiste en hacer la tarea juntos, de igual a igual. No es que una persona enseñe el dominio, haga de mentora, muestre su código, pida confirmación o busque errores en código terminado. Para eso encajan mejor otras prácticas, como [Mentorship](/practice/mentorship/) {{ <en /> }} o una [Code Review](/practice/code-review/) {{ <en /> }}.

### Trabajar en pareja en remoto

- **Compartid las mismas herramientas,** para código, documentos y una pizarra, para que intercambiarse sea fácil.
- **Mantened las cámaras encendidas,** y usad una videollamada continua, para que se sienta como estar en la misma sala. Las salas para grupos pequeños funcionan bien con varias parejas.
- **Una pantalla compartida:** quien conduce comparte su pantalla, para que quede claro dónde está el foco.
- **Rotad a menudo:** las rotaciones cortas mantienen implicadas a las dos personas.
- **El silencio está bien:** no hace falta hablar todo el rato. Los momentos de pensar y trabajar en silencio son normales.

Con más de dos personas, consulta [Programación en grupo (Mob Programming)](/es/practice/mob-programming/).

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de la Programación en pareja con tu equipo, clientes o partes interesadas.

- [Pair programming](https://en.wikipedia.org/wiki/Pair_programming) {{ <en /> }} en Wikipedia
- [The last unicorn developer: pairing and mobbing](https://medium.com/@springdo/the-last-unicorn-developer-pairing-and-mobbing-c2caaa29b54) {{ <en /> }} en Medium
- [The unwritten manual for pair programming](https://speakerdeck.com/lemiorhan/unwritten-manual-for-pair-programming) {{ <en /> }} en Speaker Deck
- [El blog de Dragan Stepanovic](https://draganstepanovic.com/) {{ <en /> }}, sobre trabajar en pareja, en grupo y las revisiones de código asíncronas
- [Programación en grupo (Mob Programming)](/es/practice/mob-programming/)
