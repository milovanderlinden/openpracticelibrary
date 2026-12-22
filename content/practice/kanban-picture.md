---
title: Kanban Picture
template: practice.html
lang: en
date: '2019-10-15T18:32:07.285000+00:00'
updated: '2026-12-22'
extra:
  participants:
  - Delivery team
  - Service Delivery Manager
  - Stakeholders
  people: 3+
  difficulty: easy
  subtitle: The Kanban Picture suggests a "work dynamic" for teams starting with the Kanban Method.
  authors:
  - andresuman
  - milovanderlinden
  contributors:
  - author: andresuman
    date: '2019-10-15'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - delivery
  jumbotronAlt: A drawn dark Kanban board with five columns of coloured sticky notes, two striped barriers above the middle columns, and a white arrow along the bottom ending in a green tick
  area: delivery-deliver
  icon: /images/kanban-picture-illustration.webp
  mobiusTag: delivery
---

## Introduction

The Kanban Picture is a single picture that explains how to start working with the Kanban Method. It shows a simple "work dynamic" on one board: the columns of a workflow, the limits on work in progress, the meetings, and the metrics. Teams that are new to Kanban can use it to explain the method, and as a starting point for their own board.

<div class="practice-example practice-example--wide">
<img src="/images/kanban-picture-english.webp" alt="The Kanban Picture by Andre Suman: a chalkboard with the columns Backlog, To Dev, Dev, To Test, Test, Done and Demo, WIP limits of 4, 4, 2 and 2, and labels for replenishment, functional item, class of service, Kanban meeting, throughput, lead time, retrospectives, explicit policies, CFD and SDM" loading="lazy">
<div>

#### The Kanban Picture

The original Kanban Picture (version 1.1, in English) by Andre Suman. Each element on the board is explained below. There is more background on the [Kanban Picture page](https://blogdocaze.com.br/kanbanpicture/) of the author's blog (in Portuguese).

</div>
</div>

## Why?

- **Simple.** One picture explains the main ideas of the Kanban Method, without a long training.
- **Memorable.** The picture uses funny metaphors, such as animals of different sizes and a wedding, that people remember.
- **A starting point.** The board, limits and meetings give a new team a concrete way of working to start from, and improve on.

## In practice

The picture combines these elements. Explain them to the team, and agree together which ones you start with.

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/kanban-picture-functional-item.webp" alt="" loading="lazy">
<p class="practice-stage__label">Functional item</p>

Each card delivers value. Avoid items that are much too small or much too large.

</div>
<div class="practice-stage">
<img src="/images/kanban-picture-replenishment.webp" alt="" loading="lazy">
<p class="practice-stage__label">Replenishment</p>

Commit to new work. After this point, you don't give up an item.

</div>
<div class="practice-stage">
<img src="/images/kanban-picture-kanban-meeting.webp" alt="" loading="lazy">
<p class="practice-stage__label">Kanban meeting</p>

A daily walk over the board, from right to left.

</div>
<div class="practice-stage">
<img src="/images/kanban-picture-wip-limit.webp" alt="" loading="lazy">
<p class="practice-stage__label">WIP limit</p>

A maximum number of items per column.

</div>
<div class="practice-stage">
<img src="/images/kanban-picture-one-way.webp" alt="" loading="lazy">
<p class="practice-stage__label">One way</p>

Cards only move forward.

</div>
<div class="practice-stage">
<img src="/images/kanban-picture-retrospective.webp" alt="" loading="lazy">
<p class="practice-stage__label">Retrospective</p>

Look back at regular intervals, and improve.

</div>
</div>

### The work

- **Functional item.** "Between dogs and camels, all things are animals. You should avoid rats and elephants." Items vary in size, but avoid the extremes. A functional item generates value: each card on the board is a delivery of value that the business notices. If you want a dog, its leg, tail or head alone does not generate value.
- **Replenishment** is the act of understanding and committing to demand. It is like a wedding: after the commitment point you don't want to give up the item, although it may happen. Kanban is a pull system. Frequent replenishment is more agile; replenishment on demand is the most agile.
- **Class of service.** A class of service is based on the cost of delay, and defines how an item of that kind is treated. A "tiger on fire" (expedite) has priority over the other animals (standard). The most common classes of service are standard, expedite, fixed date and intangible.

### The flow

- **Kanban meeting.** "Stop starting, start finishing!" The daily meeting goes over the cards from right (closest to done) to left (most recently started). "Ask the cards, not the people": what can we do to finish this item?
- **WIP limit.** Limit the work in progress. The numbers above the columns are the maximum number of items in that step of the workflow. Limits help the team finish work, and lead to important discussions.
- **One way.** Don't move cards backwards. An item flows when the work in each step is done. If something needs to be corrected, keep the item in the same column and mark it as blocked. Focus on finishing.
- **Blockers.** Don't add a column for blocked items. Being blocked is a condition of an item in a column, not a step in the workflow.
- **Done and demo.** When the work is done, the team demonstrates the result to the stakeholders, in small batches about one subject or on demand.

### Improving

- **Retrospectives.** Evaluate the work at regular intervals (the picture suggests every two to three weeks), analyse the metrics and look for ways to improve.
- **Explicit policies.** Policies are the rules for how you work. Develop them together, and post them where everyone can see them. Examples are pull criteria, WIP limits and the day of the week to deploy.
- **Service Delivery Manager (SDM).** A suggested role to manage the flow. The SDM handles blockers, collects the metrics and helps the team improve the flow.

<div class="practice-example">
<img src="/images/kanban-picture-metrics.webp" alt="A cumulative flow diagram with green, blue and yellow bands rising from left to right, a white line across the bands, an orange stopwatch and a brown parcel" loading="lazy">
<div>

#### Metrics

- **Throughput** (the parcel): the number of items delivered in a period, usually a week.
- **Lead time** (the stopwatch): the clock starts at replenishment and stops when the item is delivered. The number of calendar days in between is the lead time.
- **Cumulative flow diagram (CFD)**: shows the demand, the work in progress, the approximate average lead time (the white line) and the delivery rate.

To collect these metrics, you only need the start and end date of each item. Then count how many items there are in each column on each day.

</div>
</div>

## Links we love

- [Kanban Picture](https://blogdocaze.com.br/kanbanpicture/) by Andre Suman (in Portuguese)
- [Kanban](/practice/kanban/) and [Kanban Priorities](/practice/kanban-priorities/) in the Open Practice Library
- [Retrospectives](/practice/retrospectives/)
