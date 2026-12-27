---
title: Kanban Picture
template: practice.html
lang: en
date: '2019-10-15T18:32:07.285000+00:00'
updated: '2026-12-24'
extra:
  participants:
  - Delivery team
  - Service Delivery Manager
  - Stakeholders
  people: 3+
  difficulty: easy
  time: 15 minutes
  subtitle: The Kanban Picture suggests a "work dynamic" for teams starting with the Kanban Method.
  authors:
  - andresuman
  - milovanderlinden
  contributors:
  - author: andresuman
    date: '2019-10-15'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - delivery
  jumbotronAlt: A white Kanban board with five columns of coloured sticky notes with writing, two boom gates above the middle columns, and an orange arrow along the bottom ending in a green tick
  area: delivery-deliver
  icon: /images/kanban-picture-illustration.webp
  mobiusTag: delivery
---

## Introduction

The Kanban Picture is a single picture that explains how to start working with the Kanban Method. It shows a simple "work dynamic" on one board: the columns of a workflow, the limits on work in progress, the meetings, and the metrics. Teams that are new to Kanban can use it to explain the method, and as a starting point for their own board.

{% <example img="/images/kanban-picture-english.webp" alt="The Kanban Picture 2.1 by Andre Suman: a dark board with the columns Backlog, To Dev, Dev, To Test, Test, Done and Demo, and WIP limits of 4, 4, 2 and 2. Emojis mark the elements: a rat, dog, elephant and camel for the functional item, a bride and a ring for commitment, a leopard on fire for class of service, a microphone for the daily Kanban meeting, a parcel for throughput, a television for the demo, alarm clocks for lead time start and stop, and a one-way arrow. Below the board: retrospectives every 2 to 3 weeks, explicit process policies, CFD and SDM" wide={true}> %}
#### The Kanban Picture

The Kanban Picture (version 2.1, in English) by Andre Suman. Each element on the board is explained below. There is more background on the author's [Kanban Picture page](https://andresuman.com/kanban-picture/), and the picture is also available in Portuguese, Spanish, German and French.

*Kanban Picture © Andre Suman. Free to use with credit, image must not be modified.*
{% </example> %}

## Why?

- **Simple.** One picture explains the main ideas of the Kanban Method, without a long training.
- **Memorable.** The picture uses funny metaphors, such as animals of different sizes and a wedding, that people remember.
- **A starting point.** The board, limits and meetings give a new team a concrete way of working to start from, and improve on.

## In practice

The picture combines these elements. Explain them to the team, and agree together which ones you start with.

{% <stages count={3}> %}
{% <stage img="/images/kanban-picture-functional-item.webp" label="Functional item"> %}
Each card delivers value. Avoid items that are much too small or much too large.
{% </stage> %}
{% <stage img="/images/kanban-picture-replenishment.webp" label="Replenishment"> %}
Understand the demand, and pull new work in.
{% </stage> %}
{% <stage img="/images/kanban-picture-commitment.webp" label="Commitment"> %}
The point where an option becomes work the team has agreed to deliver.
{% </stage> %}
{% <stage img="/images/kanban-picture-class-of-service.webp" label="Class of service"> %}
How an item is treated, based on its cost of delay.
{% </stage> %}
{% <stage img="/images/kanban-picture-kanban-meeting.webp" label="Kanban meeting"> %}
A daily walk over the board, from right to left.
{% </stage> %}
{% <stage img="/images/kanban-picture-wip-limit.webp" label="WIP limit"> %}
A maximum number of items per column.
{% </stage> %}
{% <stage img="/images/kanban-picture-one-way.webp" label="One way"> %}
Cards only move forward.
{% </stage> %}
{% <stage img="/images/kanban-picture-lead-time.webp" label="Lead time"> %}
The clock starts at commitment and stops at delivery.
{% </stage> %}
{% <stage img="/images/kanban-picture-throughput.webp" label="Throughput"> %}
The number of items delivered in a period.
{% </stage> %}
{% <stage img="/images/kanban-picture-demo.webp" label="Demo"> %}
Show the done work to the stakeholders.
{% </stage> %}
{% <stage img="/images/kanban-picture-retrospective.webp" label="Retrospective"> %}
Look back at regular intervals, and improve.
{% </stage> %}
{% <stage img="/images/kanban-picture-explicit-policies.webp" label="Explicit policies"> %}
The rules for how you work, visible to everyone.
{% </stage> %}
{% </stages> %}

The drawings use the same emojis as the Kanban Picture, from [Noto Emoji](https://github.com/googlefonts/noto-emoji) by Google (Apache License 2.0).

### The work

- **Functional item.** "Between dogs and camels, all things are animals. You should avoid rats and elephants." Items vary in size, but avoid the extremes. A functional item generates value: each card on the board is a delivery of value that the business notices. If you want a dog, its leg, tail or head alone does not generate value.
- **Replenishment** is the act of understanding the demand and choosing what to pull in next. Kanban is a pull system. Frequent replenishment is more agile; replenishment on demand is the most agile.
- **Commitment** is the boundary between options (upstream) and work the team has agreed to deliver (downstream). It is like a wedding: after the commitment point you don't want to give up the item, although it may happen. The lead time clock starts here.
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

{% <example img="/images/kanban-picture-metrics.webp" alt="A cumulative flow diagram on a light grid with green, blue and yellow bands rising from left to right, an orange line with a dot at each end across the blue band, an orange calendar with a clock and an orange package"> %}
#### Metrics

- **Throughput** (the package): the number of items delivered in a period, usually a week.
- **Lead time** (the calendar with a clock): the clock starts at the commitment point and stops when the item is delivered. The number of calendar days in between is the lead time.
- **Cumulative flow diagram (CFD)**: shows the demand, the work in progress, the approximate average lead time (the orange line) and the delivery rate.

To collect these metrics, you only need the start and end date of each item. Then count how many items there are in each column on each day.
{% </example> %}

## Links we love

- [Kanban Picture](https://andresuman.com/kanban-picture/) by Andre Suman
- [Kanban](/practice/kanban/) and [Kanban Priorities](/practice/kanban-priorities/) in the Open Practice Library
- [Retrospectives](/practice/retrospectives/)
