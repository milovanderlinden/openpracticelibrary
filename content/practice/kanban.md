---
title: Kanban
template: practice.html
lang: en
date: '2020-09-15T12:02:15.251000+00:00'
updated: '2026-12-22'
extra:
  subtitle: A visual method to manage the flow of work, to work more efficiently and become more agile.
  authors:
  - rmarting
  - milovanderlinden
  contributors:
  - author: rmarting
    date: '2020-09-15'
  - author: milovanderlinden
    date: '2026-12-22'
  mobiusTag: delivery
  icon: /images/kanban-illustration.webp
  jumbotronAlt: A drawn Kanban board with three columns of coloured cards, three dots above the middle column as its limit, an orange arrow moving a card into the middle column and a green tick in the last column
  people: 4+
  difficulty: moderate
  participants:
  - Delivery team
  - Product Owner
  - Stakeholders
  - Facilitator
---

## Introduction

Kanban is a method to manage and improve the flow of work. It is used a lot in agile software development, and rests on five practices:

- Visualise the workflow.
- Limit the work in progress (WIP).
- Manage the flow.
- Make the process policies explicit.
- Use feedback loops.

<div class="practice-example">
<img src="/images/kanban-illustration.webp" alt="A drawn Kanban board with three columns of coloured cards, three dots above the middle column as its limit, an orange arrow moving a card into the middle column and a green tick in the last column" loading="lazy">
<div>

#### The Kanban board

The **Kanban board** shows the process as a set of columns, one for each step or stage of the flow. Each **Kanban card** is a work item, requested or already in progress. Everybody can see the status of every item, at any time.

The **work in progress (WIP)** is the number of items the team is working on in a stage. A WIP limit (the dots) caps it. This frames the capacity of the workflow, shows bottlenecks, and leads to a stable workflow and predictable delivery.

</div>
</div>

## Why?

Kanban fits situations where work arrives unpredictably, or where each work item should be deployed as soon as it is ready, without waiting for other items. It helps you:

- **See the work in progress.** Everybody sees the same picture of the work.
- **Remove bottlenecks.** You can spot bottlenecks or impediments, and take steps to remove them.
- **Collaborate.** A shared board improves collaboration in the team.
- **Deliver faster.** Efficiency and productivity go up, and it takes less time to take a project or user story from start to finish.
- **Reduce waste.**

## In practice

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/kanban-visualize.webp" alt="" loading="lazy">
<p class="practice-stage__label">Visualise</p>

Put all the work on the board.

</div>
<div class="practice-stage">
<img src="/images/kanban-limit-wip.webp" alt="" loading="lazy">
<p class="practice-stage__label">Limit WIP</p>

Cap the work in each stage.

</div>
<div class="practice-stage">
<img src="/images/kanban-manage-flow.webp" alt="" loading="lazy">
<p class="practice-stage__label">Manage flow</p>

Keep the work moving.

</div>
<div class="practice-stage">
<img src="/images/kanban-policies.webp" alt="" loading="lazy">
<p class="practice-stage__label">Explicit policies</p>

Agree how you work.

</div>
<div class="practice-stage">
<img src="/images/kanban-feedback.webp" alt="" loading="lazy">
<p class="practice-stage__label">Feedback loops</p>

Review and improve.

</div>
</div>

### Who do you need?

The whole team that works on development, delivery and deployment, the Product Owner, and other stakeholders who know the process. A facilitator helps if the team is new to Kanban.

### What do you need?

- **A workflow.** The process as a set of steps or stages that a work item goes through to be done (developed, deployed, delivered).
- **Explicit process policies.** The rules for how the team works, developed together. They describe, for example, when a work item can move from one column to the next.
- **A Kanban board,** physical or virtual, with a column for each step of the process. Everybody in the team knows what each column means.
- **A Kanban card template.** The properties that describe a work item during the process. The team uses it to create the cards.

<div class="practice-example">
<img src="/images/kanban-card.webp" alt="A large yellow card with a dark title bar, three grey lines of text, a person icon and an orange stopwatch" loading="lazy">
<div>

#### A Kanban card

A card holds the useful information about a work item and its status: for example a summary, the person responsible and a deadline. Use the same template for every card, so everybody can read the board at a glance.

</div>
</div>

### What will you get?

Kanban gives you metrics to measure your process. They help you improve the flow, and find where it fails.

<div class="practice-example">
<img src="/images/kanban-metrics.webp" alt="A board with four columns holding a yellow, a blue and a green card and a parcel. Below it a long orange bar from the first column to the last, a shorter blue bar from the second column to the last, and a stopwatch" loading="lazy">
<div>

#### Lead time, cycle time and throughput

- **Lead time** (the long orange bar): how long a task is on the board, from when it comes in until it goes out. This is the measure your customers notice.
- **Cycle time** (the shorter blue bar): how long a task takes to go through the process, from the moment work on it starts.
- **Throughput** (the parcel): the number of work items completed in a period.

Little's Law connects these metrics: **cycle time = WIP / throughput**. With less work in progress, each item gets done sooner.

</div>
</div>

### Kanban with a remote team

<div class="practice-example">
<img src="/images/kanban-remote.webp" alt="A monitor showing a shared Kanban board with an orange mouse pointer, with four people in video tiles around it" loading="lazy">
<div>

#### One shared board

Kanban works for remote teams too.

- It is easiest when the whole team uses the same tools for documents and the whiteboard.
- One facilitator shares their screen with the board, so everybody knows where the focus is.
- If the tool shows where everyone is on the board, use it to keep everybody on the same topic.

</div>
</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Kanban practice with your team, customers or stakeholders.

- [Kanban Picture](/practice/kanban-picture/) and [Kanban Priorities](/practice/kanban-priorities/)
- [The Official Guide to The Kanban Method](https://kanban.university/kanban-guide/) by Kanban University
- [What is Kanban?](https://www.atlassian.com/agile/kanban) by Atlassian
