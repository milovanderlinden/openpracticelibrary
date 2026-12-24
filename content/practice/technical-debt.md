---
title: Technical Debt
template: practice.html
lang: en
date: '2020-02-17T13:56:42.629000+00:00'
updated: '2026-12-22'
extra:
  subtitle: The cost of reworking quickly implemented solutions
  authors:
  - dappleyard93
  - milovanderlinden
  contributors:
  - author: dappleyard93
    date: '2020-02-17'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - value
  - methods
  - delivery
  mobiusTag: delivery
  icon: /images/technical-debt-illustration.webp
  jumbotronAlt: A computer screen with lines of code, chained to a heavy iron ball, with a red line rising steeply beside it and a person standing next to the screen
  people: 2+
  time: 1 hour, then ongoing
  difficulty: moderate
  participants:
  - Team
  - Product Owner
  area: delivery-measure-and-learn
  perspectives: []
---

## Introduction

Technical debt is the cost of rework caused by taking a shortcut or choosing an easy solution, instead of a better approach that takes longer. Like financial debt, it builds up "interest": the longer it stays, the harder it gets to make changes. Unaddressed technical debt makes software messier, slows down development, and can cause much bigger problems later on.

So if it causes all these problems, why would you take on technical debt at all?

## Why?

In the short term, technical debt is not necessarily bad. Sometimes it is needed to move forward and deliver value now. The key is to stay on top of it: make it visible, and manage it in the backlog like any other work.

Beware of the technical debt cycle. All too often it becomes the end of a product, or even a company. Things gradually get slower and less stable, while everyone believes that the decisions being made will bring more value. That value is short-lived.

## In practice

{% <example img="/images/technical-debt-cycle.webp" alt="A cycle of six circles around a heavy iron ball: a backlog with technical items pushed down, a stack of debt blocks, a timer, a shortcut arrow, a bigger stack of debt blocks, and a growing backlog with a warning sign"> %}
### The technical debt cycle

- **Pushed down:** technical work in the backlog drops down the priority list, in favour of business features that seem more valuable.
- **Debt builds up:** with no time to finish the technical work, technical debt starts to grow.
- **Work slows down:** as the debt grows, work takes longer and gets more complicated.
- **Shortcuts:** because work takes longer, the team is forced to take shortcuts to meet immediate business needs.
- **More debt:** these shortcuts increase the technical debt again, so features take even more time.
- **More pressure:** the business backlog grows, and with it the pressure to deliver features. And the cycle starts again.
{% </example> %}

{% <example img="/images/technical-debt-radar-template.webp" alt="A technical debt radar: a cross of two axes, effort from most at the top to least at the bottom, and pain from least on the left to most on the right; the top left corner is marked least important and the bottom right corner most important"> %}
### The technical debt radar

Use the radar to decide which debt to pay off first. Place each item by the effort it takes to fix, and by the pain it causes now. Items with little effort and a lot of pain, in the bottom right corner, are the most important. Items with a lot of effort and little pain, in the top left corner, are the least important.
{% </example> %}

{% <stages count={5}> %}
{% <stage img="/images/technical-debt-visible.webp" label="Make it visible"> %}
Collect the debt
{% </stage> %}
{% <stage img="/images/technical-debt-prioritise.webp" label="Prioritise"> %}
Pain and effort
{% </stage> %}
{% <stage img="/images/technical-debt-plan.webp" label="Plan"> %}
Into the backlog
{% </stage> %}
{% <stage img="/images/technical-debt-paydown.webp" label="Pay down"> %}
A bit every sprint
{% </stage> %}
{% <stage img="/images/technical-debt-repeat.webp" label="Repeat"> %}
Keep it under control
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Make it visible.** Collect the technical debt with the team. Write each item on a sticky note or backlog item, and note where it came from and what it costs you now.
2. **Prioritise.** Place the items on the radar by pain and effort, and start with the most painful items that are easiest to fix.
3. **Plan it into the backlog.** Add the debt to the product backlog, and agree with the Product Owner how much of each sprint goes to paying it down.
4. **Pay it down.** Fix the debt a bit at a time, together with the feature work, rather than in a single big clean-up.
5. **Repeat.** When you choose to take a shortcut, add the new debt to the backlog straight away, and review the radar regularly.
{% </steps> %}

## Links we love

Check out these great links which can help you dive a little deeper into running the Technical Debt practice with your team, customers or stakeholders.

- [When your tech debt comes due](https://www.linkedin.com/pulse/when-your-tech-debt-comes-due-kevin-scott/) by Kevin Scott, about LinkedIn's Project Inversion
- [Technical Debt](https://martinfowler.com/bliki/TechnicalDebt.html) by Martin Fowler
- [Impact & Effort Prioritization (Matrix)](/practice/impact-effort-prioritization-matrix/)
- [Definition of Done](/practice/definition-of-done/)
- [Backlog Refinement](/practice/backlog-refinement/)
