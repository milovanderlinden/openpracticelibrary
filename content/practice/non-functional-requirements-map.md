---
title: Non-Functional Requirements Map
template: practice.html
lang: en
date: '2020-06-29T13:16:54.534000+00:00'
updated: '2026-12-22'
extra:
  subtitle: A collaborative approach for capturing non-functional requirements
  authors:
  - adamclark
  - milovanderlinden
  contributors:
  - author: adamclark
    date: '2020-06-29'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - validate
  - discovery
  mobiusTag: discovery
  icon: /images/non-functional-requirements-map-illustration.webp
  jumbotronAlt: A drawn wheel of ten coloured segments, each with a white symbol such as arrows pointing outwards, a lightning bolt, a gear, an eye, a padlock, a shield, a headset, a flask, a circular arrow and a magnifying glass, with sticky notes placed on several segments
  participants:
  - Development team
  - Product owner
  - Architects and operations
  area: discovery-loop-outcomes
  people: 2+
  time: 30 minutes to 2 hours, depending on how complex the system is
  perspectives: []
  difficulty: moderate
---

## Introduction

The Non-Functional Requirements Map helps a team capture the non-functional requirements of what it is building: not *what* the system does, but *how well* it does it. Think of performance, security or how easy the system is to support. Practices that focus on features rarely bring these up.

The map is a wheel. Each segment is one area of non-functional requirements, and the group goes through the segments one by one. What you learned in other [discovery practices](/#discovery-loop-outcomes) can feed into it.

<div class="practice-example">
<img src="/images/non-functional-requirements-map.webp" alt="A wheel of ten coloured segments, labelled clockwise from the top: Scalability, Performance, Maintainability, Observability, Security, Reliability, Supportability, Testability, Reusability and Auditability" loading="lazy">
<div>

#### The canvas

The ten segments, clockwise from the top: scalability, performance, maintainability, observability, security, reliability, supportability, testability, reusability and auditability. Add or change segments when your system needs it.

</div>
</div>

## Why?

- **Shared understanding:** the team builds a common, visual view of the non-functional side of the system.
- **Nothing forgotten:** going through every segment brings up requirements that would otherwise be found late, or in production.
- **Clear follow-up:** at the end you know the key non-functional considerations, and where work is needed to meet them.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/non-functional-requirements-map-headings.webp" alt="" loading="lazy">
<p class="practice-stage__label">Explain</p>

Every segment.

</div>
<div class="practice-stage">
<img src="/images/non-functional-requirements-map-capture.webp" alt="" loading="lazy">
<p class="practice-stage__label">Capture</p>

One sticky per item.

</div>
<div class="practice-stage">
<img src="/images/non-functional-requirements-map-playback.webp" alt="" loading="lazy">
<p class="practice-stage__label">Play back</p>

Segment by segment.

</div>
<div class="practice-stage">
<img src="/images/non-functional-requirements-map-sort.webp" alt="" loading="lazy">
<p class="practice-stage__label">Decide</p>

Where each sticky goes.

</div>
</div>

<div class="practice-steps">

1. **Explain the segments.** Make sure everyone understands each heading and what it means.
2. **Capture.** For each segment, write the important considerations or requirements for the system, one per sticky note. With a larger group, use [1-2-4-All](/practice/1-2-4-all/) or split into smaller groups.
3. **Play back.** For each segment, read the stickies out as a group.
4. **Decide where each sticky goes.** During the playback, decide for each sticky which of the three places below it belongs in.

</div>

<div class="practice-example">
<img src="/images/non-functional-requirements-map-outcomes.webp" alt="The drawn wheel with sticky notes on the left, with three arrows to three cards on the right: a row of backlog items, a checklist with green ticks, and a story card with a list of criteria" loading="lazy">
<div>

#### Three places for a sticky

- **The backlog** (top): the item needs work of its own, so add it to the backlog and prioritise it.
- **The [Definition of Done](/practice/definition-of-done/)** (middle): the item applies to every backlog item.
- **Acceptance criteria** (bottom): the item applies to specific backlog items.

</div>
</div>

### What you need

- **In the room:** a large whiteboard or wall you can write on, markers and sticky notes.
- **Remote:** a digital whiteboard with the canvas on it. Agree beforehand how people add stickies, and use breakout rooms for the smaller groups.

## Links we love

Check out these great links which can help you dive a little deeper into running the Non-Functional Requirements Map practice with your team, customers or stakeholders.

- [Definition of Done](/practice/definition-of-done/)
- [1-2-4-All](/practice/1-2-4-all/)
