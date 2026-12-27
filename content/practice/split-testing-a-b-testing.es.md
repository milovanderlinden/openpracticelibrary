---
title: Pruebas A/B (Split Testing - A/B Testing)
template: practice.html
lang: es
date: '2018-12-17T22:03:07.370000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Prueba cuantitativa de dos diseños alternativos para saber cuál lleva mejor a un objetivo concreto
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-17'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - measure
  - validate
  - options
  mobiusTag: options
  icon: /images/split-testing-illustration.webp
  jumbotronAlt: Un grupo de personas dibujado, dividido por dos flechas curvas hacia dos versiones de la misma página web, una con un botón verde cuadrado y otra con un botón azul redondeado, junto a un gráfico de barras en el que la barra azul es la más alta y tiene una marca verde
  participants:
  - Product Owner
  - Científico o científica de datos
  - Diseñador o diseñadora UX
  - Equipo DevOps
  area: delivery-measure-and-learn
  people: 2+
  time: Varios días
  perspectives:
  - product-ownership
  difficulty: moderate
---
## Introducción

Las pruebas A/B, también llamadas split testing, son un experimento aleatorizado que compara dos versiones de un producto. Las dos versiones funcionan en producción al mismo tiempo, y cada usuario recibe al azar una u otra.

Mientras dura la prueba, recoges datos sobre tráfico, interacción, tiempo de uso y otras métricas relevantes. El cambio en el comportamiento de los usuarios muestra después qué versión funciona mejor respecto al resultado que querías mejorar.

Puedes probar más de dos versiones, siempre que las compares por pares. Las dos versiones de un par deben ser idénticas salvo en una característica. Para probar varios cambios a la vez, mira [Split Testing - Multivariate Testing](/es/practice/split-testing-multivari-testing/).

## ¿Por qué?

- **Decisiones objetivas:** el comportamiento real de los usuarios, no la opinión, decide sobre el diseño, las funcionalidades y el comportamiento.
- **Sencillas y rápidas:** a menudo puedes sacar una conclusión solo comparando la conversión o la actividad de las dos versiones.
- **Afinar el motor:** en [The Lean Startup](https://theleanstartup.com/) {{ <en /> }}, Eric Ries llama a este tipo de mejora pequeña y medida "afinar el motor". Mejora el rendimiento del producto, la experiencia de usuario y los resultados que el producto aporta a tu organización.

Sin embargo, las pruebas A/B tienen límites. Las dos versiones no deben diferir mucho, así que un cambio mayor en el producto puede necesitar muchas pruebas.

## En la práctica

{% <stages count={3}> %}
{% <stage img="/images/split-testing-variants.webp" label="Variantes"> %}
Una diferencia
{% </stage> %}
{% <stage img="/images/split-testing-split.webp" label="Dividir"> %}
Usuarios al azar
{% </stage> %}
{% <stage img="/images/split-testing-run.webp" label="Ejecutar"> %}
Al mismo tiempo
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Elige un resultado objetivo.** Decide qué comportamiento quieres cambiar, y qué métrica lo muestra, como registros o compras.
2. **Crea dos versiones.** Parte de la versión actual y cambia exactamente una cosa, como el color, la forma o el texto de un botón.
3. **Divide el tráfico.** Envía a cada usuario al azar a la versión A o a la versión B. Asegúrate de comparar lo comparable, por ejemplo usuarios nuevos con usuarios nuevos y usuarios recurrentes con usuarios recurrentes (cohortes).
4. **Ejecuta las dos a la vez.** Ejecuta siempre las versiones simultáneamente, porque muchos factores cambian con el tiempo y podrían sesgar los resultados.
{% </steps> %}

{% <stages count={3}> %}
{% <stage img="/images/split-testing-measure.webp" label="Medir"> %}
Compara los datos
{% </stage> %}
{% <stage img="/images/split-testing-choose.webp" label="Elegir"> %}
Quédate con la ganadora
{% </stage> %}
{% <stage img="/images/split-testing-repeat.webp" label="Repetir"> %}
Prueba la siguiente idea
{% </stage> %}
{% </stages> %}

{% <steps start={4}> %}
5. **Compara los resultados.** Mira la métrica de cada versión. Si no hay una diferencia significativa, alarga la prueba o prueba otro par.
6. **Quédate con la ganadora.** Despliega la mejor versión para todo el mundo.
7. **Vuelve a probar.** Usa la ganadora como punto de partida de la siguiente prueba.
{% </steps> %}

{% <example img="/images/split-testing-one-change.webp" alt="Un par de páginas web idénticas dibujadas, una con un botón verde cuadrado y otra con un botón azul redondeado; cada botón está sobre un círculo naranja claro, con un signo de distinto entre las páginas, y un puntero de ratón sobre el botón azul"> %}
### Cambia una sola cosa

Dos versiones de una página son iguales en todo salvo en una cosa, aquí el botón. Cuando los resultados difieren, sabes qué lo causó. Si cambias varias cosas a la vez, no puedes saber qué cambio marcó la diferencia.
{% </example> %}

Para publicar versiones para unos usuarios y no para otros, puedes usar las mismas técnicas que para los [Canary Releases](/practice/canary-release/) {{ <en /> }} y los [Blue/Green Deployments](/practice/blue-green-deployments/) {{ <en /> }}.

{{ <youtube id="zFMgpxG-chM" title="What is A/B Testing? | Data Science in Minutes" lang="es" /> }}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de las pruebas A/B con tu equipo, clientes o partes interesadas.

- [The ultimate guide to A/B testing](https://www.smashingmagazine.com/2010/06/the-ultimate-guide-to-a-b-testing/) {{ <en /> }} de Paras Chopra, en Smashing Magazine
- [The ABCs of A/B testing](https://marketingland.com/the-abcs-of-ab-testing-42554) {{ <en /> }} de Cara Olson, en Marketing Land
- [Blue-green deployments, A/B testing, and canary releases](https://web.archive.org/web/20151224232923/http://blog.christianposta.com/deploy/blue-green-deployments-a-b-testing-and-canary-releases/) {{ <en /> }} de Christian Posta (copia archivada)
- [The Lean Startup](https://theleanstartup.com/) {{ <en /> }} de Eric Ries
- [Split Testing - Multivariate Testing](/es/practice/split-testing-multivari-testing/)
- [Diseño de experimentos](/es/practice/design-of-experiments/)
