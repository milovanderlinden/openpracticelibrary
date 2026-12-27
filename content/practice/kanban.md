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
  jumbotronAlt: A Kanban board with three columns of coloured sticky notes with writing, three dots above the middle column as its limit, an orange arrow moving a note into the middle column and a green tick in the last column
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

{% <panel page> %}
#### The Kanban board

The **Kanban board** shows the process as a set of columns, one for each step or stage of the flow. Each **Kanban card** is a work item, requested or already in progress. Everybody can see the status of every item, at any time.

The **work in progress (WIP)** is the number of items the team is working on in a stage. A WIP limit (the dots) caps it. This frames the capacity of the workflow, shows bottlenecks, and leads to a stable workflow and predictable delivery.
{% </panel> %}

## Why?

Kanban fits situations where work arrives unpredictably, or where each work item should be deployed as soon as it is ready, without waiting for other items. It helps you:

- **See the work in progress.** Everybody sees the same picture of the work.
- **Remove bottlenecks.** You can spot bottlenecks or impediments, and take steps to remove them.
- **Collaborate.** A shared board improves collaboration in the team.
- **Deliver faster.** Efficiency and productivity go up, and it takes less time to take a project or user story from start to finish.
- **Reduce waste.**

## In practice

{% <stages count={5}> %}
{% <stage img="/images/kanban-visualize.webp" label="Visualise"> %}
Put all the work on the board.
{% </stage> %}
{% <stage img="/images/kanban-limit-wip.webp" label="Limit WIP"> %}
Cap the work in each stage.
{% </stage> %}
{% <stage img="/images/kanban-manage-flow.webp" label="Manage flow"> %}
Keep the work moving.
{% </stage> %}
{% <stage img="/images/kanban-policies.webp" label="Explicit policies"> %}
Agree how you work.
{% </stage> %}
{% <stage img="/images/kanban-feedback.webp" label="Feedback loops"> %}
Review and improve.
{% </stage> %}
{% </stages> %}

### Who do you need?

The whole team that works on development, delivery and deployment, the Product Owner, and other stakeholders who know the process. A facilitator helps if the team is new to Kanban.

### What do you need?

- **A workflow.** The process as a set of steps or stages that a work item goes through to be done (developed, deployed, delivered).
- **Explicit process policies.** The rules for how the team works, developed together. They describe, for example, when a work item can move from one column to the next.
- **A Kanban board,** physical or virtual, with a column for each step of the process. Everybody in the team knows what each column means.
- **A Kanban card template.** The properties that describe a work item during the process. The team uses it to create the cards.

{% <example img="/images/kanban-card.webp" alt="A large yellow card with a dark title bar, three grey lines of text, a person icon and an orange calendar with a clock for the deadline"> %}
#### A Kanban card

A card holds the useful information about a work item and its status: for example a summary, the person responsible and a deadline. Use the same template for every card, so everybody can read the board at a glance.
{% </example> %}

### What will you get?

Kanban gives you metrics to measure your process. They help you improve the flow, and find where it fails.

{% <example img="/images/kanban-metrics.webp" alt="A board with four columns holding a yellow, a blue and a green sticky note and an orange package. Below it a long orange bar from the first column to the last and a shorter blue bar from the second column to the last"> %}
#### Lead time, cycle time and throughput

- **Lead time** (the long orange bar): how long a task is on the board, from when it comes in until it goes out. This is the measure your customers notice.
- **Cycle time** (the shorter blue bar): how long a task takes to go through the process, from the moment work on it starts.
- **Throughput** (the parcel): the number of work items completed in a period.

Little's Law connects these metrics: **cycle time = WIP / throughput**. With less work in progress, each item gets done sooner.
{% </example> %}

### Kanban with a remote team

{% <example img="/images/kanban-remote.webp" alt="A monitor showing a shared Kanban board with an orange mouse pointer, with four people in video tiles around it"> %}
#### One shared board

Kanban works for remote teams too.

- It is easiest when the whole team uses the same tools for documents and the whiteboard.
- One facilitator shares their screen with the board, so everybody knows where the focus is.
- If the tool shows where everyone is on the board, use it to keep everybody on the same topic.
{% </example> %}

## Links we love

Check out these great links which can help you dive a little deeper into running the Kanban practice with your team, customers or stakeholders.

- [Kanban Picture](/practice/kanban-picture/) and [Kanban Priorities](/practice/kanban-priorities/)
- [The Official Guide to The Kanban Method](https://kanban.university/kanban-guide/) by Kanban University
- [What is Kanban?](https://www.atlassian.com/agile/kanban) by Atlassian
