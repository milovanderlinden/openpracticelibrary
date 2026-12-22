---
title: Event Modeling
template: practice.html
lang: en
date: '2019-09-30T16:02:56.547000+00:00'
updated: '2026-12-22'
extra:
  subtitle: To model Event-Driven Software Systems
  authors:
  - pcarney8
  - milovanderlinden
  contributors:
  - author: pcarney8
    date: '2019-09-30'
  - author: milovanderlinden
    date: '2026-12-22'
  area: discovery-loop-outcomes
  tags:
  - value
  perspectives: []
  icon: /images/event-modeling-illustration.webp
  jumbotronAlt: A drawn event model. Along the top, wireframes of screens and a gear. Below them a timeline arrow, with blue and green sticky notes under it and a row of orange sticky notes at the bottom, joined by lines
  people: 1+
  time: 1 afternoon
  difficulty: easy
  participants:
  - Programmers
  - Product Owners
  - Testers
  - Customer Support
  - Sales
  - Directors and Owners
  mobiusTag: discovery
---

## Introduction

Event Modeling is a way to draw a blueprint of an information system of any size. Adam Dymitruk [introduced it in 2019](https://eventmodeling.org/posts/what-is-event-modeling/). The blueprint tells the story of the system along a timeline, from left to right and without branches, in a way that people in every role can follow: developers, testers, designers, product owners, support and management.

You build it with sticky notes on a wall or an online whiteboard. It uses only three kinds of sticky notes, plus wireframes of the screens.

<div class="practice-example practice-example--wide">
<img src="/images/event-modeling-blocks.webp" alt="A wireframe of a screen at the top, with an arrow down to a blue sticky note, then an orange sticky note, then a green sticky note. A curved arrow leads from the green note back to the screen. A gear at the top right also points to the blue note" loading="lazy">
<div>

#### The building blocks

- **Wireframes** across the top show what each person sees. A gear stands for automation: something the system does behind the scenes, such as taking a payment.
- **Commands** (blue) are the intention to change the system, such as "book room". They show what the user can do.
- **Events** (orange) are facts the system stores, in the past tense, such as "room booked".
- **Views** (green), also called read models, show the user what the system knows, such as a calendar of free rooms. They feed the next screen.

</div>
</div>

<div class="practice-example practice-example--wide">
<img src="/images/event-modeling-patterns.webp" alt="Four cards. Top left: a screen, a blue command and an orange event. Top right: two orange events feeding a green view, which feeds a screen with a calendar. Bottom left: four grey notes from outside feeding a green view, which produces an orange event. Bottom right: an orange event feeding a green to-do view, read by a gear, which sends a blue command that produces an orange event" loading="lazy">
<div>

#### Four patterns

Almost any system can be described with four patterns:

- **State change:** a screen sends a command, and the command stores an event.
- **State view:** events update a view, and the view informs a screen.
- **Translation:** information from an outside system is translated into events that mean something to you. A stream of GPS coordinates becomes "guest left hotel".
- **Automation:** a process reads a to-do list (a view), sends a command for each item, for example to a payment provider, and stores the reply as an event.

</div>
</div>

## Why?

- **Everyone understands it.** A story on a timeline, with screens and a few colours, takes minutes to explain. People learn the rest by doing it together.
- **It shows the whole system.** You can follow every field from the screen where it is entered, through the events that store it, to the view or report where it ends up. If information has no origin or no destination, you see it straight away.
- **It links design and build.** The blueprint ties the user experience to how data is stored, so designers and developers work from the same picture.
- **It breaks work into small pieces.** Each command or view, with its scenarios, is a small slice of work that a team can estimate and build on its own.
- **It helps divide ownership.** Grouping the events into swimlanes shows which parts of the system separate teams can own.

## In practice

Event Modeling is done in seven steps, with representatives of every role in the room.

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/event-modeling-brainstorm.webp" alt="" loading="lazy">
<p class="practice-stage__label">1. Brainstorm</p>

Explain the goal, then write down every event you can think of. Only things that change the system count.

</div>
<div class="practice-stage">
<img src="/images/event-modeling-plot.webp" alt="" loading="lazy">
<p class="practice-stage__label">2. The plot</p>

Arrange the events on a timeline into a plausible story, and check together that the order makes sense.

</div>
<div class="practice-stage">
<img src="/images/event-modeling-storyboard.webp" alt="" loading="lazy">
<p class="practice-stage__label">3. Storyboard</p>

Add wireframes above the timeline, with every field, in a swimlane per type of user.

</div>
<div class="practice-stage">
<img src="/images/event-modeling-inputs.webp" alt="" loading="lazy">
<p class="practice-stage__label">4. Inputs</p>

Link each screen to the events it causes with a blue command.

</div>
<div class="practice-stage">
<img src="/images/event-modeling-outputs.webp" alt="" loading="lazy">
<p class="practice-stage__label">5. Outputs</p>

Link events back to screens with green views.

</div>
<div class="practice-stage">
<img src="/images/event-modeling-conway.webp" alt="" loading="lazy">
<p class="practice-stage__label">6. Conway's law</p>

Group the events into swimlanes that separate teams can own.

</div>
<div class="practice-stage">
<img src="/images/event-modeling-scenarios.webp" alt="" loading="lazy">
<p class="practice-stage__label">7. Scenarios</p>

Write given, when, then scenarios for each command and each view.

</div>
</div>

Imagine the system already exists, and ask: what facts did it store as time went by? In a brainstorm, people often name things like "guest viewed the calendar". Put those aside: viewing something changes nothing, so it isn't an event.

Keep one screen per moment on the timeline. Every change of state gets its own vertical slice of the blueprint, so screens are never stacked on top of each other. If an alternative flow is important, add it as a separate flow.

<div class="practice-example">
<img src="/images/event-modeling-lanes.webp" alt="A timeline arrow across the top. Below it three coloured swimlanes, blue, green and orange, each with a group of people at the left and orange events placed along the lane" loading="lazy">
<div>

#### Swimlanes for teams

Once you know how information gets in and out of the system, group the events into swimlanes, such as inventory, payment and authentication. Each lane is a part of the system that one team can own. This puts you in control of how the system is divided, instead of letting it follow from how the teams happen to be organised. That is Conway's law: systems tend to mirror the structure of the organisation that builds them.

</div>
</div>

<div class="practice-example">
<img src="/images/event-modeling-gwt.webp" alt="Three rows. A dark blue circle with two orange events next to it, an orange circle with an arrow and a blue command, and a green circle with a tick and an orange event. A dashed line joins the three circles" loading="lazy">
<div>

#### Given, when, then

Each scenario belongs to exactly one command or one view:

- **Command:** given these events, when this command is sent, then this event is stored, or the command is refused. For example: given a guest has registered, when they book a room, then the room is booked.
- **View:** given these events, then the view shows this. A view can't refuse an event.
- **Automation:** given this to-do list, when the command is sent for each item, then these events come back.

Write them together, quickly, while people from different roles review them. This replaces writing user stories alone in a text document. The style is the same as in [Behaviour Driven Development](/practice/behavior-driven-development/).

</div>
</div>

Finish with a completeness check: every field needs an origin and a destination, and the events must carry the fields to get it there. The result is a set of very small projects, one per command or view with its scenarios.

Event Modeling fits well with [Event Storming](/practice/event-storming/), [Domain Storytelling](/practice/domain-storytelling/) and the ideas of [Domain Driven Design](/blog/domain-driven-design/).

## Links we love

Check out these great links which can help you dive a little deeper into running the Event Modeling practice with your team, customers or stakeholders.

- [Event Storming](/practice/event-storming/)
- [Domain Driven Design](/blog/domain-driven-design/)
- [eventmodeling.org](https://eventmodeling.org/)
- [Adam Dymitruk: Event Modeling: What is it?](https://eventmodeling.org/posts/what-is-event-modeling/)
