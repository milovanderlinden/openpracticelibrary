---
title: Pruebas multivariantes (Split Testing - Multivariate Testing)
template: practice.html
lang: es
date: '2018-12-17T21:55:06.953000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Prueba de forma cuantitativa cómo influyen varios factores en el éxito de un diseño
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-17'
  - author: milovanderlinden
    date: '2026-12-25'
  area: delivery-measure-and-learn
  perspectives:
  - product-ownership
  icon: /images/multivariate-testing-illustration.webp
  jumbotronAlt: Un grupo de personas dibujado que se reparte entre cuatro versiones de una página web, combinando un círculo naranja o un triángulo rojo con un botón verde cuadrado o azul redondeado, junto a un gráfico de barras en el que una barra es mucho más alta y tiene una marca verde
  people: 2+
  time: 2 a 12 semanas
  difficulty: hard
  participants:
  - Product Owner
  - Científico o científica de datos
  - Diseñador o diseñadora UX
  - Equipo DevOps
  tags:
  - validate
  - measure
  mobiusTag: delivery
---
## Introducción

Las pruebas multivariantes, también llamadas pruebas de múltiples variables, muestran cómo influyen varios factores juntos en el rendimiento de un producto.

En una [prueba A/B](/es/practice/split-testing-a-b-testing/) comparas dos versiones que difieren en un factor. En una prueba multivariante, las versiones difieren en varios factores a la vez, por ejemplo tanto en la imagen principal como en el botón. Como en las pruebas A/B, todas las versiones funcionan en producción, y los usuarios se envían al azar a una de ellas.

## ¿Por qué?

- **Ahorra tiempo y esfuerzo:** con muchos factores en juego, probarlos de uno en uno con pruebas A/B requiere una cantidad enorme de pruebas, o se vuelve imposible.
- **Muestra cómo interactúan los factores:** una prueba A/B no puede decirte si dos cambios se refuerzan o se anulan. Una prueba multivariante sí.
- **Encuentra la mejor combinación:** el resultado te dice qué combinación de factores, como funcionalidades, funciona mejor.

Eso la convierte en una práctica importante cuando estás decidiendo si pivotar un producto.

## En la práctica

{% <stages count={5}> %}
{% <stage img="/images/multivariate-testing-factors.webp" label="Factores"> %}
Qué variar
{% </stage> %}
{% <stage img="/images/multivariate-testing-combine.webp" label="Combinar"> %}
Construir versiones
{% </stage> %}
{% <stage img="/images/multivariate-testing-split.webp" label="Dividir"> %}
Usuarios al azar
{% </stage> %}
{% <stage img="/images/multivariate-testing-analyse.webp" label="Analizar"> %}
Efectos e interacción
{% </stage> %}
{% <stage img="/images/multivariate-testing-best.webp" label="La mejor"> %}
Combinación ganadora
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Elige los factores.** Elige los factores que crees que influyen en el rendimiento, y los valores a probar para cada uno, por ejemplo dos imágenes principales y dos estilos de botón.
2. **Construye las versiones.** Combina los valores en versiones del producto. Dos factores con dos valores cada uno dan cuatro versiones.
3. **Divide el tráfico.** Pon todas las versiones disponibles en producción y envía a cada usuario al azar a una de ellas. Recoge los datos brutos sobre cómo interactúan los usuarios con cada versión.
4. **Analiza los resultados.** Usa el análisis de la varianza (ANOVA, o MANOVA para varios resultados) para encontrar el efecto de cada factor, y de los factores juntos.
5. **Elige la mejor combinación.** Despliega la versión que mejor funciona, y úsala como punto de partida de tu siguiente prueba.
{% </steps> %}

Una prueba multivariante necesita mucho más tráfico que una prueba A/B, porque los usuarios se reparten entre más versiones. Sin datos suficientes para obtener resultados estadísticamente significativos, los resultados no representarán a todos tus usuarios, y no significarán mucho.

{% <example img="/images/multivariate-testing-factorial.webp" alt="Una comparación dibujada: a la izquierda, cuatro versiones de una página web que combinan dos imágenes y dos botones, cada una con una marca verde; a la derecha, las mismas cuatro, pero solo dos son nítidas y tienen marca mientras las otras dos están difuminadas"> %}
### ¿Completo o fraccionado?

- **El diseño factorial completo** prueba todas las combinaciones posibles de los factores (izquierda). Da la respuesta más completa, pero necesita más tráfico.
- **El diseño factorial fraccionado** prueba solo algunas de las combinaciones (derecha), elegidas de forma que todavía puedas estimar los efectos principales.
- **El método Taguchi** elige el conjunto parcial de combinaciones con heurísticas u otros métodos.
{% </example> %}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de las pruebas multivariantes con tu equipo, clientes o partes interesadas.

- [Multivariate testing 101: a scientific method of optimizing design](https://www.smashingmagazine.com/2011/04/multivariate-testing-101-a-scientific-method-of-optimizing-design/) {{ <en /> }} de Paras Chopra, en Smashing Magazine
- [Multivariate testing in action: five simple steps to increase conversion rates](https://www.smashingmagazine.com/2010/11/multivariate-testing-in-action-five-simple-steps-to-increase-conversion-rates/) {{ <en /> }} de Paras Chopra, en Smashing Magazine
- [Pruebas A/B](/es/practice/split-testing-a-b-testing/)
- [Diseño de experimentos](/es/practice/design-of-experiments/)
