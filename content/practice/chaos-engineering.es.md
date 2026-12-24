---
title: Ingeniería del caos (Chaos Engineering)
template: practice.html
lang: es
date: '2022-07-22T09:16:22.656000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: La ingeniería del caos es una práctica para probar software distribuido que introduce fallos y escenarios defectuosos a propósito, para verificar su resiliencia frente a interrupciones aleatorias.
  authors:
  - sebw
  - milovanderlinden
  contributors:
  - author: sebw
    date: '2022-07-22'
  - author: milovanderlinden
    date: '2026-12-24'
  mobiusTag: delivery
  icon: /images/chaos-engineering-illustration.webp
  jumbotronAlt: Tres servidores detrás de un balanceador de carga. Un rayo cae sobre el servidor del medio, que está tachado. Los otros dos siguen funcionando, y un panel muestra una línea estable, muy por debajo de su límite
  participants: []
---

## Introducción

¿Qué pasa cuando un servidor se cae en mitad del día? Con la ingeniería del caos no esperas a descubrirlo. Es una práctica en la que una organización intenta predecir lo impredecible, introduciendo fallos a propósito en sistemas de producción, para ver cómo resisten el caos. Ayuda a construir resiliencia frente a fallos de infraestructura, de red y de aplicaciones.

Las pruebas, por ejemplo en [test-driven development](/practice/test-driven-development/) {{ <en /> }}, suelen comprobar contratiempos que se pueden predecir: que 2 + 2 = 4, o que una base de datos está disponible antes de escribir en ella. La ingeniería del caos va más allá, con interrupciones que hacen que las aplicaciones respondan de formas impredecibles. Cuando una interrupción causa un problema, se mejora la aplicación para que resista ese escenario de fallo concreto.

## ¿Por qué?

- **Mejorar las aplicaciones.** Los desarrolladores pueden hacer que sus aplicaciones resistan escenarios de fallo difíciles de reproducir en un pipeline de CI/CD.
- **Probar lo que los pipelines no pueden.** Operaciones puede probar escenarios de fallo difíciles de incluir en los pipelines de CI/CD, como la latencia de red.
- **Confianza antes de que sea real.** El equipo encuentra debilidades en un momento que ha elegido, en lugar de a las tres de la mañana.

## En la práctica

### El ciclo del experimento

{% <stages> %}
{% <stage img="/images/chaos-engineering-hypothesis.webp" label="1 · Hipótesis"> %}
Define el estado estable, y predice que se mantendrá.
{% </stage> %}
{% <stage img="/images/chaos-engineering-testing.webp" label="2 · Prueba"> %}
Introduce una interrupción como las del mundo real.
{% </stage> %}
{% <stage img="/images/chaos-engineering-blast-radius.webp" label="3 · Radio de impacto"> %}
Mantén el impacto pequeño, y prepárate para parar.
{% </stage> %}
{% <stage img="/images/chaos-engineering-insights.webp" label="4 · Aprendizajes"> %}
Aprende, mejora el sistema y vuelve a ejecutarlo.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Formula una hipótesis.** Describe el estado estable del sistema en términos medibles, como tiempos de respuesta o pedidos por minuto. Predice que se mantendrá igual cuando ocurra un fallo concreto.
2. **Pruébala.** Introduce el fallo, lo más parecido posible a un suceso real, y observa el estado estable.
3. **Limita el radio de impacto.** Empieza poco a poco: una instancia, una pequeña parte del tráfico o, primero, un entorno de pruebas. Debes saber cómo parar el experimento y deshacer la interrupción de inmediato.
4. **Conviértelo en aprendizajes.** Si el estado estable se mantuvo, tu confianza crece y puedes ampliar el experimento. Si no, has encontrado una debilidad antes que tus usuarios: mejora la aplicación y vuelve a ejecutar el experimento.
{% </steps> %}

### Tipos de interrupción

{% <stages count={3}> %}
{% <stage img="/images/chaos-engineering-shutdown.webp" label="Apagar servidores"> %}
Apaga un servicio, un servidor o un centro de datos entero.
{% </stage> %}
{% <stage img="/images/chaos-engineering-latency.webp" label="Inyectar latencia"> %}
Simula degradación o cortes en una red.
{% </stage> %}
{% <stage img="/images/chaos-engineering-exhaustion.webp" label="Agotar recursos"> %}
Satura una CPU o llena un disco.
{% </stage> %}
{% </stages> %}

### Herramientas

- [Chaos Mesh](https://chaos-mesh.org/) {{ <en /> }} es una plataforma de ingeniería del caos para Kubernetes.
- [Chaos Monkey](https://netflix.github.io/chaosmonkey/) {{ <en /> }} termina instancias en producción de forma aleatoria.
- [Chaos Blade](https://chaosblade.io/) {{ <en /> }} es una plataforma cloud-native de ingeniería del caos que admite varios entornos, clústeres y lenguajes.

### Aspectos a tener en cuenta

- **Asegúrate de poder ver lo que pasa.** Sin una buena [observabilidad](/practice/observability/) {{ <en /> }} y unos buenos [indicadores de nivel de servicio](/practice/service-level-indicators/) {{ <en /> }}, no puedes saber si el estado estable se mantuvo.
- **Avisa a la gente.** Informa a los equipos y a las personas de guardia cuando se ejecuta un experimento, al menos al principio.
- **Aprende sin culpas.** Cuando un experimento descubre una debilidad, un [postmortem sin culpables](/es/practice/blameless-postmortem/) ayuda al equipo a aprender de ella.

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de la Ingeniería del caos con tu equipo, clientes o partes interesadas.

- [Principles of Chaos Engineering](https://principlesofchaos.org/) {{ <en /> }}
- [Chaos Engineering explained by Dynatrace](https://www.dynatrace.com/news/blog/what-is-chaos-engineering/) {{ <en /> }}
- [Definición de Chaos Engineering en Wikipedia](https://en.wikipedia.org/wiki/Chaos_engineering) {{ <en /> }}
- [Observability](/practice/observability/) {{ <en /> }}
- [Postmortem sin culpables](/es/practice/blameless-postmortem/)
