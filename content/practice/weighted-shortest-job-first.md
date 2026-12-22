---
title: Weighted Shortest Job First
template: practice.html
lang: en
date: '2021-04-13T08:58:44.242000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Assess and agree on the priority of backlog items, based on numbers.
  authors:
  - nick-woods
  - milovanderlinden
  contributors:
  - author: nick-woods
    date: '2021-04-13'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - insight
  - options
  - value
  mobiusTag: options
  icon: /images/weighted-shortest-job-first-illustration.webp
  jumbotronAlt: A drawn fraction - a gold coin, an hourglass and a green shield added together above the line, and a cardboard box below it
  people: 3 to 10
  time: 1 to 2 hours
  difficulty: moderate
  participants:
  - Product owner
  - The team
  - Stakeholders
---

## Introduction

Weighted Shortest Job First (WSJF) is a way to find the backlog items that give the most benefit for the smallest amount of work. Those are the items to deliver first.

The benefit is expressed as the cost of delay: what it costs not to have something. If you don't fix something and it causes damage, the cost of fixing it grows over time. If you delay something that would have earned money, you lose that income for as long as it is not ready.

You calculate the cost of delay by adding up three scores:

**Cost of delay = business value + time criticality + risk reduction or opportunity enablement**

Then you divide the cost of delay by the job size. This favours jobs that bring a lot of benefit but are small:

**WSJF = cost of delay ÷ job size**

Don Reinertsen described the method in his book The Principles of Product Development Flow, as an evolution of the earlier "shortest job first" method. The Scaled Agile Framework (SAFe) made it popular.

## Why?

WSJF is a great way to take big, rough work items, work out their details, and agree on a shared and objective priority. That priority is easy to explain to stakeholders and other interested people.

When you run the exercise with the whole team, you get a more rounded view of the priority and the order of the work. It also helps the team understand why some items are more urgent than others.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/weighted-shortest-job-first-value.webp" alt="" loading="lazy">
<p class="practice-stage__label">Business value</p>

How much is it worth to users and the business?

</div>
<div class="practice-stage">
<img src="/images/weighted-shortest-job-first-time.webp" alt="" loading="lazy">
<p class="practice-stage__label">Time criticality</p>

Does the value drop if it is late?

</div>
<div class="practice-stage">
<img src="/images/weighted-shortest-job-first-risk.webp" alt="" loading="lazy">
<p class="practice-stage__label">Risk reduction</p>

Does it reduce risk or open up opportunities?

</div>
<div class="practice-stage">
<img src="/images/weighted-shortest-job-first-size.webp" alt="" loading="lazy">
<p class="practice-stage__label">Job size</p>

How big is the job?

</div>
</div>

<div class="practice-example">
<img src="/images/weighted-shortest-job-first-example.webp" alt="Three drawn house repairs in rows: a leaking roof with three coins and one hourglass, a double-glazed window with two coins and two hourglasses, and a brick wall with one coin and three hourglasses" loading="lazy">
<div class="practice-example__body">

### Which would you fix first?

Imagine three repairs to a house. Fixing the leaking roof brings three times the benefit and takes one unit of time. Double glazing the windows brings twice the benefit and takes two units of time. Insulating a wall brings one unit of benefit and takes three units of time.

The roof scores 3, the windows 1 and the wall one third. Fix the roof first.

</div>
</div>

<div class="practice-steps">

1. **Score the business value.** Find the item on your list with the lowest value and give it a 1. Then take the next item, decide whether it is equally or more valuable, and score it relative to the first. Use the Fibonacci sequence (1, 2, 3, 5, 8, 13 and so on): the bigger the number, the bigger the uncertainty.
2. **Score the time criticality.** Score all items in the same way.
3. **Score the risk reduction or opportunity enablement.** Score all items in the same way again.
4. **Add up the cost of delay.** For each item, add the three scores together.
5. **Size the jobs.** With the team that will do the work, give the smallest job a 1 and size the other items relative to it.
6. **Calculate the WSJF.** Divide the cost of delay by the job size. The higher the score, the higher the priority.

</div>

Don't spend too long debating the exact score of each item. Sticking to the Fibonacci sequence helps.

You'll notice that the job size plays a big role in the final priority. When you have your scores, review the backlog: you may find that most of the value of a large item comes from a smaller slice of it.

For more about scoring items relative to each other, see [Relative Sizing](/practice/relative-estimation/). For a lighter way to prioritise with cost of delay, see [VUE your priorities](/practice/vue-your-priorities/).

## Links we love

- [WSJF](https://framework.scaledagile.com/wsjf) in the Scaled Agile Framework
- [Using Cost of Delay to Quantify Value and Urgency](https://www.infoq.com/news/2015/02/cost-of-delay/) by Ben Linders
