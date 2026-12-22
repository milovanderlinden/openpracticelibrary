---
title: Expand and Contract Pattern
template: practice.html
lang: en
date: '2020-07-23T05:12:29.611000+00:00'
updated: '2026-12-22'
extra:
  subtitle: A pattern to help in modernisation and migration projects.
  authors:
  - gsampaio-rh
  - milovanderlinden
  contributors:
  - author: gsampaio-rh
    date: '2020-07-23'
  - author: milovanderlinden
    date: '2026-12-22'
  area: delivery-deliver
  perspectives: []
  participants:
  - Development Team
  mobiusTag: delivery
  icon: /images/expand-and-contract-pattern-illustration.webp
  jumbotronAlt: A timeline arrow above three groups of bars. The first group is all purple, the middle group has purple and green bars side by side, and the last group is all green
---

## Introduction

The expand and contract pattern, also called parallel change, is a safe way to make a change that would otherwise break things: a change to an interface, an API, a database schema or a whole system. Instead of changing everything at once, you split the change into three phases: **expand**, **migrate** and **contract**.

<div class="practice-example practice-example--wide">
<img src="/images/expand-and-contract-pattern-phases.webp" alt="Three cards side by side, each with three laptops connected to a service with a gear. In the first, the service has a purple and a green connector and all laptops use the purple one. In the second, two laptops use the green connector and one still uses the purple one. In the third, the purple connector is gone and all laptops use the green one" loading="lazy">
<div>

#### Expand, migrate, contract

1. **Expand:** add the new version next to the old one. Both work at the same time, and existing users notice nothing.
2. **Migrate:** move the users of the old version to the new version, one by one, at their own pace.
3. **Contract:** when nobody uses the old version any more, remove it.

</div>
</div>

Danilo Sato described the pattern as [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) on Martin Fowler's site, and Tim Wellhausen wrote it up as the [Expand and Contract](https://www.tim-wellhausen.de/papers/ExpandAndContract/ExpandAndContract.html) pattern.

## Why?

- **No big bang.** You never have to change the provider and all its users at the same moment. Every step is small and can be released on its own.
- **No downtime.** The old and new versions run side by side, so the system keeps working throughout the change.
- **Users move at their own pace.** Teams that use your API or service can migrate when it suits them. For external users the migrate phase is usually the longest.
- **Easy to undo.** Until the contract phase, the old version is still there. If the new version causes problems, users can switch back.
- **It fits continuous delivery.** Each phase keeps the main branch releasable, so the pattern works well with [Continuous Deployment](/practice/continuous-deployment/), [Feature Flag](/practice/feature-toggles/) and [Blue Green Deployments](/practice/blue-green-deployments/).

## In practice

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/expand-and-contract-pattern-expand.webp" alt="" loading="lazy">
<p class="practice-stage__label">Expand</p>

Add the new version next to the old one, without changing the old one.

</div>
<div class="practice-stage">
<img src="/images/expand-and-contract-pattern-migrate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Migrate</p>

Move all users over to the new version, step by step.

</div>
<div class="practice-stage">
<img src="/images/expand-and-contract-pattern-contract.webp" alt="" loading="lazy">
<p class="practice-stage__label">Contract</p>

Remove the old version once nobody uses it.

</div>
</div>

### Changing a database

<div class="practice-example practice-example--wide">
<img src="/images/expand-and-contract-pattern-database.webp" alt="Four database tables in a row, joined by arrows. The first has two blue columns and a purple column. The second adds an empty green column. In the third the green column is filled. The fourth has only the blue columns and the green column: the purple column is gone" loading="lazy">
<div>

#### Rename or replace a column

A database is a typical place to use the pattern, because the application and the data can't change at exactly the same moment.

1. **Expand:** add the new column, next to the old one.
2. The application writes to both columns.
3. Copy the existing data from the old column to the new one.
4. **Migrate:** the application reads from the new column. Check that everything works.
5. Stop writing to the old column.
6. **Contract:** remove the old column.

Each step is a separate release, and you can stop or go back after every step.

</div>
</div>

### Changing an API

<div class="practice-steps">

1. **Expand:** add the new endpoint or field, and keep the old one working. Mark the old one as deprecated.
2. **Migrate:** tell the users of the API, help them move over, and measure who still uses the old version.
3. **Contract:** when the old version is no longer used, or the agreed date has passed, remove it.

</div>

### Modernising a system

The same idea works at a larger scale. When you replace an old system, build the new one next to it, move functions and users over one at a time, and switch the old system off at the end. This is known as the [Strangler Fig Application](https://martinfowler.com/bliki/StranglerFigApplication.html).

### Tips

- Don't forget the contract phase. Two versions next to each other are more work to maintain, and the old one becomes a risk if nobody removes it.
- Measure usage of the old version, so you know when it is safe to remove.
- Agree on a deadline for the migrate phase, especially with external users.

## Links we love

Check out these great links which can help you dive a little deeper into running the Expand and Contract Pattern practice with your team, customers or stakeholders.

- [Danilo Sato: Parallel Change (martinfowler.com)](https://martinfowler.com/bliki/ParallelChange.html)
- [Tim Wellhausen: Expand and Contract](https://www.tim-wellhausen.de/papers/ExpandAndContract/ExpandAndContract.html)
- [Martin Fowler: Strangler Fig Application](https://martinfowler.com/bliki/StranglerFigApplication.html)
- [Feature Flag](/practice/feature-toggles/)
- [Blue Green Deployments](/practice/blue-green-deployments/)
