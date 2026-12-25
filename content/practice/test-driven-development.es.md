---
title: Desarrollo guiado por pruebas (Test Driven Development)
template: practice.html
lang: es
date: '2018-09-10T11:36:21.873000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Mejorar tu software en ciclos de desarrollo cortos.
  authors:
  - syvanen
  - zenigata
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2018-09-10'
  - author: zenigata
    date: '2018-09-10'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - methods
  - foundation
  - delivery
  mobiusTag: foundation
  icon: /images/test-driven-development-illustration.webp
  jumbotronAlt: Una pantalla con un símbolo de código dentro de un ciclo de tres flechas que conectan un círculo rojo con una cruz, un círculo verde con una marca y un círculo azul con una llave inglesa
  people: 1+
  time: Minutos por ciclo, de forma continua
  difficulty: moderate
  participants:
  - Desarrolladores
  area: foundation-technical
---
## Introducción

El desarrollo guiado por pruebas (Test Driven Development, TDD) es una forma de desarrollar software repitiendo un ciclo muy corto. Cada requisito se convierte primero en una prueba, y solo después se escribe el código que pasa esa prueba. Esto da al desarrollador una red de seguridad, que mantiene fuera los errores y hace que mejorar el código sea seguro.

Es lo contrario del desarrollo en el que se puede añadir código sin pruebas de que cumple los requisitos.

## ¿Por qué?

- **Pasos pequeños.** Los desarrolladores hacen mejoras pequeñas, porque al principio el código solo tiene que pasar la prueba.
- **Código modular y flexible.** El código crece en unidades pequeñas e independientes.
- **Feedback rápido.** Las pruebas te dicen enseguida si tu último cambio, o refactorización, ha roto algo que antes funcionaba.
- **Una especificación detallada.** En conjunto, las pruebas describen con precisión lo que hace el código.

## En la práctica

{% <example img="/images/test-driven-development-cycle.webp" alt="Un ciclo de tres flechas alrededor de una pantalla con un símbolo de código: de un círculo rojo con una cruz, a un círculo verde con una marca, a un círculo azul con una llave inglesa, y de vuelta al rojo"> %}
### Rojo, verde, refactorizar

TDD sigue un ciclo de tres pasos, cada uno de solo unos minutos. Rojo: una prueba nueva falla. Verde: el código más sencillo hace que pase. Refactorizar: limpias el código, mientras todas las pruebas siguen en verde. Después empiezas de nuevo con el siguiente pequeño comportamiento.
{% </example> %}

{% <stages> %}
{% <stage img="/images/test-driven-development-red.webp" label="Rojo"> %}
Escribe una prueba que falle
{% </stage> %}
{% <stage img="/images/test-driven-development-green.webp" label="Verde"> %}
Haz que pase
{% </stage> %}
{% <stage img="/images/test-driven-development-refactor.webp" label="Refactorizar"> %}
Limpia el código
{% </stage> %}
{% <stage img="/images/test-driven-development-repeat.webp" label="Repetir"> %}
Siguiente paso pequeño
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Escribe una prueba.** Elige el siguiente pequeño comportamiento y escribe una prueba para él. Ejecútala y comprueba que falla por la razón correcta.
2. **Haz que pase.** Escribe el código más sencillo que haga pasar la prueba. No añadas más de lo que pide la prueba.
3. **Refactoriza.** Mejora el código y las pruebas, elimina duplicados y aclara los nombres. Ejecuta todas las pruebas después de cada cambio, y mantenlas en verde.
4. **Repite.** Sigue con la siguiente prueba, en pasos pequeños, hasta que la funcionalidad esté terminada.
{% </steps> %}

TDD funciona bien junto con la [programación en pareja](/es/practice/pair-programming/), y las pruebas pasan a formar parte de la [Test Automation](/practice/test-automation/) {{ <en /> }} de tu pipeline.

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica del Desarrollo guiado por pruebas con tu equipo, clientes o partes interesadas.

- [Desarrollo guiado por pruebas](https://en.wikipedia.org/wiki/Test-driven_development) {{ <en /> }} en Wikipedia
- [Programmer Test Principles](https://medium.com/@kentbeck_7670/programmer-test-principles-d01c064d7934) {{ <en /> }} de Kent Beck
- [Test Automation](/practice/test-automation/) {{ <en /> }}
- [Behavior-Driven Development](/practice/behavior-driven-development/) {{ <en /> }}
