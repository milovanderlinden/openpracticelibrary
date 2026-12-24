---
title: Tormenta de eventos
template: practice.html
lang: es
date: '2021-09-15T15:44:53.892000+00:00'
updated: '2026-12-22'
aliases:
- /practice/event-storming-tormenta-de-eventos/
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Un método rápido e interactivo de descubrir los procesos de negocio.
  authors:
  - maggieperera
  - sdstolworthy
  - milovanderlinden
  contributors:
  - author: maggieperera
    date: '2021-09-15'
  - author: sdstolworthy
    date: '2021-09-15'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - value
  mobiusTag: discovery
  icon: /images/event-storming-illustration.webp
  jumbotronAlt: Una pared de papel dibujada con una fila de notas adhesivas naranjas a lo largo de una línea de tiempo discontinua. Encima, notas azules, moradas, verdes y amarillas pequeñas, y un rombo rosa. Debajo, dos notas amarillas grandes, cada una dentro de un límite discontinuo
  participants:
  - Facilitador o facilitadora
  - Product Owner
  - Diseño de experiencia de usuario
  - Analistas
  - Desarrolladores
  - Testers
  - Seguridad
  - Operaciones e infraestructura
  area: discovery-loop-outcomes
  people: 5+
  time: 4 horas o más
  perspectives:
  - domain-driven-design
  difficulty: hard
---

## Introducción

El Event Storming, o tormenta de eventos, es una manera rápida e interactiva de descubrir y diseñar procesos de negocio en conjunto. Alberto Brandolini lo [presentó en su blog en 2013](http://ziobrando.blogspot.com/2013/11/introducing-event-storming.html). Personas del negocio y de ingeniería se ponen juntas frente a una pared larga y, con notas adhesivas, trazan todo lo que pasa en un proceso como eventos en una línea de tiempo.

Al final de una tormenta de eventos tienes:

- Un entendimiento compartido del proceso de negocio que se va a tratar en el proyecto, que incluye:
  - los pasos que están dentro o fuera del alcance;
  - los usuarios involucrados en el proceso;
  - un inventario inicial de las pantallas de la interfaz de usuario;
  - un inventario inicial de [agregados](https://martinfowler.com/bliki/DDD_Aggregate.html): grupos de objetos que van juntos y cambian juntos.
- Un modelo físico en la pared, que después puedes pasar a un formato digital.

<div class="practice-example practice-example--wide">
<img src="/images/event-storming-key.webp" alt="Ocho notas adhesivas, cada una con un símbolo blanco: una nota naranja con un rayo, una azul con un signo de exclamación, una amarilla pequeña con una persona, una amarilla ancha con una caja, una morada con un engranaje, una verde con una pantalla, una rosa ancha con un enchufe y una magenta girada sobre una esquina con un signo de interrogación" loading="lazy">
<div>

#### Los colores

Cada tipo de nota adhesiva tiene su propio color:

- **Eventos** (naranja): algo que pasó y que le importa al negocio, escrito en pasado, como "boleto comprado".
- **Comandos** (azul): una acción o decisión que provoca un evento, como "comprar boleto".
- **Actores** (amarillo pequeño): la persona que da el comando.
- **Agregados** (amarillo grande): lo que recibe el comando y produce el evento.
- **Políticas** (morado): reglas que reaccionan a un evento con un nuevo comando: "cada vez que pase esto, haz aquello".
- **Modelos de lectura** (verde): la información que alguien necesita para tomar una decisión.
- **Sistemas externos** (rosa grande): servicios fuera de tu propio sistema, como un proveedor de pagos.
- **Puntos calientes** (magenta, girado sobre una esquina): preguntas, problemas, suposiciones y desacuerdos.

</div>
</div>

<div class="practice-example">
<img src="/images/eventstorm-key.webp" alt="Una foto de cuatro carteles hechos a mano en una pared que explican la leyenda de una tormenta de eventos: preguntas, comandos, actores, eventos, sistemas externos y modelos de lectura, cada uno con notas adhesivas de su color" loading="lazy">
<div>

#### Pon la leyenda en la pared

Cuelga una leyenda junto a la pared, como estos carteles hechos a mano, para que todos vean qué significa cada color mientras trabajan.

</div>
</div>

## ¿Por qué?

- **Es rápido, y divertido.** Es mucho más rápido que las maneras tradicionales de modelar procesos. Te vas a sorprender de lo mucho que logras en tan poco tiempo.
- **Crea un lenguaje común.** El negocio y la ingeniería describen el proceso con las mismas palabras.
- **Fija el alcance.** Muestra con claridad dónde están los límites del proceso y del proyecto.
- **Es iterativo.** Los facilitadores pueden agregar detalle sesión por sesión sin agotar a los participantes, escoger quién participa en cada sesión y dar descansos. Una tormenta de eventos cansa.
- **Hace las preguntas importantes temprano.** Las preguntas sobre la experiencia del usuario surgen al inicio de la ideación, no durante la construcción.
- **Muestra el panorama general.** Los detalles de implementación se ponen en el contexto del proceso de negocio.
- **Es una forma eficaz de empezar con [Domain Driven Design](/blog/domain-driven-design/).** Los agregados y los límites que encuentras son un buen punto de partida para el diseño del sistema.

## En la práctica

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/event-storming-explore.webp" alt="" loading="lazy">
<p class="practice-stage__label">Explorar</p>

Cada quien escribe los eventos que conoce en notas naranjas y los pone en la pared.

</div>
<div class="practice-stage">
<img src="/images/event-storming-timeline.webp" alt="" loading="lazy">
<p class="practice-stage__label">Línea de tiempo</p>

Ordena los eventos y quita los duplicados. Empieza con el caso ideal.

</div>
<div class="practice-stage">
<img src="/images/event-storming-hotspots.webp" alt="" loading="lazy">
<p class="practice-stage__label">Puntos calientes</p>

Marca las preguntas, los problemas y los desacuerdos.

</div>
<div class="practice-stage">
<img src="/images/event-storming-commands.webp" alt="" loading="lazy">
<p class="practice-stage__label">Comandos y actores</p>

Agrega quién hace qué para provocar cada evento, y los datos que necesita.

</div>
<div class="practice-stage">
<img src="/images/event-storming-aggregates.webp" alt="" loading="lazy">
<p class="practice-stage__label">Agregados</p>

Agrupa lo que va junto y dibuja los límites.

</div>
</div>

<div class="practice-steps">

1. **Describe el proceso de negocio.** El equipo del negocio describe el proceso desde la perspectiva de los usuarios. La mejor manera de empezar es con el "caso ideal", en el que el usuario logra su objetivo.
2. **Nombra los datos.** El equipo del negocio también identifica qué datos se requieren para lograr ese caso.
3. **Suma a ingeniería.** Una vez definido el proceso, el equipo de ingeniería se une y agrega detalles en forma de eventos, datos e interfaces de usuario. Así se crea una comprensión compartida de lo que se requiere.
4. **Encuentra los servicios.** El arquitecto agrupa los objetos comunes para definir los microservicios que hay que desarrollar.

</div>

<div class="practice-example practice-example--wide">
<img src="/images/eventstorm.webp" alt="Una foto de una pared negra larga, cubierta de punta a punta con cientos de notas adhesivas naranjas, amarillas, azules, rosas y blancas en filas, con líneas de gis entre los grupos. Un hombre está de pie en el extremo derecho de la pared" loading="lazy">
<div>

#### Una tormenta de eventos real

Una tormenta de eventos terminada puede cubrir una pared entera. Los eventos naranjas van en línea de izquierda a derecha, con los comandos, los actores, los datos y los puntos calientes alrededor, y líneas de gis alrededor de los grupos que van juntos.

</div>
</div>

### Materiales requeridos

<div class="practice-example">
<img src="/images/event-storming-materials.webp" alt="Un rollo de papel que se desenrolla, dos notas adhesivas anchas en naranja y azul, cuatro notas cuadradas pequeñas en amarillo, morado, verde y magenta, y tres marcadores" loading="lazy">
<div>

#### Materiales

- Un rollo de papel para dibujar. Sin el papel, las notas adhesivas suelen caerse de la pared.
- Notas adhesivas anchas de 2 colores distintos.
- Notas adhesivas pequeñas de 4 colores distintos.
- Marcadores permanentes.
- Marcadores para pizarrón o lápices de carbón, para agregar líneas, flechas y notas.

</div>
</div>

### Sesiones remotas

<div class="practice-example">
<img src="/images/event-storming-remote.webp" alt="Una computadora portátil que muestra un pizarrón virtual con notas adhesivas naranjas, azules, amarillas y verdes, y dos pequeños recuadros de video de participantes" loading="lazy">
<div>

#### Sugerencias para las sesiones remotas

- Deben asistir personas de todas las áreas de experiencia, pero limita el número total de participantes: si asiste demasiada gente a una sesión remota, la comunicación se vuelve difícil.
- Una tormenta de eventos puede tomar mucho tiempo, según la complejidad del caso. Planea varias sesiones remotas con descansos en cada una, y avisa a los participantes de antemano.
- Si el Event Storming es nuevo para los participantes, compárteles recursos de referencia, como esta página, y ejemplos de tormentas de eventos terminadas. También puedes hacer una sesión para presentar el proceso.
- Prepara un pizarrón virtual con un espacio reservado para la tormenta de eventos. Puedes fijar un ejemplo terminado, para que los participantes vean el objetivo de su trabajo.
- Si se conoce lo suficiente del caso, prepara un bosquejo de antemano para ahorrar tiempo y dar un punto de partida. Explica que el bosquejo es solo un comienzo y que todo puede cambiar durante la sesión.
- Invita a los participantes a usar sus cámaras cuando sea posible. Así la comunicación es más fácil y natural.
- Haz preguntas abiertas y deja espacio para el silencio, para que todos participen.
- Esfuérzate para que todos participen: en una sesión remota es fácil perder el enfoque, y probablemente tengas que fomentar el diálogo.
- Idealmente, todos pueden trabajar en el pizarrón virtual. Si la técnica es nueva para los participantes, los facilitadores pueden mover las notas al principio.
- Repasa la tormenta de eventos con regularidad, quizá más que en persona, para que todos la comprendan y tengan la oportunidad de contribuir.
- Para tormentas de eventos grandes, divide a los participantes en grupos que trabajen en partes distintas. Reúnanse como grupo completo con regularidad para ponerse al tanto, y turnen las áreas entre los grupos.

</div>
</div>

## Enlaces que nos encantan

- [Alberto Brandolini: Introducing Event Storming](http://ziobrando.blogspot.com/2013/11/introducing-event-storming.html) (en inglés)
- [EventStorming.com](https://www.eventstorming.com/) (en inglés)
- [Martin Fowler: DDD Aggregate](https://martinfowler.com/bliki/DDD_Aggregate.html) (en inglés)
