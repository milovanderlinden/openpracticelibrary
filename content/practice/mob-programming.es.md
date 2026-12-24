---
title: Programación en grupo (Mob Programming)
template: practice.html
lang: es
date: '2018-08-31T11:28:28.928000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Como la programación en pareja, pero con todo el equipo.
  authors:
  - sammarland-rh
  - syvanen
  - jonathanjohnston
  - ilaria66
  - mvmaestri
  - milovanderlinden
  contributors:
  - author: sammarland-rh
    date: '2018-08-31'
  - author: syvanen
    date: '2018-08-31'
  - author: jonathanjohnston
    date: '2018-08-31'
  - author: ilaria66
    date: '2018-08-31'
  - author: mvmaestri
    date: '2018-08-31'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - culture
  - delivery
  - learn
  mobiusTag: foundation
  icon: /images/mob-programming-illustration.webp
  jumbotronAlt: Un equipo dibujado reunido alrededor de una gran pantalla con código; una persona está sentada al teclado y las demás hablan en bocadillos
  participants:
  - Equipo de desarrollo
  area: foundation-culture-and-collaboration
  people: 3+
  time: Variable
  perspectives:
  - facilitation-tips-for-remote-sessions
  difficulty: easy
---

## Introducción

En la programación en grupo (mob programming), todo el equipo se reúne para construir una funcionalidad, al mismo tiempo y en un solo ordenador.

También puedes usarla como **aprendizaje en grupo** (mob learning), cuando quieres compartir rápidamente información nueva que todo el equipo necesita.

{% <example img="/images/mob-programming-team.webp" alt="Una foto de cuatro desarrolladores alrededor de una mesa con dos monitores grandes llenos de código y un portátil; uno señala la pantalla mientras otro teclea"> %}
#### Todo el equipo, una pantalla

Todo el mundo mira el mismo código, y el equipo comenta el trabajo en conjunto.
{% </example> %}

## ¿Por qué?

- **Comprensión compartida.** Todo el equipo entiende cómo se construye una funcionalidad o cómo se resuelve un problema.
- **Incorporación rápida.** Es una forma rápida de poner al día a las nuevas personas del equipo.
- **Compartir conocimiento.** La información nueva llega a todo el mundo a la vez.

## En la práctica

{% <stages> %}
{% <stage img="/images/mob-programming-screen.webp" label="Una pantalla"> %}
Todo el mundo puede verla.
{% </stage> %}
{% <stage img="/images/mob-programming-driver.webp" label="Conductor"> %}
Al teclado.
{% </stage> %}
{% <stage img="/images/mob-programming-navigators.webp" label="Navegantes"> %}
Lo comentan en voz alta.
{% </stage> %}
{% <stage img="/images/mob-programming-rotate.webp" label="Rotar"> %}
Turnos cortos.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Prepara una pantalla.** La forma más fácil de trabajar en grupo es un portátil conectado a una pantalla grande o un proyector que todo el equipo pueda ver.
2. **Elige un conductor.** La persona al teclado y al ratón es el **conductor** (driver). Las demás son **navegantes** (navigators).
3. **Construidlo juntos.** El equipo implementa la funcionalidad comentando el desarrollo en conjunto; el conductor teclea.
4. **Rotad.** Cuando estéis implementando, rotad el papel de conductor con regularidad. Las rotaciones cortas mantienen a todo el mundo concentrado y todas las opiniones en juego. Para compartir conocimiento, rotar no es necesario.
{% </steps> %}

{% <example img="/images/mob-programming-roles.webp" alt="Un equipo dibujado alrededor de una pantalla grande con código: un conductor naranja al teclado en el centro, cuatro navegantes alrededor con bocadillos, una flecha verde que recorre la fila y un cronómetro naranja"> %}
#### Conductor y navegantes

El conductor (naranja) teclea; los navegantes deciden juntos qué teclear. Cuando se acaba el cronómetro, el teclado pasa a la siguiente persona.

Está bien tener momentos de silencio en los que la gente piensa y trabaja. Nadie tiene que hablar todo el rato.
{% </example> %}

### Programación en grupo en remoto

{% <example img="/images/mob-programming-remote.webp" alt="Una videollamada dibujada: una gran pantalla compartida con código en la parte superior, y seis recuadros de vídeo de miembros del equipo debajo, cada uno con una luz de cámara verde"> %}
#### Consejos para trabajar en grupo en remoto

- **Mantened las cámaras encendidas,** y mantened una videollamada continua y abierta, como si estuvierais en la misma sala. Las herramientas de vídeo con salas para grupos pequeños permiten trabajar en pareja y en grupo en paralelo.
- **Una pantalla compartida.** Una persona facilitadora comparte la pantalla principal, para que todo el mundo vea dónde está el foco. Las herramientas que muestran dónde está cada persona en la página ayudan a mantener al equipo en el mismo tema.
- **Rotad quién dirige** las sesiones. Así el equipo se mantiene implicado, se reduce el comportamiento pasivo y nadie se agota.
- **Usad las mismas herramientas** para documentos y pizarras, para que todo el mundo pueda unirse fácilmente.
{% </example> %}

### Trabajo en grupo sobre documentos

Trabajar en pareja y en grupo también sirve para documentos, no solo para código.

- **Divergir, luego converger.** Al principio, deja que el equipo añada todas las ideas a un documento vacío. Después acordad la estructura y repartid el trabajo.
- **Todo el mundo teclea.** En un grupo de documentación todo el mundo puede escribir en el documento a la vez, a diferencia de un grupo de programación con una sola persona al teclado.
- **Anotad quién hace qué.** Al repartir el trabajo, anotad quién se encarga de cada parte. Así también es más fácil seguir el estado.

{{ <youtube id="jhImlR4_Vto" title="Taming the Mob: An Intro to Mob Programming" lang="es" /> }}

{{ <youtube id="SHOVVnRB4h0" title="Mob Programming: A Whole Team Approach • Woody Zuill • GOTO 2017" lang="es" /> }}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de la Programación en grupo con tu equipo, clientes o partes interesadas.

- [Mob programming](https://en.wikipedia.org/wiki/Mob_programming) {{ <en /> }} en Wikipedia
- [The last unicorn developer: pairing and mobbing](https://medium.com/@springdo/the-last-unicorn-developer-pairing-and-mobbing-c2caaa29b54) {{ <en /> }} de Dónal Spring
- [Mob programming](https://web.archive.org/web/20200808054118/https://blog.marland.io/mob-programming/) {{ <en /> }} de Sam Marland (copia archivada)
- [Consejos para facilitar en remoto](/es/blog/facilitation-tips-for-remote-sessions/)
- [Programación en pareja (Pair Programming)](/es/practice/pair-programming/)
