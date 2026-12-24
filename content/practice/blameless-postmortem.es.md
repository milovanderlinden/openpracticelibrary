---
title: Postmortem sin culpables
template: practice.html
lang: es
date: '2022-03-22T11:10:08.413000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Convierte un incidente en una inversión en fiabilidad futura
  authors:
  - jfilipcz
  - milovanderlinden
  contributors:
  - author: jfilipcz
    date: '2022-03-22'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - learn
  mobiusTag: delivery
  icon: /images/blameless-postmortem-illustration.webp
  jumbotronAlt: Un equipo sentado a una mesa mira la línea temporal de un incidente, que va de una alerta, pasando por la investigación y las correcciones, hasta una marca de verificación verde
  participants: []
---

## Introducción

Algo se rompió. Los servicios cayeron, la gente trabajó duro para arreglarlo y ahora todo vuelve a funcionar. ¿Qué haces ahora? Un postmortem sin culpables convierte el incidente en una inversión en fiabilidad futura.

Es una práctica para evaluar un incidente o una caída a posteriori: su línea temporal, las condiciones del entorno y todos los factores que llevaron a él. También analiza cómo influyó la organización en lo que hizo la gente antes, durante y después de la caída. Participantes y partes interesadas ven rápidamente qué factores contribuyeron más al incidente. Y sirve para aprender: quienes participan adquieren una experiencia en profundidad, y el resumen del postmortem se puede compartir con todas las personas interesadas.

Un postmortem puede verse como la evolución de un análisis de causa raíz (Root Cause Analysis, RCA), que hacen casi todas las grandes organizaciones de soporte de TI. La gran diferencia es la forma de llevarlo a cabo. Un postmortem sin culpables no solo establece la causa raíz: se asegura de que por el camino no se emita ningún juicio dañino. A menudo es también menos formal, para que la historia real vaya antes que la documentación.

> "Nuestro trabajo no es señalar con el dedo a una ingeniera o un ingeniero con la mala suerte de aplicar un archivo de configuración equivocado, nuestro trabajo es averiguar por qué eligió el equivocado y qué podemos hacer, personalmente y como organización, para evitarlo en el futuro."

## ¿Por qué?

- **Entender lo que pasó de verdad.** Identifica los factores que llevaron al incidente y los que afectaron a su línea temporal, para bien o para mal.
- **Mejorar la comunicación,** dentro del equipo y entre todos los equipos que participaron en la respuesta al incidente. Si podemos hablar abiertamente de los fallos, podemos hablar de cualquier cosa.
- **Hacer que fallar sea seguro.** Fomenta una cultura en la que está bien fallar, y aprender de ello.

## En la práctica

Un buen postmortem sin culpables se apoya en dos pilares: **información** sobre el incidente y **seguridad psicológica** para todas las personas participantes, para que puedan hablar con franqueza.

{% <stages> %}
{% <stage img="/images/blameless-postmortem-gather.webp" label="1 · Recopilar"> %}
Asegura los hechos: tickets, informes y cada acción realizada, con su resultado y la hora.
{% </stage> %}
{% <stage img="/images/blameless-postmortem-safety.webp" label="2 · Preparar el terreno"> %}
Acordad que el objetivo es aprender, no culpar. Todo el mundo actuó con la mejor intención.
{% </stage> %}
{% <stage img="/images/blameless-postmortem-timeline.webp" label="3 · Recorrer la línea temporal"> %}
Repasad el incidente paso a paso y comentad cada acción.
{% </stage> %}
{% <stage img="/images/blameless-postmortem-act.webp" label="4 · Actuar y compartir"> %}
Plantead acciones, escribid un resumen breve y haced seguimiento.
{% </stage> %}
{% </stages> %}

### Recopila la información

Asegura tanta información como puedas antes de la reunión: tickets del incidente, informes y, sobre todo, una lista de las acciones realizadas para mitigar y resolver el incidente. Sea cual sea la forma de ese registro de acciones, asegúrate de que recoge qué se hizo, preferiblemente cuál fue el resultado, y cuándo. El orden de las acciones y los resultados suele ser clave para ver el panorama general.

Identifica a todas las partes que participaron en la respuesta al incidente y asegúrate de que todas están representadas. Puede que algunas partes interesadas clave del negocio quieran unirse. Se recomienda encarecidamente que no participen en el postmortem en sí, porque su presencia puede impedir que otras personas hablen con libertad. Implícalas cuando el personal de ingeniería sénior haya redactado el postmortem y revisado su exactitud.

### Prepara el terreno

Fija las expectativas antes de la reunión: un postmortem no consiste en buscar culpables, sino en ver qué fue bien y qué fue mal. Las conclusiones deben ser respetuosas y centrarse solo en acciones concretas. Si hay desacuerdo sobre una acción realizada, explica en detalle el motivo del desacuerdo y presenta un enfoque alternativo.

Un postmortem sin culpables parte de que todo el mundo actuó con la mejor intención, con la información que tenía en ese momento. Reconoce que las cosas fallan y que los seres humanos cometen errores. Por eso es responsabilidad de la organización tener en cuenta y prepararse para los fallos y los errores: el propósito explícito de un postmortem es ayudar a la organización a mejorar.

### Recorre la línea temporal

Cuando todo el mundo acepta estas reglas, la información está asegurada y todas las partes están representadas, ya podéis hacer la reunión. Seguid la línea temporal del incidente: cómo se detectó, qué acciones se tomaron, etcétera. Piensa en un juego de rol, con el registro de acciones como guion. Comentad si todas las personas necesarias para la resolución se implicaron a tiempo, y cualquier otra cosa que importara para la respuesta.

Ten en cuenta el contexto de cada acción y la información disponible en el momento en que se tomó. Usa también lo que ahora sabéis para elegir mejores caminos en el futuro. Comentad cada acción importante con tres preguntas:

- *¿Qué llevó a realizar la acción?*
- *¿El resultado fue positivo o negativo?*
- *¿Qué podríamos hacer de otra forma, sabiendo el resultado?*

{% <example img="/images/blameless-postmortem-five-whys.webp" alt="Cinco porqués de un incidente en el que la tienda online estuvo caída 40 minutos. ¿Por qué? La base de datos se quedó sin espacio en disco. ¿Por qué? Los archivos de registro antiguos nunca se limpiaban. ¿Por qué? La tarea de limpieza se desactivó durante una migración. ¿Por qué? Nadie se dio cuenta, porque la tarea no tenía monitorización. ¿Por qué? Nuestra lista de comprobación para migraciones no incluye las tareas en segundo plano. Acción: añadir las tareas en segundo plano y su monitorización a la lista de comprobación para migraciones" wide={true}> %}
#### Profundiza con los cinco porqués

Para pasar de lo que ocurrió a por qué pudo ocurrir, pregunta [por qué](/es/practice/five-whys-5-whys/) varias veces seguidas. Fíjate en dónde termina este ejemplo: no en una persona que olvidó algo, sino en un proceso que la organización puede mejorar.
{% </example> %}

### Actúa y comparte

La conversación puede sacar a la luz problemas pequeños y grandes. Cuando el grupo coincide en que algo afectó a la respuesta al incidente, positiva o negativamente, hablad de cómo remediarlo y cread una acción para hacerle seguimiento. Mantén la mente abierta: algunas cosas se resuelven con medios técnicos, otras tienen que ver con los procedimientos. Todas ayudan a reducir el riesgo del próximo incidente.

Cierra la reunión cuando todas las personas participantes consideren que el incidente está explicado y bien entendido, y el resumen del postmortem esté preparado y aceptado por todos los presentes. El resumen para las partes interesadas y otras personas debe ser breve y preciso. Se centra en los hechos, deja de lado los factores personales y busca ayudar a otros a evitar los mismos errores.

Por último, pero no menos importante, asegúrate de que se hace seguimiento de las acciones. Nada impulsa más el próximo postmortem que saber que el anterior mejoró de verdad la forma de trabajar de la organización. Un postmortem es también una gran fuente de guiones para otra práctica: la [Wheel of Misfortune](/practice/wheel-of-misfortune/) {{ <en /> }}.

### Consejos para quien facilita

- **Da ejemplo,** y muestra el comportamiento que quieres ver en los demás.
- **Fomenta las frases en primera persona** ("yo") en lugar de las frases con "tú".
- **Ponte en su lugar:** busca las razones por las que una persona razonable, racional y decente actuaría así en esa situación.
- **Mantén el rumbo.** Si la reunión deriva hacia buscar culpables, recondúcela, aunque eso suponga hacer una pausa o terminar la reunión.
- **Reconoce a las personas participantes** por seguir el formato sin culpables.

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica del Postmortem sin culpables con tu equipo, clientes o partes interesadas.

- [Measuring Psychological Safety](/practice/measuring-psychological-safety/) {{ <en /> }}
- [Debriefing Facilitation Guide](https://extfiles.etsy.com/DebriefingFacilitationGuide.pdf) {{ <en /> }}
- [Wheel-of-Misfortune](/practice/wheel-of-misfortune/) {{ <en /> }}
- [Five Whys](/es/practice/five-whys-5-whys/)
