---
title: Wheel-of-Misfortune
template: practice.html
lang: es
date: '2021-08-03T10:33:49.317000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Un juego que da confianza al personal de ingeniería de guardia mediante caídas simuladas.
  authors:
  - msanecki
  - milovanderlinden
  contributors:
  - author: msanecki
    date: '2021-08-03'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - learn
  - culture
  - methods
  mobiusTag: foundation
  icon: /images/wheel-of-misfortune-illustration.webp
  jumbotronAlt: Una ruleta de premios dibujada con segmentos de colores y un indicador amarillo, una flecha curva que muestra que gira, una campana de alarma roja y una persona al lado
  people: 3 a 12
  time: 1 a 2 horas
  difficulty: easy
  participants:
  - El equipo
  - Un director o directora de juego
  - Una persona voluntaria de guardia
---

## Introducción

La Wheel of Misfortune (rueda del infortunio) es un ejercicio informal, o juego, que da confianza al personal de ingeniería de guardia mediante escenarios de caídas simuladas. Una persona voluntaria gira una rueda, recibe un incidente y explica al grupo cómo lo resolvería.

Con el juego:

- practicas la depuración y la resolución de problemas bajo presión
- te aseguras de que todo el mundo entiende el protocolo de respuesta a incidentes
- fomentas una comunicación eficaz en tu equipo y tu organización
- promueves una cultura sin culpables
- compartes la experiencia de incidentes pasados

Muchas gracias a Pavlos Ratis ([dastergon](https://github.com/dastergon) {{ <en /> }}) por crear y publicar herramientas para el juego, y a Jakub Filipczak ([jfilipcz](https://github.com/jfilipcz) {{ <en /> }}) y Pavlos Ratis por comentar la idea y cómo ampliarla para otros fines.

## ¿Por qué?

El juego es una forma estupenda de formar a personas recién incorporadas, en prácticas y con experiencia para que se conviertan en ingenieras e ingenieros de guardia completos.

También puedes ir más allá de la idea original y usarlo para comprobar lo bien preparado que está tu equipo u organización para cualquier tipo de imprevisto.

Según cómo hagas el ejercicio, es también una oportunidad para comprobar que tu monitorización y tus alertas funcionan como crees.

## En la práctica

En el juego se usan tres términos:

- **Escenario:** un incidente pasado o inventado.
- **Director o directora de juego:** la persona que acoge y coordina la sesión.
- **Voluntario o voluntaria:** la persona de guardia en formación.

{% <stages> %}
{% <stage img="/images/wheel-of-misfortune-spin.webp" label="Girar"> %}
Elige un escenario al azar
{% </stage> %}
{% <stage img="/images/wheel-of-misfortune-investigate.webp" label="Investigar"> %}
Explica cada paso que darías
{% </stage> %}
{% <stage img="/images/wheel-of-misfortune-communicate.webp" label="Comunicar"> %}
Mantén informado al grupo
{% </stage> %}
{% <stage img="/images/wheel-of-misfortune-debrief.webp" label="Repasar"> %}
Comparte lo que todos aprendieron
{% </stage> %}
{% </stages> %}

{% <example img="/images/wheel-of-misfortune-session.webp" alt="Una sesión dibujada: una pantalla grande con un gráfico de barras en el que una barra es roja, una persona voluntaria ante un portátil delante, quien dirige el juego con un bocadillo a la izquierda, y tres miembros del equipo a la derecha"> %}
### La sesión

La persona voluntaria se sienta delante del grupo y trabaja en el incidente. Quien dirige el juego responde a sus preguntas, por ejemplo sobre lo que muestra un panel. El resto del equipo observa, propone otras formas de depurar el problema, y se le puede pedir ayuda por su experiencia.

Puedes usar la [herramienta Wheel of Misfortune](https://dastergon.github.io/wheel-of-misfortune/) {{ <en /> }} de Pavlos Ratis, con sus [instrucciones](https://dastergon.github.io/wheel-of-misfortune/instructions.html) {{ <en /> }}. Tiene una rueda para girar, una lista de acciones ante un incidente (reconocer, mitigar, clasificar, resolver) y un temporizador.
{% </example> %}

### Quien dirige el juego

{% <steps> %}
1. **Elige a una persona voluntaria.** Elige a alguien para ser la persona de guardia principal, delante del grupo.
2. **Ajusta la dificultad.** Equilibra la experiencia de la persona voluntaria con la dificultad del incidente.
3. **Ayuda.** Responde a las preguntas que surgen con cada acción o panel que consulta la persona voluntaria. Implica al resto del equipo y pídele otras formas de depurar el problema. Con el tiempo, algunos miembros del equipo pueden quedar disponibles para ayudar con temas concretos.
4. **Repasa.** Al final, hablad de lo que todos aprendieron.
{% </steps> %}

### La persona voluntaria

{% <steps> %}
1. **Gira la rueda.** Intenta resolver la caída simulada que te toque.
2. **Explica tus acciones.** Cuenta a quien dirige el juego y al grupo lo que harías para encontrar la causa raíz y resolver el incidente, como las consultas que lanzarías o los paneles que revisarías.
3. **Vigila el tiempo.** Es una respuesta a incidentes simulada, no una resolución de problemas rutinaria. En un incidente real podrías incumplir un acuerdo u objetivo de nivel de servicio, así que el tiempo importa.
4. **Implica al grupo.** Mantén a todos informados y haz preguntas a las personas con la experiencia adecuada.
{% </steps> %}

Lo más importante: ¡diviértete!

Para probar tus sistemas de verdad, consulta [Chaos Engineering](/practice/chaos-engineering/) {{ <en /> }}. Para aprender de incidentes reales, consulta el [Postmortem sin culpables](/es/practice/blameless-postmortem/).

## Enlaces que nos encantan

- [Wheel of Misfortune](https://dastergon.github.io/wheel-of-misfortune/) {{ <en /> }}, una herramienta de Pavlos Ratis
- [Accelerating SREs to on-call and beyond](https://sre.google/sre-book/accelerating-sre-on-call/) {{ <en /> }}, con un ejemplo del ejercicio, en el libro Site Reliability Engineering de Google
