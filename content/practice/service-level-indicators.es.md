---
title: Indicadores de nivel de servicio (SLI)
template: practice.html
lang: es
date: '2021-04-14T21:07:30.597000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Cuantifica la calidad de tu servicio
  authors:
  - ckavili
  - milovanderlinden
  contributors:
  - author: ckavili
    date: '2021-04-14'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - methods
  - measure
  mobiusTag: foundation
  icon: /images/service-level-indicators-illustration.webp
  jumbotronAlt: Un gráfico de panel dibujado con una línea verde que se mantiene por encima de un umbral rojo discontinuo salvo en una caída, junto a un indicador mayormente verde; debajo, una persona envía una petición a un servicio, medida en un punto verde cerca del usuario
  people: 3+
  time: De 1 a 2 horas para una primera sesión, y luego de 1 a 2 semanas de observación
  difficulty: moderate
  participants:
  - Product owner
  - Business owner
  - Equipo de desarrollo o de plataforma
---
## Introducción

Los indicadores de nivel de servicio (Service Level Indicators, SLI) son mediciones significativas de tu servicio, desde el punto de vista de tus usuarios. Miden lo que les importa a los usuarios, como la disponibilidad, la latencia o el tiempo de respuesta.

## ¿Por qué?

- **Mejores decisiones:** la ingeniería de fiabilidad de sitios (Site Reliability Engineering, SRE) usa tres prácticas relacionadas: los SLI, los objetivos de nivel de servicio (SLO) y los presupuestos de error (error budgets). Juntas, ayudan a los equipos a tomar decisiones informadas y a priorizar el trabajo con datos. Los SLO y los presupuestos de error dan una forma objetiva de equilibrar la fiabilidad con las nuevas funcionalidades.
- **La base:** los SLI son la parte más importante, porque las buenas decisiones necesitan mediciones significativas.
- **Foco:** las plataformas son cada vez más complejas, con más componentes y más datos. Unos pocos SLI bien elegidos mantienen a todo el mundo centrado en lo que importa a los usuarios.

## En la práctica

Haz una sesión con el product owner, el business owner y el equipo para decidir qué mediciones usar como SLI.

{% <stages count={3}> %}
{% <stage img="/images/service-level-indicators-journey.webp" label="Recorridos de usuario"> %}
¿Qué significa "bueno" para los usuarios?
{% </stage> %}
{% <stage img="/images/service-level-indicators-components.webp" label="Componentes"> %}
¿Qué partes usa cada recorrido?
{% </stage> %}
{% <stage img="/images/service-level-indicators-define.webp" label="Definir los SLI"> %}
Medidos a lo largo del tiempo.
{% </stage> %}
{% <stage img="/images/service-level-indicators-data.webp" label="Puntos de medición"> %}
Lo más cerca posible del usuario.
{% </stage> %}
{% <stage img="/images/service-level-indicators-baseline.webp" label="Línea base"> %}
Empieza a medir pronto.
{% </stage> %}
{% <stage img="/images/service-level-indicators-iterate.webp" label="Observar e iterar"> %}
Compara con la satisfacción de los usuarios.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Define qué significa "bueno" para tus usuarios.** Empieza por los recorridos de usuario críticos. Pregunta: "¿Cómo interactúan los usuarios con el servicio?" y "¿Qué esperan conseguir con él?"
2. **Mapea los componentes del sistema.** Para cada recorrido, define los límites del sistema y las interacciones entre sistemas. ¿Qué partes de tu infraestructura toca el recorrido? Esos son los componentes que ofrecen capacidades a los usuarios.
3. **Define SLI para cada componente.** Elige uno o más SLI por componente, y busca dónde puedes medirlos. Deben reflejar lo que los usuarios consideran "bueno". Mide a lo largo de un periodo, como una ventana de una hora, y no en un solo momento, para poder comparar el rendimiento pasado, actual y futuro: por ejemplo, "errores por día" o "latencia media por hora".
4. **Elige los puntos de medición.** Decide cómo, dónde y con qué telemetría o métricas medirás, y planifica la implementación. Mide lo más cerca posible del usuario, para que los datos reflejen su experiencia.
5. **Crea una línea base.** Empieza a medir lo antes posible, aunque tiente arreglar primero algunas cosas para que los números parezcan "mejores". Una línea base te permite tomar decisiones informadas y ver el progreso.
6. **Observa e itera.** Vigila tus SLI durante un tiempo, por ejemplo una o dos semanas. Comprueba cómo se relacionan con lo satisfechos que están los usuarios, y ajústalos.
{% </steps> %}

{% <example img="/images/service-level-indicators-example.webp" alt="Un recorrido de usuario dibujado: una persona, y luego tres pantallas unidas por flechas: una pantalla de inicio de sesión con un candado, una página con un formulario y una página con un botón verde; debajo, dos gráficos: uno con una línea verde por encima de un umbral discontinuo para las peticiones correctas, y otro con una línea azul por debajo de un umbral con un pico, junto a un cronómetro, para el tiempo de respuesta" wide={true}> %}
### Un ejemplo: un equipo de plataforma

Un equipo de plataforma eligió sus primeros SLI. Enumeró lo más importante que sus usuarios quieren hacer:

- crear entornos sandbox en la plataforma;
- incorporar nuevas aplicaciones con facilidad;
- saber cómo van sus aplicaciones;
- recibir un aviso cuando un problema afecta a sus aplicaciones o usuarios;
- depurar problemas en vivo, y acceder a logs y métricas cuando hay un problema;
- escalar las aplicaciones automáticamente bajo carga.

Eligió un recorrido: **incorporar nuevas aplicaciones con facilidad**, usando el portal de autoservicio. El usuario inicia sesión con su cuenta de la empresa, va a la página de incorporación y rellena un formulario con los datos de la aplicación.

Para los usuarios, "bueno" en este recorrido significa que el portal está siempre disponible, les deja entrar cuando dan las credenciales correctas y responde lo bastante rápido. Los componentes implicados son el navegador que muestra el portal, el portal que se ejecuta en la plataforma, el servicio de autenticación que comprueba las credenciales del usuario y los servicios de la plataforma que inician la incorporación.

El equipo definió dos SLI:

- el porcentaje de peticiones correctas (peticiones que no devuelven un error del servidor, un código de estado 5xx);
- la parte de las peticiones que el portal responde en menos de 5 segundos.

Midieron lo más cerca posible del usuario, y construyeron un panel que muestra la calidad de su servicio.
{% </example> %}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de los Indicadores de nivel de servicio con tu equipo, clientes o partes interesadas.

- [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) {{ <en /> }}, con una sección sobre indicadores, en el libro Site Reliability Engineering de Google
- [Best practices for setting SLOs and SLIs for modern, complex systems](https://newrelic.com/blog/observability/best-practices-for-setting-slos-and-slis-for-modern-complex-systems) {{ <en /> }} en el blog de New Relic
- [Picking good SLIs](https://github.com/operate-first/sre/blob/main/picking_good_slis.md) {{ <en /> }} de Operate First
- [Observabilidad](/es/practice/observability/)
