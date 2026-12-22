---
title: Design of Experiments
template: practice.html
lang: en
date: '2018-11-08T15:37:34.730000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Learn Fast, Move Even Faster
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-11-08'
  - author: milovanderlinden
    date: '2026-12-21'
  tags: []
  mobiusTag: options
  icon: /images/design-of-experiments-illustration.webp
  participants:
  - Product Manager/Product Owner
  - UXD
  - team members
  - business people
  area: options
  people: 2+
  time: 60+ min
  perspectives:
  - product-ownership
  difficulty: hard
  jumbotronAlt: A hypothesis card leads to three test tubes and a flask, and on to a yellow circle with a tick, what was learned
---

## Introduction

Every idea for a new product, service or feature starts as an assumption: we believe that this change will make things better, for growth, revenue or the user's experience. Traditional approaches place their bets on a return-on-investment analysis, which adds even more assumptions.

Design of Experiments takes another route. It turns ideas, hypotheses and assumptions into a clear set of experiments that the team can run to find out, as early as possible, whether they hold. Each experiment is designed to teach the team something.

<div class="practice-example practice-example--wide">
<img src="/images/design-of-experiments-loop.webp" alt="A loop of three circles around a yellow lightbulb, the idea: a blue gear for build, an orange rising line for measure, and a green circular arrow for learn, with arrows from build to measure to learn and back to build" loading="lazy">
<div>

#### Build, measure, learn

Design of Experiments is how a team runs the Build-Measure-Learn loop from [Lean Startup](https://en.wikipedia.org/wiki/Lean_startup). Each turn of the loop answers one question. Some experiments stay open until the team has proof from the real world, for example from a [split test](/practice/split-testing-a-b-testing/).

</div>
</div>

## Why?

- **Learn fast, at low risk.** Small, safe experiments advance a solution without betting everything on one idea.
- **Evolve the product quickly.** Results show which direction to take next, or when to pivot.
- **Drive innovation,** in existing products as well as new ones.
- **Autonomy with alignment.** Teams deliver on leadership's intent by placing small bets, instead of waiting for a big decision.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/design-of-experiments-hypothesis.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Hypothesis</p>

Write down what you believe.

</div>
<div class="practice-stage">
<img src="/images/design-of-experiments-design.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Design</p>

Define conditions, pass and measures.

</div>
<div class="practice-stage">
<img src="/images/design-of-experiments-run.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Run</p>

Make the change and collect data.

</div>
<div class="practice-stage">
<img src="/images/design-of-experiments-learn.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Learn</p>

Analyse, decide, design the next one.

</div>
</div>

An experiment usually changes only a small part of the product or service, to see how that change affects your goals, your [target outcomes](/practice/target-outcomes/). One idea may need more than one experiment: the number depends on what you want to learn and how many distinct changes you make.

<div class="practice-example practice-example--wide">
<img src="/images/design-of-experiments-card.webp" alt="An experiment card with seven rows, each with its own colour and icon: a lightbulb for the hypothesis, a clock for the current condition, a target for the target condition, a warning sign for the obstacles, a green tick for pass, a rising line for the measures, and a circular arrow for the learning" loading="lazy">
<div>

#### Design the experiment

The format doesn't matter much; there are many canvases, such as the [Experiment Canvas](/practice/experiment-canvas/). What matters is the content. A good experiment has at least:

- **Hypothesis:** one sentence, often stating an assumption.
- **Current condition:** the situation now, as measurable as possible.
- **Target condition:** what you're trying to achieve, as measurable as possible.
- **Obstacles:** what could prevent you from reaching the target, or add interference and noise.
- **Pass:** what counts as a positive result. You may not reach the target; what change is big enough to confirm the hypothesis?
- **Measures:** how you'll measure progress.
- **Learning:** always capture the outcome and what you learned. Ideally it leads to new, better experiments.

For example, for a web shop: *we believe that showing the delivery date on the product page will make more visitors buy.* Now, 2.0% of the visitors to a product page place an order; the target is 2.5%. Holiday traffic and a running marketing campaign can add noise. The experiment passes at 2.3% or more, if the difference is statistically significant after two weeks. The measure is orders per product page visit, in an A/B test where half of the visitors see the date.

</div>
</div>

<div class="practice-steps">

1. **Collect the ideas, hypotheses and assumptions** that matter most, for example from [Event Storming](/practice/event-storming/), [empathy maps](/practice/empathy-mapping/) or user research, framed as [How Might We](/practice/hmw/) questions.
2. **Prioritise** them, for example with an [Impact-Effort](/practice/impact-effort-prioritization-matrix/) or [How-Now-Wow](/practice/how-now-wow-prioritization-matrix/) matrix. You can only run so many experiments in the time you have.
3. **Design an experiment** for each one, with the details above. Decide up front how you'll measure the outcome and collect the data: the quality of the conclusions depends on it.
4. **Run it.** Build the change, track it and measure it.
5. **Analyse the results.** Sometimes there is a clear pass or fail; more often you need statistics to see whether the change caused a [significant](https://en.wikipedia.org/wiki/Statistical_significance) difference in the outcome.
6. **Decide what's next:** persevere, pivot or design a follow-up experiment.

</div>

<div class="practice-example practice-example--wide">
<img src="/images/design-of-experiments-results.webp" alt="Three result cards. A rising line with a green tick; a flat line with a red cross; and a zigzag line with a grey question mark" loading="lazy">
<div>

#### What makes an experiment successful

In the drawing: a confirmed hypothesis (the rising line), a rejected one (the flat line), and an unclear result from noisy data (the zigzag). A successful experiment isn't one that proves you right. It's one that gives valid, reliable data and a clear, statistically significant conclusion. A rejected hypothesis teaches you as much as a confirmed one; noisy data teaches you little, so design the experiment to avoid results that are too ambiguous to judge.

</div>
</div>

### Combine it with other practices

Design of Experiments is nothing without execution, so it works best together with other practices.

<div class="practice-example">
<img src="/images/design-of-eperiments.webp" alt="Photo: a hand-drawn flow on paper. Event Storming, empathy maps, user research and other practices lead to How Might We questions, and on to Design of Experiments. One path goes through lightning talks, prototyping and user testing to the top one to three ideas, and a decision: yes goes to the backlog to-do column, no goes back. The other path builds the top one or two ideas, which go on to A/B testing and user testing" loading="lazy">
<div>

#### From idea to production

- **Prototype first.** Experiments are often run first as a prototype and tested with users through [usability testing](/practice/usability-testing/). That way you learn before a single line of code is written.
- **Then test in production.** Experiments in production are the ultimate validation, because they rest on real data and real customer actions. [A/B testing](/practice/split-testing-a-b-testing/) and [multivariate testing](/practice/split-testing-multivari-testing/) are good partners.
- **Funnel them.** Often a set of experiments goes through prototyping and user research first, and only the successful ones are carried forward to production for split testing.

</div>
</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Design of Experiments practice with your team, customers or stakeholders.

- [Experiment Canvas](/practice/experiment-canvas/) and the [Experiment Canvas Miro template](https://miro.com/miroverse/the-experiment-canvas/)
- [Experiment tracker](https://leanchange.org/wp-content/uploads/2015/09/Lean-Change-Management-Experiment-Tracker-1.0.pdf) from Lean Change Management (PDF)
- [Split Testing: A/B Testing](/practice/split-testing-a-b-testing/)
- [Split Testing: Multivariate Testing](/practice/split-testing-multivari-testing/)
- [Design of Experiments from a Lean Six Sigma perspective](https://www.moresteam.com/toolbox/design-of-experiments.cfm)
- [Design of experiments on Wikipedia](https://en.wikipedia.org/wiki/Design_of_experiments)
- [How to Measure Anything: Finding the Value of "Intangibles" in Business](https://www.howtomeasureanything.com/), by Douglas Hubbard
