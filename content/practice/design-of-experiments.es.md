---
title: Diseño de experimentos
template: practice.html
lang: es
date: '2018-11-08T15:37:34.730000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Aprende rápido, avanza aún más rápido
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-11-08'
  - author: milovanderlinden
    date: '2026-12-24'
  tags: []
  mobiusTag: options
  icon: /images/design-of-experiments-illustration.webp
  participants:
  - Product Manager/Product Owner
  - Diseño UX
  - miembros del equipo
  - personas de negocio
  area: options
  people: 2+
  time: 60+ min
  perspectives:
  - product-ownership
  difficulty: hard
  jumbotronAlt: Una tarjeta con una hipótesis lleva a tres tubos de ensayo y un matraz, y luego a un círculo amarillo con una marca, lo que se ha aprendido
---

## Introducción

Toda idea para un nuevo producto, servicio o funcionalidad empieza como una suposición: creemos que este cambio mejorará las cosas, en crecimiento, ingresos o experiencia del usuario. Los enfoques tradicionales apuestan por un análisis del retorno de la inversión, que añade todavía más suposiciones.

El diseño de experimentos toma otro camino. Convierte ideas, hipótesis y suposiciones en un conjunto claro de experimentos que el equipo puede ejecutar para descubrir, lo antes posible, si se sostienen. Cada experimento está diseñado para enseñar algo al equipo.

{% <example img="/images/design-of-experiments-loop.webp" alt="Un bucle de tres círculos alrededor de una bombilla amarilla, la idea: un engranaje azul para construir, una línea naranja ascendente para medir y una flecha circular verde para aprender, con flechas de construir a medir, a aprender y de vuelta a construir" wide={true}> %}
#### Construir, medir, aprender

El diseño de experimentos es la forma en que un equipo recorre el bucle Construir-Medir-Aprender de [Lean Startup](https://en.wikipedia.org/wiki/Lean_startup) {{ <en /> }}. Cada vuelta del bucle responde a una pregunta. Algunos experimentos siguen abiertos hasta que el equipo tiene pruebas del mundo real, por ejemplo de un [split test](/practice/split-testing-a-b-testing/) {{ <en /> }}.
{% </example> %}

## ¿Por qué?

- **Aprender rápido, con poco riesgo.** Experimentos pequeños y seguros hacen avanzar una solución sin apostarlo todo a una sola idea.
- **Hacer evolucionar el producto rápidamente.** Los resultados muestran qué dirección tomar a continuación, o cuándo pivotar.
- **Impulsar la innovación,** tanto en productos existentes como en nuevos.
- **Autonomía con alineación.** Los equipos cumplen la intención de la dirección haciendo pequeñas apuestas, en lugar de esperar una gran decisión.

## En la práctica

{% <stages> %}
{% <stage img="/images/design-of-experiments-hypothesis.webp" label="1 · Hipótesis"> %}
Escribe lo que crees.
{% </stage> %}
{% <stage img="/images/design-of-experiments-design.webp" label="2 · Diseño"> %}
Define condiciones, criterio de éxito y mediciones.
{% </stage> %}
{% <stage img="/images/design-of-experiments-run.webp" label="3 · Ejecución"> %}
Haz el cambio y recoge datos.
{% </stage> %}
{% <stage img="/images/design-of-experiments-learn.webp" label="4 · Aprendizaje"> %}
Analiza, decide, diseña el siguiente.
{% </stage> %}
{% </stages> %}

Un experimento suele cambiar solo una pequeña parte del producto o servicio, para ver cómo afecta ese cambio a tus objetivos, tus [target outcomes](/practice/target-outcomes/) {{ <en /> }}. Una idea puede necesitar más de un experimento: el número depende de lo que quieras aprender y de cuántos cambios distintos hagas.

{% <example img="/images/design-of-experiments-card.webp" alt="Una tarjeta de experimento con siete filas, cada una con su propio color e icono: una bombilla para la hipótesis, un reloj para la condición actual, una diana para la condición objetivo, una señal de advertencia para los obstáculos, una marca verde para el criterio de éxito, una línea ascendente para las mediciones y una flecha circular para el aprendizaje" wide={true}> %}
#### Diseña el experimento

El formato importa poco; hay muchos lienzos, como el [Experiment Canvas](/practice/experiment-canvas/) {{ <en /> }}. Lo que importa es el contenido. Un buen experimento tiene al menos:

- **Hipótesis:** una frase, que a menudo expresa una suposición.
- **Condición actual:** la situación de ahora, lo más medible posible.
- **Condición objetivo:** lo que intentas conseguir, lo más medible posible.
- **Obstáculos:** lo que podría impedirte alcanzar el objetivo, o añadir interferencias y ruido.
- **Criterio de éxito:** qué cuenta como resultado positivo. Puede que no alcances el objetivo; ¿qué cambio es lo bastante grande para confirmar la hipótesis?
- **Mediciones:** cómo medirás el progreso.
- **Aprendizaje:** registra siempre el resultado y lo que aprendiste. Lo ideal es que lleve a experimentos nuevos y mejores.

Por ejemplo, para una tienda online: *creemos que mostrar la fecha de entrega en la página del producto hará que compren más visitantes.* Ahora, el 2,0 % de los visitantes de una página de producto hace un pedido; el objetivo es el 2,5 %. El tráfico de las fiestas y una campaña de marketing en curso pueden añadir ruido. El experimento tiene éxito con un 2,3 % o más, si la diferencia es estadísticamente significativa después de dos semanas. La medición son los pedidos por visita a la página del producto, en una prueba A/B en la que la mitad de los visitantes ve la fecha.
{% </example> %}

{% <steps> %}
1. **Reúne las ideas, hipótesis y suposiciones** más importantes, por ejemplo de una [tormenta de eventos](/es/practice/event-storming/), de [mapas de empatía](/practice/empathy-mapping/) {{ <en /> }} o de la investigación de usuarios, formuladas como preguntas [¿Cómo podríamos…?](/es/practice/hmw/).
2. **Priorízalas,** por ejemplo con una matriz de [Impact-Effort](/practice/impact-effort-prioritization-matrix/) {{ <en /> }} o de [How-Now-Wow](/practice/how-now-wow-prioritization-matrix/) {{ <en /> }}. Solo puedes ejecutar un número limitado de experimentos en el tiempo que tienes.
3. **Diseña un experimento** para cada una, con los detalles de arriba. Decide de antemano cómo medirás el resultado y recogerás los datos: la calidad de las conclusiones depende de ello.
4. **Ejecútalo.** Construye el cambio, haz su seguimiento y mídelo.
5. **Analiza los resultados.** A veces hay un éxito o un fracaso claro; más a menudo necesitas estadística para ver si el cambio causó una diferencia [significativa](https://en.wikipedia.org/wiki/Statistical_significance) {{ <en /> }} en el resultado.
6. **Decide qué sigue:** perseverar, pivotar o diseñar un experimento de seguimiento.
{% </steps> %}

{% <example img="/images/design-of-experiments-results.webp" alt="Tres tarjetas de resultados. Una línea ascendente con una marca verde; una línea plana con una cruz roja; y una línea en zigzag con un signo de interrogación gris" wide={true}> %}
#### Qué hace que un experimento tenga éxito

En el dibujo: una hipótesis confirmada (la línea ascendente), una rechazada (la línea plana) y un resultado poco claro por datos con ruido (el zigzag). Un experimento con éxito no es el que te da la razón. Es el que da datos válidos y fiables y una conclusión clara y estadísticamente significativa. Una hipótesis rechazada te enseña tanto como una confirmada; los datos con ruido te enseñan poco, así que diseña el experimento para evitar resultados demasiado ambiguos para juzgarlos.
{% </example> %}

### Combínalo con otras prácticas

El diseño de experimentos no es nada sin ejecución, así que funciona mejor junto con otras prácticas.

{% <example img="/images/design-of-eperiments.webp" alt="Foto: un flujo dibujado a mano en papel. La tormenta de eventos, los mapas de empatía, la investigación de usuarios y otras prácticas llevan a preguntas de ¿Cómo podríamos…?, y de ahí al diseño de experimentos. Un camino pasa por charlas relámpago, prototipos y pruebas con usuarios hasta las una a tres mejores ideas, y una decisión: sí va a la columna de pendientes del backlog, no vuelve atrás. El otro camino construye las una o dos mejores ideas, que pasan a pruebas A/B y pruebas con usuarios"> %}
#### De la idea a producción

- **Primero, un prototipo.** Los experimentos a menudo se ejecutan primero como prototipo y se prueban con usuarios mediante [pruebas de usabilidad](/practice/usability-testing/) {{ <en /> }}. Así aprendes antes de escribir una sola línea de código.
- **Después, prueba en producción.** Los experimentos en producción son la validación definitiva, porque se basan en datos reales y acciones reales de los clientes. Las [pruebas A/B](/practice/split-testing-a-b-testing/) {{ <en /> }} y las [pruebas multivariantes](/practice/split-testing-multivari-testing/) {{ <en /> }} son buenas compañeras.
- **Fíltralos como en un embudo.** A menudo un conjunto de experimentos pasa primero por prototipos e investigación de usuarios, y solo los que tienen éxito llegan a producción para hacer split testing.
{% </example> %}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica del Diseño de experimentos con tu equipo, clientes o partes interesadas.

- [Experiment Canvas](/practice/experiment-canvas/) {{ <en /> }} y la [plantilla de Miro del Experiment Canvas](https://miro.com/miroverse/the-experiment-canvas/) {{ <en /> }}
- [Experiment tracker](https://leanchange.org/wp-content/uploads/2015/09/Lean-Change-Management-Experiment-Tracker-1.0.pdf) {{ <en /> }} de Lean Change Management (PDF)
- [Split Testing: A/B Testing](/practice/split-testing-a-b-testing/) {{ <en /> }}
- [Split Testing: Multivariate Testing](/practice/split-testing-multivari-testing/) {{ <en /> }}
- [Design of Experiments from a Lean Six Sigma perspective](https://www.moresteam.com/toolbox/design-of-experiments.cfm) {{ <en /> }}
- [Diseño de experimentos en Wikipedia](https://en.wikipedia.org/wiki/Design_of_experiments) {{ <en /> }}
- [How to Measure Anything: Finding the Value of "Intangibles" in Business](https://www.howtomeasureanything.com/) {{ <en /> }}, de Douglas Hubbard
