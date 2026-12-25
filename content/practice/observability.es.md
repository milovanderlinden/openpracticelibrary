---
title: Observabilidad (Observability)
template: practice.html
lang: es
date: '2021-03-19T11:06:35.939000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Gestionar lo que no sabemos que no sabemos.
  authors:
  - ckavili
  - milovanderlinden
  contributors:
  - author: ckavili
    date: '2021-03-19'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - methods
  - insight
  - measure
  mobiusTag: foundation
  icon: /images/observability-illustration.webp
  jumbotronAlt: Una lupa grande sobre una pequeña red de servidores conectados, con tres tarjetas que salen de ella a la derecha; un gráfico de líneas, una lista de líneas de log y un conjunto de barras horizontales de trazas, con un punto resaltado en rosa en cada una
  people: 2+
  time: Continuo, parte de construir y operar el sistema
  difficulty: moderate
  participants:
  - Desarrolladores
  - Operaciones e ingenieros de fiabilidad (SRE)
  - Product owner
---
## Introducción

En la [teoría de control](https://en.wikipedia.org/wiki/Control_theory) {{ <en /> }}, la observabilidad es lo bien que puedes conocer el estado interno de un sistema a partir de sus salidas.

En software, la observabilidad es tu capacidad de averiguar qué está pasando dentro de tus sistemas. Te da una visión completa y una comprensión profunda del sistema. Encuentras los problemas más rápido, entiendes qué los causó y, al final, das a los clientes una mejor experiencia.

## ¿Por qué?

Los sistemas son cada vez más complejos, y por eso no deja de crecer el número de cosas que pueden fallar. A menudo necesitas respuestas a preguntas que ayer no tenías: lo que *no sabes que no sabes*. Un sistema observable te permite hacer cualquier pregunta en cualquier momento, y te ayuda a encontrar el camino del efecto a la causa.

- **Encontrar problemas y su causa:** qué es lento, qué hay que optimizar, cuándo ocurre un error y, sobre todo, por qué.
- **Entender a los usuarios:** cómo usa la gente el producto, para poder acotar funcionalidades y correcciones.
- **Priorizar:** decidir qué funcionalidades y correcciones van a continuación.
- **Comprobar el valor:** ver si el código que entregas aporta el valor que esperabas, y validar o invalidar tus ideas.
- **Comprensión compartida:** todo el equipo obtiene una visión común y más profunda del sistema, y de lo que necesita una respuesta rápida.

## En la práctica

La observabilidad consiste en poder hacer cualquier pregunta sobre cómo funciona el sistema. Así que empieza haciendo preguntas, y recoge los datos para responderlas.

{% <stages count={5}> %}
{% <stage img="/images/observability-questions.webp" label="Preguntar"> %}
¿Qué necesitamos saber?
{% </stage> %}
{% <stage img="/images/observability-instrument.webp" label="Instrumentar"> %}
Haz que el sistema lo cuente.
{% </stage> %}
{% <stage img="/images/observability-collect.webp" label="Recoger"> %}
Métricas, logs, trazas.
{% </stage> %}
{% <stage img="/images/observability-correlate.webp" label="Correlacionar"> %}
Vincúlalos entre sí.
{% </stage> %}
{% <stage img="/images/observability-answer.webp" label="Responder"> %}
Del efecto a la causa.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Haz preguntas.** Como equipo, enumerad lo que necesitáis saber sobre el sistema y sus usuarios. Incluid preguntas sobre fallos, rendimiento y cómo se usa el producto.
2. **Instrumenta el sistema.** Haz que el código emita los datos que responden a esas preguntas. Decide qué es valioso para tu sistema; no lo necesitas todo.
3. **Recoge las señales.** Reúne la telemetría en un solo lugar, normalmente como métricas, logs y trazas (ver abajo).
4. **Correlaciona.** Vincula las señales entre sí, por ejemplo con un ID único para cada petición, para poder seguir una petición a través de todas ellas.
5. **Responde, y sigue preguntando.** Usa los datos para ir de un efecto a su causa. Cuando surja una pregunta nueva que no puedas responder, vuelve al paso 2.
{% </steps> %}

### Las señales

La telemetría se describe a menudo como tres pilares: métricas, logs y trazas. No son las únicas fuentes de información, pero suelen ser las principales.

- **Métricas:** números que miden el sistema, como cuántas peticiones por segundo atiende un servicio o cuánta memoria usa. Las métricas suelen ser el punto de partida, y una buena forma de vigilar el rendimiento y la salud general.
- **Eventos:** un registro detallado de algo que hizo el sistema.
- **Logs:** un registro inmutable, con marca de tiempo y legible por personas, de los eventos a lo largo del tiempo.
- **Trazas:** el recorrido de principio a fin de una sola petición o transacción, como una serie de eventos relacionados. Una traza muestra el trabajo hecho en cada paso, para que veas dónde se pierde tiempo y qué capa causa un cuello de botella o un fallo.

{% <example img="/images/observability-signals.webp" alt="Tres tarjetas dibujadas: un gráfico de líneas con un pico rosa, una lista de líneas de log con una línea rosa y barras de trazas con una barra roja. Una línea discontinua rosa une las tres, hasta una persona con un signo de interrogación y un punto rosa"> %}
#### Una petición, tres señales

Un usuario se queja, pero tu monitorización dice que todo va bien. Con un ID de petición único (el punto rosa), puedes encontrar la petición de ese usuario en las métricas, los logs y la traza, y ver qué pasó en ese momento.
{% </example> %}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de la Observabilidad con tu equipo, clientes o partes interesadas.

- [Observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) {{ <en /> }} de OpenTelemetry
- [What is observability?](https://newrelic.com/resources/ebooks/what-is-observability) {{ <en /> }} de New Relic
- [Observability glossary](https://www.honeycomb.io/resources/getting-started/observability-glossary) {{ <en /> }} de Honeycomb
- [Ingeniería del caos (Chaos Engineering)](/es/practice/chaos-engineering/)
