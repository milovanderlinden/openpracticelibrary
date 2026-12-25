---
title: Revisión de código (Code Review)
template: practice.html
lang: es
date: '2020-08-12T20:44:12.964000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Mejora la calidad y comparte conocimiento mediante la colaboración y la revisión entre pares.
  authors:
  - mabulgu
  - milovanderlinden
  contributors:
  - author: mabulgu
    date: '2020-08-12'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - learn
  mobiusTag: delivery
  icon: /images/code-review-illustration.webp
  jumbotronAlt: Un cambio de código en una ventana de editor, con las líneas eliminadas en naranja y las añadidas en verde. Dos comentarios de revisión señalan las líneas cambiadas, dos revisores están al lado, y una marca verde aprueba el cambio
  people: 2+
  time: 10-60 min
  difficulty: easy
  participants:
  - Desarrolladores y desarrolladoras
---
## Introducción

La revisión de código es una actividad de aseguramiento de la calidad del software en la que alguien que no es el autor revisa un fragmento de código antes de que pase a formar parte del producto. Quien revisa lee el cambio, hace preguntas y sugiere mejoras; quien lo escribió responde y mejora el código. Juntos se aseguran de que el código está limpio, hace lo que debe y lo puede entender la próxima persona desarrolladora que se lo encuentre.

La revisión de código tiene muchas formas: desde un vistazo de diez minutos a la corrección de un error, hasta una pull request en GitHub o GitLab, o una reunión en la que el equipo recorre el código junto. La [programación en pareja](/es/practice/pair-programming/) y la [programación en grupo](/es/practice/mob-programming/) también son formas de revisión de código, en las que el código se revisa mientras se escribe.

## ¿Por qué?

- **Propiedad colectiva del código.** El beneficio más importante de la revisión de código es la [propiedad colectiva del código](https://wiki.c2.com/?CollectiveCodeOwnership) {{ <en /> }}, una idea de [eXtreme Programming (XP)](http://www.extremeprogramming.org/) {{ <en /> }}: el [código](https://martinfowler.com/bliki/CodeOwnership.html) {{ <en /> }} no pertenece a nadie en particular, sino al equipo. Todo el mundo puede acceder a todo y cambiarlo, porque más de una persona conoce cada parte.
- **Detecta los problemas pronto.** Un problema encontrado en la revisión es más barato de corregir que uno encontrado en las pruebas, o por un usuario. En su libro [Code Complete](https://learning.oreilly.com/library/view/code-complete-second/0735619670/) {{ <en /> }}, Steve McConnell lo explica así:

  > Una parte de la gestión de un proceso de ingeniería de software consiste en detectar los problemas en la etapa de "menor valor", es decir, en el momento en que se ha hecho la menor inversión y en que los problemas cuestan menos de corregir. Para lograrlo, los desarrolladores usan "puertas de calidad", pruebas o revisiones periódicas que determinan si la calidad del producto en una etapa es suficiente para pasar a la siguiente.

- **Programación sin ego.** Cuando revisar es lo normal, los errores también lo son, y es más fácil aceptarlos y corregirlos. Como dice Jeff Atwood, ["no importa cuánto 'karate' sepas, siempre habrá alguien que sepa más"](https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/) {{ <en /> }}. Y cuando quien revisa sabe menos que quien escribió el código, la revisión pide respeto y paciencia.
- **Comparte conocimiento.** Las revisiones extienden el conocimiento del código y del sistema por el equipo, y son una forma natural de mentorizar a las personas que acaban de llegar.
- **Y más.** Mejor código, menos defectos, personas motivadas al contribuir y, a largo plazo, mejores estimaciones.

## En la práctica

### En qué fijarse

{% <steps> %}
- **Código limpio:** ¿Está el código [limpio](https://learning.oreilly.com/library/view/clean-code/9780136083238/) {{ <en /> }}?
- **Diseño:** ¿Está bien diseñado el código, y es adecuado para tu sistema?
- **Funcionalidad:** ¿Se comporta el código como pretendía quien lo escribió? ¿Es el comportamiento correcto para los usuarios? Mirando los requisitos, ¿están todos los casos completamente implementados?
- **Complejidad:** ¿Podría ser más sencillo? ¿Entendería y usaría otra persona este código con facilidad si se lo encuentra en el futuro? Como escribe Martin Fowler en [Refactoring: Improving the Design of Existing Code](https://learning.oreilly.com/library/view/refactoring-improving-the/9780134757681/) {{ <en /> }}:

  > Cualquier tonto puede escribir código que un ordenador entienda. Los buenos programadores escriben código que los humanos pueden entender.

- **Pruebas:** ¿Tiene el código pruebas automatizadas correctas y bien diseñadas? ¿Son suficientes las nuevas pruebas para el nuevo código? ¿Hay que cambiar pruebas existentes por el cambio en el código?
- **Nombres:** ¿Se han elegido nombres claros para variables, clases, métodos, etc.?
- **Comentarios:** ¿Son los comentarios claros y útiles?
- **Estilo:** ¿Sigue el código las guías de estilo existentes?
- **Documentación:** ¿Se ha actualizado también la documentación relevante?
{% </steps> %}

### Tipos de revisión

Las revisiones de código se pueden dividir en tres tipos, según cuánto duran y para qué sirven.

{% <stages count={3}> %}
{% <stage img="/images/code-review-inspection.webp" label="Inspección"> %}
Una revisión larga de una hora, con moderación.
{% </stage> %}
{% <stage img="/images/code-review-walkthrough.webp" label="Recorrido"> %}
Una reunión de trabajo para explicar y enseñar.
{% </stage> %}
{% <stage img="/images/code-review-short.webp" label="Revisión corta"> %}
Unos diez minutos, para un cambio pequeño.
{% </stage> %}
{% </stages> %}

- **Las inspecciones** son revisiones largas de una hora más o menos. Una tercera persona puede unirse para moderar y guiar la revisión. Vigila el reloj: después de una hora, la atención al detalle suele bajar.
- **Los recorridos** (walkthroughs) llevan mucho menos tiempo, y a menudo se convierten en una reunión de trabajo. Son una buena ocasión para que las personas con más experiencia expliquen conceptos a quienes programan desde hace menos tiempo.
- **Las revisiones cortas** duran unos diez minutos, para cambios pequeños como correcciones de errores y de versiones.

### Revisar una pull request

La forma más habitual de revisar código hoy es la pull request (en GitLab se llama merge request).

{% <stages> %}
{% <stage img="/images/code-review-open.webp" label="1 · Abrir"> %}
Propón el cambio desde una rama.
{% </stage> %}
{% <stage img="/images/code-review-review.webp" label="2 · Revisar"> %}
Comenta las líneas que importan.
{% </stage> %}
{% <stage img="/images/code-review-discuss.webp" label="3 · Discutir"> %}
Responde, mejora y vuelve a subir.
{% </stage> %}
{% <stage img="/images/code-review-merge.webp" label="4 · Fusionar"> %}
Aprueba, y fusiona con la línea principal.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Abre la pull request.** Quien escribió el cambio describe qué hace y por qué, y pide a una o más personas que lo revisen. Mantén el cambio pequeño: una pull request pequeña recibe una revisión mejor, y antes.
2. **Revisa.** Quienes revisan leen el cambio con las preguntas de arriba en mente, y comentan líneas concretas. También pueden ejecutar el código, o mirar los resultados de las pruebas automatizadas.
3. **Discute.** Quien escribió el cambio responde a los comentarios, y mejora el código donde haga falta. Si la discusión va y viene demasiadas veces, habla en lugar de escribir.
4. **Aprueba y fusiona.** Cuando quienes revisan están conformes, aprueban el cambio, y se fusiona con la línea principal.
{% </steps> %}

{% <example img="/images/code-review-comment.webp" alt="Un ejemplo de comentario de revisión. Se resalta una función con tres if anidados. Quien revisa escribe: Sugerencia: ¿podríamos devolver antes aquí? Con tres if anidados, cada mensaje de error queda lejos de la comprobación a la que pertenece, y es fácil olvidar un caso. Quien escribió el código responde: Buena idea, lo he cambiado. Así también es más fácil añadir la comprobación del nombre de usuario que todavía falta. Una marca verde aprueba el cambio" wide={true}> %}
#### Un comentario que ayuda

Un ejemplo de comentario de revisión en una pull request. Quien revisa es concreto, explica *por qué* el cambio ayudaría, y lo plantea como sugerencia. El comentario trata del código, no de la persona que lo escribió.
{% </example> %}

### Revisiones sin ego

Una revisión solo funciona cuando las personas se sienten seguras al someter su código a revisión. Como escribe Jeff Atwood en [The Ten Commandments of Ego-less Programming](https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/) {{ <en /> }}:

> **No eres tu código.** Recuerda que todo el sentido de una revisión es encontrar problemas, y se encontrarán problemas. No te lo tomes como algo personal cuando aparezca uno.

- **Si revisas,** comenta el código, no a la persona. Haz preguntas en lugar de dar órdenes, explica tu razonamiento, y menciona también lo que está bien.
- **Si escribiste el código,** no te lo tomes como algo personal. Cada comentario es una oportunidad de aprender, y quien revisa está de tu lado.

### ¿Qué técnica?

{% <example img="/images/code-review-efficiency.webp" alt="Técnicas de revisión de código ordenadas de mayor a menor eficiencia: programación en grupo y en pareja, donde el código se revisa mientras se escribe; después las pull requests, la técnica más eficiente tras escribir el código; después las sesiones de revisión de código, por encima del hombro, el compañero de código, y mediante herramientas de revisión"> %}
#### De mayor a menor eficiencia

La [programación en grupo](/es/practice/mob-programming/), la [programación en pareja](/es/practice/pair-programming/) y variantes como la [programación ping-pong](/practice/ping-pong-programming/) {{ <en /> }} también te dan los beneficios de la revisión de código. La diferencia es que quien revisa se sienta a tu lado, y revisa tu código mientras lo escribes. Por eso son las técnicas más eficientes.

De las técnicas en las que el código se revisa después de escribirlo, las pull requests son las más eficientes. Por eso se usan tanto en plataformas como GitHub y GitLab.

<p class="practice-credit">Basado en <a href="https://speakerdeck.com/lemiorhan/10-faulty-behaviors-of-code-review?slide=7">10 Faulty Behaviors of Code Review</a> de Lemi Orhan Ergin</p>
{% </example> %}

## Medios

{{ <youtube id="1Ge__2Yx_XQ" lang="es" /> }}

## Enlaces que nos encantan

Estos enlaces te ayudan a profundizar en la práctica de la revisión de código con tu equipo, clientes o partes interesadas.

- [Wikiwand: Code Review](https://www.wikiwand.com/en/Code_review) {{ <en /> }}
- [10 Faulty Behaviors of Code Review](https://speakerdeck.com/lemiorhan/10-faulty-behaviors-of-code-review) {{ <en /> }}
- [Crafting Better Code Reviews](https://dev.to/vaidehijoshi/crafting-better-code-reviews) {{ <en /> }}
- [Google Engineering Practices: Code Review](https://google.github.io/eng-practices/review/) {{ <en /> }}
- [Atlassian's Code Reviews](https://www.atlassian.com/agile/software-development/code-reviews) {{ <en /> }}
- [9 Best Practices for Code Review](https://www.perforce.com/blog/qac/9-best-practices-for-code-review) {{ <en /> }}
- [Code Review Best Practices](https://medium.com/palantir/code-review-best-practices-19e02780015f) {{ <en /> }}
- [The Ten Commandments of Ego-less Programming](https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/) {{ <en /> }}
