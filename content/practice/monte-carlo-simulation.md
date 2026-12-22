---
title: Monte Carlo Simulation
template: practice.html
lang: en
date: '2024-04-25T15:37:02.790000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Assess and manage project uncertainty and risk, enabling better decision-making and improving project outcomes.
  authors:
  - moimero
  - milovanderlinden
  contributors:
  - author: moimero
    date: '2024-04-25'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - insight
  - measure
  mobiusTag: options
  icon: /images/monte-carlo-simulation-illustration.webp
  jumbotronAlt: Two drawn dice on the left, with many coloured lines fanning out from one point to the right, ending in a blue histogram that is highest in the middle
  people: 2+
  time: A few hours to set up, minutes to run
  difficulty: hard
  participants:
  - Project manager
  - Subject matter experts
  - Data analysts or modellers
  - Risk managers
  - Financial analysts
  - Decision makers and stakeholders
  - Project team members
  - Facilitator
---

## Introduction

A Monte Carlo simulation assesses how uncertainty and risk affect a project's schedule, cost or other key metrics. You run the project model many times, often thousands, each time with random values for the uncertain variables, drawn from ranges you define. Together, the runs show the range of possible outcomes and how likely each one is.

<div class="practice-example">
<img src="/images/monte-carlo-simulation-illustration.webp" alt="Two drawn dice on the left, with many coloured lines fanning out from one point to the right, ending in a blue histogram that is highest in the middle" loading="lazy">
<div>

#### Many possible futures

Each line is one run of the simulation with different random values. Counting where all the runs end gives a histogram of possible outcomes: most land in the middle, a few at the extremes.

</div>
</div>

## Why?

- **Account for uncertainty.** Task durations, resource availability and external dependencies all change. A Monte Carlo simulation builds that uncertainty into planning and decisions, leading to more realistic schedules, budgets and risk assessments.
- **Quantify risk.** The range of outcomes shows how likely you are to meet a deadline, stay within budget or reach other objectives.
- **Find the critical areas.** The results show which parts of the project are most sensitive to uncertainty: the tasks, resources or dependencies that need closer attention.
- **Allocate resources better.** Knowing the range of outcomes helps you put resources and contingency where the uncertainty is highest.
- **Make better decisions.** You see the likely effect of different decisions and strategies, and can explain risks and uncertainty to stakeholders more clearly.

## In practice

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/monte-carlo-simulation-variables.webp" alt="" loading="lazy">
<p class="practice-stage__label">Variables</p>

What is uncertain?

</div>
<div class="practice-stage">
<img src="/images/monte-carlo-simulation-distribution.webp" alt="" loading="lazy">
<p class="practice-stage__label">Distributions</p>

How uncertain is it?

</div>
<div class="practice-stage">
<img src="/images/monte-carlo-simulation-run.webp" alt="" loading="lazy">
<p class="practice-stage__label">Run</p>

Thousands of times.

</div>
<div class="practice-stage">
<img src="/images/monte-carlo-simulation-analyse.webp" alt="" loading="lazy">
<p class="practice-stage__label">Analyze</p>

The range of outcomes.

</div>
<div class="practice-stage">
<img src="/images/monte-carlo-simulation-mitigate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Act</p>

Mitigate and optimize.

</div>
<div class="practice-stage">
<img src="/images/monte-carlo-simulation-communicate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Communicate</p>

Share with stakeholders.

</div>
</div>

<div class="practice-steps">

1. **Identify the uncertain variables.** Find the key uncertain variables in your project, such as task durations, resource availability, external dependencies, market conditions, or anything else that could affect the outcome.
2. **Define probability distributions.** For each variable, choose the distribution that represents its uncertainty, see the panel below.

</div>

<div class="practice-example">
<img src="/images/monte-carlo-simulation-distributions.webp" alt="Three cards with distribution curves: an orange triangle with its peak left of centre, a blue bell curve, and a green flat rectangle" loading="lazy">
<div>

#### Common distributions

- **Triangular** (orange): for three-point estimates, optimistic, most likely and pessimistic. Task durations are often modelled this way.
- **Normal or Gaussian** (blue): for data that follows a bell-shaped curve.
- **Uniform** (green): for values that are equally likely anywhere in a range.

</div>
</div>

<div class="practice-steps" style="--step-start: 2">

3. **Set up the simulation.** Build the model in a simulation tool, such as Microsoft Excel, Palisade @RISK, Oracle Crystal Ball, Simul8, AnyLogic, Python or R. Enter the uncertain variables with their distributions.
4. **Define the parameters.**
   - **Number of iterations.** More iterations give more accurate and reliable results, but need more computing power.
   - **Confidence level.** Usually 90% or 95%.
5. **Run the simulation.** The tool samples random values for each variable and calculates the outcome of every iteration.
6. **Analyze the results.** Calculate summary statistics, such as the mean, standard deviation and percentiles of duration, cost and resource use. Visualize the results in charts and histograms to see how variable and uncertain the outcomes are.

</div>

<div class="practice-example">
<img src="/images/monte-carlo-simulation-results.webp" alt="A drawn histogram of simulation results. A red dashed line cuts off the grey bars on the left; the blue bars to the right of it are highlighted, with a red arrow pointing right to a green tick" loading="lazy">
<div>

#### Reading the results

The highlighted bars to the right of the dashed line are the runs that reach a given result, for example 25 or more items finished in the next 20 days. If they make up 95% of all runs, you can say: "There is a 95% chance the team will finish 25 or more items in the next 20 days."

</div>
</div>

<div class="practice-steps" style="--step-start: 6">

7. **Identify risks and opportunities.** Find the parts of the project most sensitive to uncertainty and risk. Assess their impact on the objectives, and look for ways to mitigate or exploit them.
8. **Optimize the plans.** Use the insights to adjust schedules, budgets, resource allocation or contingency plans. Consider alternative strategies or scenarios.
9. **Communicate the results.** Share the findings with stakeholders: the level of uncertainty and risk, and what it means for planning and decisions. Charts and histograms help explain complex information.

</div>

{{ <youtube id="F507_UiCOyU" title="Monte Carlo Simulation Explained" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Monte Carlo Simulation practice with your team, customers or stakeholders.

- [Monte Carlo forecasting explained](https://www.scrum.org/resources/monte-carlo-forecasting-explained) on Scrum.org: Thomas Schissler and Glaudia Califano explain how to use Monte Carlo simulations for probabilistic forecasts in product delivery.
