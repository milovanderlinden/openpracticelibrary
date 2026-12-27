---
title: Domain Driven Design
template: blog.html
lang: es
date: '2018-11-06T19:14:43.638000+00:00'
extra:
  # the date of the English post this translation follows (scripts/check-translations.py)
  translated_from: '2018-11-06'
  subtitle: Abordar la complejidad en el corazón del software
  authors:
  - sherl0cks
  - rdebeasi
  jumbotron: /images/blog-domain-driven-design-illustration.webp
  jumbotronAlt: "Tres círculos discontinuos, cada uno con unos cuantos iconos conectados: una persona, un carrito de compra y una etiqueta de precio; un paquete y un camión de reparto; un recibo y una tarjeta de pago. Unas líneas unen iconos de distintos círculos"
---

## ¿Qué es?

Un conjunto de principios rectores que juntos forman una manera de pensar sobre la construcción de software, a menudo abreviado como DDD. Eric Evans introdujo el concepto, y el [libro de texto original](https://domainlanguage.com/ddd/) {{ <en /> }} se publicó en 2003. La perspectiva de Domain Driven Design no es reduccionista, sino que acepta la idea de que el desarrollo de software forma parte de un sistema sociotécnico mucho más grande y complejo. Por eso, muchas prácticas para gestionar la complejidad del desarrollo de software, como la [Tormenta de eventos](/es/practice/event-storming), [Behavior Driven Development](https://github.com/openpracticelibrary/openpracticelibrary/issues/464) {{ <en /> }} y [Domain Story Telling](https://github.com/openpracticelibrary/openpracticelibrary/issues/465) {{ <en /> }}, tienen sus raíces en la comunidad de DDD. Los principios de Domain Driven Design son:

* Centrar el esfuerzo en la complejidad y la oportunidad esenciales de un **_dominio_**.
* Explorar **_modelos_** en colaboración entre expertos del dominio y expertos en software.
* Escribir software que exprese esos **_modelos_** de forma explícita.
* Hablar un **_ubiquitous language_** (lenguaje ubicuo) dentro de un **_bounded context_** (contexto delimitado).

Las palabras en negrita y cursiva de arriba forman parte de la terminología de [DDD](https://medium.com/@jholmes_37566/microservices-and-the-bounded-context-part-1-5a3337b6b9de) {{ <en /> }}, que es fundamental para entender esta manera de pensar, pero que a menudo es también su talón de Aquiles.

## ¿Por qué usarlo?

Domain Driven Design:

* Nos ayuda a entender cómo se materializa la [ley de Conway](http://www.melconway.com/Home/Conways_Law.html) {{ <en /> }} en el proceso de desarrollo de software.
* Ofrece estrategias para aprovechar la ley de Conway y lograr mejores resultados.
* Introduce patrones probados y repetibles para modelar lógica de negocio compleja en software.

La consecuencia de lo anterior es que Domain Driven Design es excesivo cuando se trabaja con dominios sencillos o con piezas de software sencillas. Úsalo solo si tienes complejidad que gestionar.

## Más información

- Este artículo es en gran parte un resumen de [la keynote de Eric Evans en Explore DDD 2017](https://www.youtube.com/watch?v=kIKwPNKXaLU) {{ <en /> }}, una charla excelente
