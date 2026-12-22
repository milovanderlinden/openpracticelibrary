---
title: Value Stream Mapping
template: practice.html
lang: en
date: '2017-09-12T05:00:00+00:00'
updated: '2026-12-22'
extra:
  subtitle: Visualise how work flows through your system, with metrics to inform improvement decisions.
  authors:
  - sherl0cks
  - mtakane
  - tdbeattie
  - springdo
  - eranderson921
  - stevepereira
  - milovanderlinden
  contributors:
  - author: sherl0cks
    date: '2017-09-12'
  - author: mtakane
    date: '2017-09-12'
  - author: tdbeattie
    date: '2017-09-12'
  - author: springdo
    date: '2017-09-12'
  - author: eranderson921
    date: '2017-09-12'
  - author: stevepereira
    date: '2017-09-12'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  - measure
  - delivery
  mobiusTag: foundation
  icon: /images/value-stream-mapping-illustration.webp
  jumbotronAlt: A drawn value stream map - a customer building at the top with arrows to the first and from the last of four process boxes, dashed arrows and yellow queue triangles between the boxes, and a timeline below with green work steps and orange waits
  area: discovery-loop-why
  people: 5 to 10
  time: 2 to 3 days
  difficulty: hard
  participants:
  - Business analysts
  - Directors
  - Architects
  - The team
---

## Introduction

Value Stream Mapping (VSM) is a lean process improvement technique. The value stream is the series of processes, or activities, that together create the goods or service an organisation delivers to its customer.

A value stream map shows that whole series on one page, from the moment a customer asks for something until the moment they receive it. It gives the big, macro picture that leaders need to make strategic decisions in a wider transformation.

The technique grew out of Toyota's "material and information flow" diagrams, described in the book Lean Thinking, and was made popular by the book Learning to See.

## Why?

In software delivery, VSM is an excellent tool to look at an existing delivery process as a whole: from defining requirements and provisioning infrastructure to developing and releasing the application.

A value stream map helps to:

- build a shared understanding of how value is actually delivered
- create clarity, agreement and urgency for improvement
- reveal disconnects, duplicated work and unnecessary complications
- make specific improvement plans, based on data
- think in systems, so that improving one area does not make the whole stream worse

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/value-stream-mapping-walk.webp" alt="" loading="lazy">
<p class="practice-stage__label">Walk the stream</p>

Follow one request from start to end

</div>
<div class="practice-stage">
<img src="/images/value-stream-mapping-measure.webp" alt="" loading="lazy">
<p class="practice-stage__label">Measure</p>

Record process and wait times

</div>
<div class="practice-stage">
<img src="/images/value-stream-mapping-waste.webp" alt="" loading="lazy">
<p class="practice-stage__label">Find waste</p>

Spot queues, hand-offs and rework

</div>
<div class="practice-stage">
<img src="/images/value-stream-mapping-future.webp" alt="" loading="lazy">
<p class="practice-stage__label">Future state</p>

Design a better flow and plan it

</div>
</div>

<div class="practice-example">
<img src="/images/value-stream-mapping-current-state.webp" alt="A drawn value stream map: a customer building at the top, an arrow from it to the first of four process boxes and from the last box back to it, dashed arrows and yellow queue triangles between the boxes, and a timeline below with green steps for work and orange lines for waiting" loading="lazy">
<div class="practice-example__body">

### The current-state map

Draw the customer at the top. Below, draw the main processes from left to right, usually five to fifteen of them, with the flow of work between them. Mark the queues of work waiting between processes.

Under each process, note its data: the lead time (from the moment work arrives until it moves on), the process time (the time actually spent working on it) and the percentage of work that arrives complete and accurate.

The timeline at the bottom adds these up. Most teams are surprised to see how small the working time is compared to the waiting time.

</div>
</div>

<div class="practice-steps">

1. **Choose the value stream.** Pick one product or service, and agree where the stream starts and ends.
2. **Bring the right people.** Invite people who do the work in each part of the stream, and a leader who can act on the result.
3. **Map the current state.** Walk through the stream together and draw each process, the hand-offs, and the information flow.
4. **Add the metrics.** Record lead time, process time and the percentage complete and accurate for each process, then total them on the timeline.
5. **Design the future state.** Draw how the stream should work, with less waiting, fewer hand-offs and less rework.
6. **Plan the improvements.** Turn the differences between the two maps into a plan with owners and dates.

</div>

### Materials

Some teams prefer whiteboards, but most use paper and sticky notes:

- a roll of drawing paper or a clear wall, 2 to 2.5 metres wide depending on the room
- large sticky notes in different colours, such as 10 by 15 cm
- markers for the sticky notes
- a pencil and eraser to draw lines between the sticky notes

When the team works remotely, use a shared online whiteboard instead.

### How it fits

VSM pairs well with [Metrics Based Process Mapping (MBPM)](/practice/metrics-based-process-mapping/). Together, VSM shows the flow of value at a macro level to make strategic improvements, and MBPM shows the detailed flow within a part of it to make tactical improvements.

For a quicker, lighter version, see [Rapid Value Stream Mapping](/practice/rapid-value-stream-mapping/). To focus on the one step that limits the whole flow, see [The Theory of Constraints](/practice/the-theory-of-constraints/).

## Links we love

- [Value Stream Mapping and Process Mapping](https://vimeo.com/149407030), webinar by Karen Martin
- [VSM and MBPM: when you opt for each](https://www.slideshare.net/slideshow/vsmmbpmwhenyouoptforeach/56277850), slides by Karen Martin
- [Value Stream Mapping](https://tkmg.com/books/value-stream-mapping/), book by Karen Martin and Mike Osterling
- [Value Streams are Made of People](https://lizkeogh.com/value-streams-are-made-of-people/) by Liz Keogh
- [Lean Thinking](https://www.lean.org/store/book/lean-thinking-2nd-edition/) by James P. Womack and Daniel T. Jones
- [Learning to See](https://www.lean.org/store/workbooks/learning-to-see/) by Mike Rother and John Shook
- [How to apply a design thinking, HCD, UX or any creative process from scratch](https://medium.com/digital-experience-design/how-to-apply-a-design-thinking-hcd-ux-or-any-creative-process-from-scratch-b8786efbf812), on the Double Diamond design model
