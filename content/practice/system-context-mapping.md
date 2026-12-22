---
title: System Context Mapping
template: practice.html
lang: en
date: '2025-10-02T12:40:38.318000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Understand and model the scope and environment a solution will operate in, i.e. systems and actors the solution will be interfacing with.
  authors:
  - wrichter
  - milovanderlinden
  contributors:
  - author: wrichter
    date: '2025-10-02'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - discovery
  - insight
  mobiusTag: discovery
  icon: /images/system-context-mapping-illustration.webp
  jumbotronAlt: A drawn dark blue circle in the middle, linked by lines to two people and five system boxes around it; small yellow dots on some lines mark data flows
  people: 1+
  time: 30 to 60 minutes
  difficulty: easy
  participants:
  - Architects and developers
  - Product owner
  - Stakeholders
---

## Introduction

System Context Mapping is a way to capture, describe and share your understanding of a system's boundary, and of the environment it works in. The result is a simple diagram, optionally with a table of extra information.

The system under consideration sits in the middle. Around it are the external systems it connects to, and the people (roles) who use it. Lines show the connections between them.

## Why?

- **Clear boundaries:** you see what is in scope and what is out of scope.
- **Interfaces:** you can reason about the interfaces to surrounding systems, and about the people who use the system.
- **Data flows:** you can reason about which data goes in and out, and in which direction.
- **A shared picture:** most of the value comes from using the diagram to align your understanding with others.
- **A foundation:** the system context informs, and should stay in sync with, many other diagrams about how the system deals with the outside world, such as use case diagrams, component models and operational models.

## In practice

Work alone or as a team, on a large sheet of paper or with a digital drawing tool. Revisit the diagram throughout the project as you learn more.

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/system-context-mapping-system.webp" alt="" loading="lazy">
<p class="practice-stage__label">System</p>

In the middle

</div>
<div class="practice-stage">
<img src="/images/system-context-mapping-surroundings.webp" alt="" loading="lazy">
<p class="practice-stage__label">Surroundings</p>

People and systems

</div>
<div class="practice-stage">
<img src="/images/system-context-mapping-connect.webp" alt="" loading="lazy">
<p class="practice-stage__label">Connect</p>

Draw the lines

</div>
</div>

<div class="practice-steps">

1. **Draw the system.** Put the system under consideration in the middle, as a square, a circle or a rounded rectangle.
2. **Add the surroundings.** Place the external systems and the human actors (roles) around it. Give each a unique ID if you want to link it to more details in a table.
3. **Connect them.** Draw a line between the system and each external system or actor.

</div>

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/system-context-mapping-flows.webp" alt="" loading="lazy">
<p class="practice-stage__label">Flows</p>

What goes where

</div>
<div class="practice-stage">
<img src="/images/system-context-mapping-compare.webp" alt="" loading="lazy">
<p class="practice-stage__label">Compare</p>

Swap drawings

</div>
<div class="practice-stage">
<img src="/images/system-context-mapping-table.webp" alt="" loading="lazy">
<p class="practice-stage__label">Table</p>

Capture details

</div>
</div>

<div class="practice-steps" style="--step-start: 3">

4. **Add data flows.** Optionally, label the lines with the data that flows along them, and its direction.
5. **Compare understanding.** In a team, let everyone draw their own diagram after a discovery conversation with stakeholders. Then swap drawings, and discuss what is the same and what differs.
6. **Capture details.** Once the diagram is stable and the team agrees on it, record more information, for example about information flows, or in a table.

</div>

<div class="practice-example">
<img src="/images/system-context-mapping-online-bank-sketch.webp" alt="A hand-drawn system context diagram: a circle labelled Online Bank in the middle, linked to two people, Customer and Call Center Staff, and to five services: Authentication Service, Account List Service, Statement Archive, Fraud Analysis Service and Promotion/Offer Service" loading="lazy">
<div class="practice-example__body">

### Example: an online bank

The online bank sits in the middle. The customer and the call centre staff use it. It connects to services for authentication, account lists, statements, fraud analysis and promotions. What happens *inside* the bank isn't shown.

</div>
</div>

### The table

For a complex project, capture more about each actor and external system in a table:

- a unique ID, to identify the system across different diagrams;
- a description of the system or the actor's role;
- for systems: the owner's contact details, a link to the interface or API description, a link to the configuration management record, and lifecycle information, such as whether the system will be retired during the project;
- for actors: how to find them in the corporate directory, for example an LDAP query.

### Tips

- **Treat the system as a black box.** The diagram is about the system's context. Use other diagrams for its inner workings, and leave internal details out.
- **No end-to-end flows.** Don't draw process flows or connections between the external systems. They clutter the diagram, and make it harder to reason about the system itself.
- **Not a system diagram.** Don't confuse System Context Mapping with a [System Diagram](/practice/system-diagram/), which shows a high-level view of a system's inner workings.

## Links we love

Check out these great links which can help you dive a little deeper into running the System Context Mapping practice with your team, customers or stakeholders.

- [System context diagram](https://en.wikipedia.org/wiki/System_context_diagram) on Wikipedia
- [System context diagram](https://c4model.com/diagrams/system-context) in the C4 model
- [Context and scope](https://docs.arc42.org/section-3/), section 3 of arc42
- [C4 Architecture](/practice/c4-architecture/)
