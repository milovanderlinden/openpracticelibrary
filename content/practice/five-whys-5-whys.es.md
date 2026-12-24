---
title: Cinco porqués (5 Whys)
template: practice.html
lang: es
date: '2023-09-12T13:15:03.044000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Ir más allá de los síntomas de un problema hasta la causa raíz
  authors:
  - tenfourty
  - milovanderlinden
  contributors:
  - author: tenfourty
    date: '2023-09-12'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/five-whys-5-whys-illustration.webp
  jumbotronAlt: Una planta dibujada con una hoja verde y otra gris, marchita, sobre el suelo. Bajo tierra, su raíz baja pasando por cuatro signos de interrogación azules hasta una diana naranja al fondo
  people: 1+
  difficulty: easy
  participants:
  - Personas que conocen el problema
  - Facilitador o facilitadora
---

## Introducción

Los cinco porqués son una forma de descubrir qué causa realmente un problema. Sigues preguntando "¿por qué?" hasta llegar a la razón real. [Taiichi Ohno](https://en.wikipedia.org/wiki/Taiichi_Ohno) {{ <en /> }} lo desarrolló en Toyota, como parte del Sistema de Producción Toyota.

Lo que ves primero suele ser un síntoma. Cada "¿por qué?" te lleva un paso más abajo en la cadena de causa y efecto, hasta llegar a una causa que de verdad puedes resolver.

### Un ejemplo: el coche no arranca

{% <stages count={5}> %}
{% <stage img="/images/five-whys-5-whys-car.webp" label="¿Por qué no arranca?"> %}
La batería está descargada.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-battery.webp" label="¿Por qué está descargada?"> %}
El alternador no funciona.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-alternator.webp" label="¿Por qué no?"> %}
La correa del alternador se rompió.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-belt.webp" label="¿Por qué se rompió?"> %}
La correa era vieja y estaba desgastada.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-maintenance.webp" label="¿Por qué estaba desgastada?"> %}
El coche no recibió el mantenimiento recomendado. Esta es la causa raíz.
{% </stage> %}
{% </stages> %}

Puedes preguntar "¿por qué?" cinco veces, o más, hasta encontrar la razón real. No adivines: sigue la cadena de causa y efecto hasta la raíz. En este ejemplo, el quinto "¿por qué?" muestra un proceso, o un hábito, que tiene que cambiar.

## ¿Por qué?

- **Resolver causas, no síntomas.** Cambiar la batería hace que el coche funcione hoy, pero volverá a fallar. Arreglar el mantenimiento evita que vuelva a pasar.
- **Rápido y sencillo.** No necesitas herramientas ni formación especiales. Un equipo puede hacerlo en minutos.
- **Una comprensión más profunda.** Preguntar "¿por qué?" varias veces saca a la luz los factores que intervienen, y a menudo sorprende a las personas.
- **Una cultura de mejora.** Usar los cinco porqués con regularidad crea el hábito de resolver los problemas de raíz, como parte de la mejora continua.

{% <example img="/images/five-whys-5-whys-process.webp" alt="Dos tarjetas. A la izquierda, una persona tachada con una línea roja. A la derecha, un engranaje dentro de un círculo verde discontinuo, con una lupa naranja"> %}
#### Mira el proceso, no a las personas

Los cinco porqués sirven para encontrar un proceso que no funciona bien, o que ni siquiera existe. A veces se dice que el problema es la falta de tiempo, dinero o recursos. A menudo no puedes controlar eso, así que pregunta mejor por qué falló el proceso. Y no te detengas en "alguien cometió un error": pregunta por qué el proceso permitió ese error. Consulta también [Blameless Postmortem](/practice/blameless-postmortem/) {{ <en /> }}.
{% </example> %}

## En la práctica

{% <steps> %}
1. **Reúne a un equipo.** Invita a personas que conozcan el problema, y a alguien que mantenga al grupo centrado.
2. **Describe el problema.** Observa el problema y escríbelo donde todos puedan verlo.
3. **Pregunta "¿por qué?" la primera vez.** ¿Por qué ocurre el problema? Usa hechos, no suposiciones.
4. **Sigue preguntando "¿por qué?".** Por cada respuesta, vuelve a preguntar "¿por qué?", partiendo de la última respuesta, unas cuatro veces más, hasta llegar a una causa sobre la que puedas actuar.
5. **Actúa sobre la causa raíz.** Acordad qué cambiar, y comprobad más tarde si el problema ha desaparecido.
{% </steps> %}

{% <example img="/images/five-whys-5-whys-hardware.webp" alt="Cinco círculos blancos en fila, unidos por flechas naranjas, con un signo de interrogación azul encima de los cuatro últimos: un taladro, una pared de ladrillo con un agujero, un cable, un globo terráqueo y un símbolo de wifi con una cruz roja. Debajo del símbolo de wifi hay una diana naranja" wide={true}> %}
#### ¿Por qué ir a la ferretería?

Las preguntas también pueden ir en el otro sentido, para encontrar la necesidad real detrás de una petición, como en [el ejemplo de KatteKrab](https://www.kattekrab.net/five-whys) {{ <en /> }}. Alguien quiere ir a la ferretería. ¿Por qué? Para comprar un taladro. ¿Por qué? Para hacer un agujero. ¿Por qué? Para pasar un cable por la pared. ¿Por qué? Para conectarse a internet. ¿Por qué? Porque el wifi va mal. El problema real es el wifi, y puede haber una solución mejor que un taladro.
{% </example> %}

### Consejos

- Un problema puede tener más de una causa. Si una respuesta se ramifica, sigue cada rama por separado.
- Cinco es una regla práctica, no una norma. Para cuando llegues a una causa que puedas resolver, tanto si son tres porqués como siete.
- Escribe cada respuesta, para que toda la cadena siga a la vista.

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de los Cinco porqués con tu equipo, clientes o partes interesadas.

- [Wikipedia: Five whys](https://en.wikipedia.org/wiki/Five_whys) {{ <en /> }}
- [KatteKrab: Why go to a hardware store? The Five Whys](https://www.kattekrab.net/five-whys) {{ <en /> }}
- [Blameless Postmortem](/practice/blameless-postmortem/) {{ <en /> }}
- [Abstraction Ladder](/practice/abstraction-ladder/) {{ <en /> }}
