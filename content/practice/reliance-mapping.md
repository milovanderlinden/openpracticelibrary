---
title: Reliance Mapping
template: practice.html
lang: en
date: '2026-07-31T12:32:00+00:00'
updated: '2026-12-22'
extra:
  subtitle: Sequence outcomes by how they depend on each other, in a colour-coded map the whole room can read.
  authors:
  - logananubis
  - milovanderlinden
  contributors:
  - author: logananubis
    date: '2026-07-31'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - validate
  - ideate
  - methods
  mobiusTag: discovery
  icon: /images/reliance-mapping-illustration.webp
  jumbotronAlt: A drawn map of seven cards from left to right and top to bottom - green cards in scope, yellow cards as stretch and a grey dashed card out of scope - connected by solid, dotted and dashed arrows, with one card outlined in red where several arrows meet
  people: 5 to 30
  time: 2 hours, or two sessions of 1 hour
  difficulty: moderate
  participants:
  - Facilitators, ideally two
  - Product owner
  - Project sponsors, technical and business
  - Architects and engineers
  - Anyone who will own an item on the map
---

## Introduction

Reliance Mapping is a fast, visual way to plan the order of outcomes based on how they depend on each other. You place the agreed outcomes from your planning or discovery on a shared canvas, and draw lines between them to show what relies on what.

The practice was created at Red Hat to simplify conversations about roadmaps and next steps. Tools such as [Impact Mapping](/practice/impact-mapping/) take time to learn, for the audience and the facilitator alike. Reliance Mapping strips that back to speed, clarity and ease of use, so the conversation moves forward instead of stalling on method.

It is mostly used in remote work with several distributed teams, but it works just as well in a room with sticky notes and a whiteboard. It isn't tied to any framework: if you already have agreed outcomes, bring them straight in.

## Why?

- **Simple and quick.** Traditional frameworks are often too complex for a short workshop. Reliance Mapping is easy to explain and fast to run.
- **Fast alignment.** Building the map makes people share what they know about dependencies, and agree on them.
- **From dependencies to a roadmap.** Activities become a visible sequence of work, not an abstract strategy document.
- **A shared view of scope.** Everyone sees what is in scope, what is a stretch and what is deferred, and how they affect each other.
- **Clear responsibilities.** Where dependencies cross teams, the map shows where teams must work together, and who owns what.
- **No optimistic parallelism.** Teams often assume work can run in parallel. The map shows blocking relationships before they stall delivery weeks later.
- **A living artefact.** You can come back to the map as scope shifts and new dependencies appear.

The biggest value isn't the finished map, but the conversation it takes to build it. Debating dependencies uncovers what your customer wants, compared to what they actually need.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/reliance-mapping-items.webp" alt="" loading="lazy">
<p class="practice-stage__label">Add items</p>

Bring in the agreed outcomes

</div>
<div class="practice-stage">
<img src="/images/reliance-mapping-scope.webp" alt="" loading="lazy">
<p class="practice-stage__label">Classify scope</p>

In scope, stretch or out of scope

</div>
<div class="practice-stage">
<img src="/images/reliance-mapping-lines.webp" alt="" loading="lazy">
<p class="practice-stage__label">Draw dependencies</p>

Hard, soft or parallel

</div>
<div class="practice-stage">
<img src="/images/reliance-mapping-bottleneck.webp" alt="" loading="lazy">
<p class="practice-stage__label">Find bottlenecks</p>

Items many others rely on

</div>
</div>

### Before you map

You need outcomes to map. If you already have them from your own discovery, skip ahead. Often the customer knows most of what they need, and you only need to work out the rest.

<div class="practice-steps">

1. **Discuss the strategy.** Capture the executive intent for the next 3, 6 and 12 months.
2. **Identify stakeholders and teams.** For example with a [Stakeholder RACI Map](/practice/stakeholder-raci-map/), noting who champions the effort.
3. **Clarify the outcomes.** Agree on the high-value outcomes of the initiative.
4. **Understand the constraints.** Look at the scope you can achieve with the time and people you have.
5. **Expand the outcomes.** For example with [Five Whys (5 Whys)](/practice/five-whys-5-whys/) or an [Opportunity Solution Tree](/practice/opportunity-solution-tree/).
6. **Refine and prioritise.** Choose the items to map, for example with [Priority Sliders](/practice/priority-sliders/).

</div>

If the outcomes are still unclear, run an [Outcome Mapping](/practice/outcome-mapping/) session first.

### Create the map

Build a map that reads from left to right and from top to bottom. Use a whiteboard with sticky notes, an online whiteboard, or the [OMA Reliance Mapping tool](https://ansible-ops-model.github.io/oma-workshop/reliance-map/), which is made for this practice.

<div class="practice-steps">

1. **Add your items.** Give each item a label and, if useful, a short description.
2. **Classify the scope.** Agree together whether each item is in scope (the minimum viable product), a stretch (a next version), or out of scope for now.
3. **Arrange them.** Group related items, for example by workstream or by phase. Number them to show the agreed order.
4. **Draw the dependencies.** Connect items with lines, and choose the type of each line.
5. **Find the bottlenecks.** Items with many incoming hard dependencies are on the critical path: if they slip, everything after them slips. Discuss whether to de-risk them, start them earlier or break them down.
6. **Flag sub-initiatives.** Mark large items that need their own breakdown, and map them separately so the main map stays readable.
7. **Tag teams and phases.** Assign one or more teams to each item, and group the work into delivery phases.
8. **Walk the map.** Follow the dependency chains from left to right as a group, and tell the story of the delivery sequence.

</div>

<div class="practice-example">
<img src="/images/reliance-mapping-dependencies.webp" alt="Three drawn pairs of cards, each connected by an arrow: a solid dark arrow, a dotted light blue arrow and a dashed grey arrow" loading="lazy">
<div class="practice-example__body">

### Three kinds of lines

- **Hard dependency (solid line).** A must be finished before B can start. This blocks B.
- **Soft dependency (dotted line).** A must start before B, but doesn't need to be finished. The work can overlap.
- **Parallel (dashed line).** No dependency. Independent teams can work at the same time.

Items are coloured by scope: green for in scope, yellow for stretch and grey for out of scope.

</div>
</div>

<div class="practice-example">
<img src="/images/reliance-mapping-example-map.webp" alt="An example reliance map made with the OMA tool: cards for items such as product owner and platform governance, remediation work and toolchain standardisation, each labelled in scope, stretch or out of scope, with team names and numbers, connected by solid, dotted and dashed arrows. One card is outlined in red, and several are marked as needing their own initiative" loading="lazy">
<div class="practice-example__body">

### An example map

This map, made with the OMA tool, shows items in scope, stretch items and items out of scope, each with the teams involved and a number for its order. Items marked as needing their own initiative get a separate map.

</div>
</div>

### After the map

You can turn the map into a proposal or a statement of work. The items on the map become epics, which you break down into stories and tasks in sprint planning.

You can create a reliance map at any level, but don't overuse it. It is meant to give an initial, high-level view of how an initiative can be ordered and carried out, that anyone in the business can follow. It is a bridge between strategy and delivery.

### Facilitation tips

- **Two facilitators are better than one.** One leads, the other takes notes and reads the room.
- **Start rough, refine later.** Get all items on the canvas first, then rearrange as the dependencies become clear.
- **Timebox the lines.** Give pairs or small groups 15 to 20 minutes to draw lines, then review them together, so the loudest voice doesn't decide.
- **Challenge every hard dependency.** Teams choose "hard" when they are unsure. Ask: "Could B start with part of the output of A?" If so, it is a soft dependency, and work can overlap.
- **Annotate lines sparingly.** Only explain a line when the reason isn't obvious.
- **Keep out-of-scope items visible.** They prevent scope creep and show known gaps. Removing them gives a false sense of completeness.
- **Take a break.** Do the first mapping, then come back after a break or the next day. Fresh eyes catch missed dependencies.
- **Remote works well.** Share the screen and let one person drive while the group calls out dependencies. Or let each team add its dependencies in its own time, and review them together.

### Materials

For a remote session: the OMA tool or an online whiteboard, and screen sharing. In a room: sticky notes in three colours, a whiteboard or large surface, markers, and stickers to tag teams.

Related practices are [User Story Mapping & Value Slicing](/practice/user-story-mapping/), to break a large bottleneck into thin slices, and [Value Stream Mapping](/practice/vsm-and-mbpm/), to look at the end-to-end flow once you know the critical path.

## Links we love

- [OMA workshop and Reliance Mapping tool](https://ansible-ops-model.github.io/oma-workshop/reliance-map/)
