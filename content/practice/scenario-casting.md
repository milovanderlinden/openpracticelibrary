---
title: Scenario Casting
template: practice.html
lang: en
date: '2025-12-09T13:22:14.560000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Get a handle on a complex and elusive domain.
  authors:
  - infosec812
  - mtakane
  - milovanderlinden
  contributors:
  - author: infosec812
    date: '2025-12-09'
  - author: mtakane
    date: '2025-12-09'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - validate
  - discovery
  mobiusTag: discovery
  icon: /images/scenario-casting-illustration.webp
  jumbotronAlt: A drawn map of an island in a light blue sea, with purple map pins joined by a dotted route, like a journey of discovery; two more pins stand off the route
  people: 1+
  time: 30 minutes, or longer for a large domain
  difficulty: easy
  participants:
  - Product owner
  - The team
  - Business analysts
  - Stakeholders
---

## Introduction

Scenario Casting is a collaborative way to structure software development around scenarios, driven by domain expertise. It helps most when a domain feels complex or hard to grasp, especially when a lot of people are involved. Jörn Koch created it.

A **scenario** outlines an interesting situation that leads to a certain outcome, such as "Ada orders a calzone pizza". It's as simple as that. A good scenario:

- **uses the language of the domain,** not technical terms;
- **is concrete, detailed and distinctive;**
- **makes sense:** it is full of concrete information, and shows the relevant results along an example business process, and how they relate;
- **doesn't prescribe a solution:** it shows what happens in the domain, so people understand what they need a solution for.

## Why?

A scenario is like a journey of discovery. It lets you:

- **learn** about the people, concerns, conventions, policies and things in the domain;
- **visit points of interest,** and form your own impression of them;
- **cross borders,** and see how areas are connected;
- **make discoveries,** and get ideas for future trips.

Scenario Casting also gives everyone an overview of the domain, and a shared focus.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/scenario-casting-brainstorm.webp" alt="" loading="lazy">
<p class="practice-stage__label">Brainstorm</p>

Example scenarios, in domain language.

</div>
<div class="practice-stage">
<img src="/images/scenario-casting-prioritize.webp" alt="" loading="lazy">
<p class="practice-stage__label">Prioritize</p>

And agree on scope.

</div>
<div class="practice-stage">
<img src="/images/scenario-casting-combine.webp" alt="" loading="lazy">
<p class="practice-stage__label">Combine</p>

Into orientation scenarios.

</div>
<div class="practice-stage">
<img src="/images/scenario-casting-tell.webp" alt="" loading="lazy">
<p class="practice-stage__label">Tell the story</p>

In a modelling session.

</div>
</div>

Scenario Casting has three steps, which you repeat as needed:

<div class="practice-steps">

1. **Brainstorm example scenarios** of how ideas, questions and concerns affect the domain, strictly in domain language. This gives a first [scenario backlog](https://scenario-casting.org/#artifact-scenario-backlog) that outlines the problem space.
2. **Prioritize** the scenario backlog, and agree on the scope.
3. **Combine** the top scenarios into coherent, overarching [orientation scenarios](https://scenario-casting.org/#artifact-orientation-scenario).

</div>

Then flesh out the orientation scenarios and tell their stories in collaborative modelling sessions, with [Domain Storytelling](/practice/domain-storytelling/) or [Event Storming](/practice/event-storming/).

<div class="practice-example">
<img src="/images/scenario-casting-orientation.webp" alt="A drawn backlog of eight sticky notes, with an arrow to the three chosen notes; an arrow leads from them to one long purple card with a dotted path of five points, and a person with a speech bubble stands beside it, telling the story" loading="lazy">
<div class="practice-example__body">

### From backlog to orientation scenario

The top scenarios from the backlog become one orientation scenario: a single journey through the domain that touches all of them. That journey is what you tell and model together.

</div>
</div>

### Keep it lightweight

- **Repeat it.** Start every new iteration or phase of a project with a Scenario Casting, to get an overview of the domain and set a focus for everyone involved.
- **Skip what you don't need.** If you already have a bulging scenario backlog, skip the brainstorm and start prioritizing. If the top scenarios are manageable and each is interesting enough on its own, skip combining, and flesh them out directly.
- **Fit the size to the need.** A Scenario Casting can be long and in-depth, or very short.

{{ <youtube id="YXmLG_rjRvg" title="Scenario Casting in a 5 minutes nutshell" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Scenario Casting practice with your team, customers or stakeholders.

- [Scenario Casting](https://scenario-casting.org/), the official website
- [Scenario Casting template](https://miro.com/templates/scenario-casting/) on Miro
- [EventStorming](https://www.eventstorming.com/), for training and deeper knowledge
- [Domain Storytelling](https://domainstorytelling.org/), for training and deeper knowledge
