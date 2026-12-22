---
title: System Diagram
template: practice.html
lang: en
date: '2019-12-20T14:52:30.100000+00:00'
updated: '2026-12-22'
extra:
  authors:
  - zedr
  - milovanderlinden
  contributors:
  - author: zedr
    date: '2019-12-20'
  - author: milovanderlinden
    date: '2026-12-22'
  participants:
  - Facilitator
  - Product owner
  - Technical and business architects
  - Developers
  area: discovery-loop-why
  subtitle: A method for describing a system at the highest level possible
  tags:
  - ideate
  - discovery
  mobiusTag: discovery
  icon: /images/system-diagram-illustration.webp
  jumbotronAlt: A drawn box with four coloured blocks inside it, a red target above it, green arrows coming in from the left, blue arrows going out to the right, and a curved arrow looping back underneath
  people: 1+
  time: 15 minutes or more, until all parts of the diagram are fleshed out
  difficulty: moderate
---

## Introduction

A system diagram is a simple, very high-level description of a system that exists, or that needs to be built. A team can draw one together in little time, and it helps them reach a clear, complete and shared understanding of the system.

A system diagram has six parts:

- the **purpose**;
- the **system boundary**;
- one or more **inputs**;
- one or more **outputs**;
- one or more **subsystems**;
- one or more **feedback loops**.

## Why?

- **Tame complexity:** complexity is the main enemy of architects and software engineers. It leads to poor understanding, which makes a system hard to change, or even to use.
- **Explain simply:** describing a complex system to non-technical people can be daunting. A system diagram makes it manageable.
- **Shared understanding:** identifying and describing all six parts gives the team a good understanding of the system.
- **Spot what's too big:** if the diagram gets too complex, the system may need to be split into several connected systems.

## In practice

Use a large whiteboard and markers, or any collaborative diagramming tool. The facilitator's job is moderately difficult; for participants it's easy.

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/system-diagram-boundary.webp" alt="" loading="lazy">
<p class="practice-stage__label">Boundary</p>

A large box

</div>
<div class="practice-stage">
<img src="/images/system-diagram-purpose.webp" alt="" loading="lazy">
<p class="practice-stage__label">Purpose</p>

One sentence

</div>
<div class="practice-stage">
<img src="/images/system-diagram-in.webp" alt="" loading="lazy">
<p class="practice-stage__label">Inputs</p>

What comes in

</div>
</div>

<div class="practice-steps">

1. **Gather the team** around a blank whiteboard.
2. **Draw the boundary.** Draw a large box in the middle: this is the system boundary.
3. **Define the purpose.** Together, describe the system's main purpose in one short sentence, and write it above the box. If you can't do it in one sentence, the system may be too complex to describe in one diagram; split it into several systems and diagrams.
4. **Add the inputs.** Draw what the system receives from external actors.

</div>

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/system-diagram-out.webp" alt="" loading="lazy">
<p class="practice-stage__label">Outputs</p>

What goes out

</div>
<div class="practice-stage">
<img src="/images/system-diagram-sub.webp" alt="" loading="lazy">
<p class="practice-stage__label">Subsystems</p>

What happens inside

</div>
<div class="practice-stage">
<img src="/images/system-diagram-loop.webp" alt="" loading="lazy">
<p class="practice-stage__label">Feedback loops</p>

How it improves

</div>
</div>

<div class="practice-steps" style="--step-start: 4">

5. **Add the outputs.** Draw what the system provides to external actors.
6. **Add the subsystems.** Draw the parts inside the boundary. They usually process the inputs, but may do other work too.
7. **Add the feedback loops.** Draw how the system monitors and continuously improves itself.

</div>

<div class="practice-example">
<img src="/images/system-diagram-ticket-machine-example.webp" alt="A system diagram for a train ticket machine: the purpose, to sell train tickets to travellers, above a box with a video display, coin processor, ticket printer and keyboard; inputs on the left are coins, paper notes, electricity, rolls of ticket paper and train schedule data; outputs on the right are tickets, receipts and information on train schedules; underneath, a feedback loop for ticket paper and ink monitoring" loading="lazy">
<div class="practice-example__body">

### Example: a ticket machine

Its purpose is to sell train tickets to travellers. Coins, notes, electricity, ticket paper and schedule data go in; tickets, receipts and schedule information come out. Inside are a display, a coin processor, a printer and a keyboard. A feedback loop monitors the paper and ink.

</div>
</div>

<div class="practice-example">
<img src="/images/system-diagram-vr-example.webp" alt="A system diagram for an interactive virtual world: the purpose, to deliver an immersive experience of an interactive world, above a box with a computer, a graphics engine and scenario logic, and an audio and visual headset; inputs include a keyboard, mouse, joypad, motion sensors, a camera feed, voice, a treadmill and networked peer data; outputs are 3D images, audio cues, network data and tactile feedback; a feedback loop for user interaction runs underneath" loading="lazy">
<div class="practice-example__body">

### Example: a virtual world

A larger system, with many inputs from controllers, sensors and other players, and outputs to the senses. The feedback loop is the user's own interaction.

</div>
</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the System Diagram practice with your team, customers or stakeholders.

- [System Context Mapping](/practice/system-context-mapping/), to model a system's surroundings rather than its inner workings
- [C4 Architecture](/practice/c4-architecture/)
