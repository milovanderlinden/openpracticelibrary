---
title: Funnel Analysis
template: practice.html
lang: en
date: '2018-12-18T18:44:11.338000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Go all the way ... through the funnel
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-22'
  area: delivery-measure-and-learn
  tags: []
  perspectives:
  - product-ownership
  icon: /images/funnel-analysis-illustration.webp
  jumbotronAlt: A drawn funnel with many blue dots in its wide top and fewer green dots in its narrow neck. A few grey dots have fallen out beside it, and a green tick sits at the bottom
  people: 2+
  time: 2-10 days
  difficulty: moderate
  participants:
  - Product Owner
  - Data Scientist/Analyst
  - DevOps Team
  mobiusTag: delivery
---

## Introduction

Funnel Analysis studies how many people get through each step of a user journey. It usually follows a flow in an application towards a specific goal, such as buying an item in a web shop. The analysis shows how many users complete all the steps of a purchase, and how many drop off at each step: the fallout rate.

<div class="practice-example practice-example--wide">
<img src="/images/funnel-analysis.webp" alt="A hand drawing of a funnel lying on its side. Above it the steps product views, customise product, add to cart, checkout and purchase. Inside it the percentages 100%, 50%, 30%, 10% and, at the narrow end, goal" loading="lazy">
<div>

#### A web shop funnel

Of all the people who view a product, half customise it, 30% add it to their cart, 10% reach the checkout, and fewer still complete the purchase. The steps with the biggest drop are where you can improve the most.

</div>
</div>

Funnel Analysis is an effective way to analyse conversion and fallout in applications. It is also used to compare the performance of similar products, such as web shops.

## Why?

- **Fast feedback.** It is a feedback loop: the team quickly learns how its changes work out in real use.
- **Benchmarking.** It lets you compare similar products.
- **Decisions based on data.** It gives product teams objective, data-informed criteria for decisions about the design, features and behaviour of the product.
- **Real impact.** Followed carefully over time, the analysis shows the real effect of product and feature changes, both positive and negative.
- **Innovation accounting.** It is one of the practices that let you "tune the engine" and do innovation accounting, as described in [The Lean Startup by Eric Ries](https://theleanstartup.com/).
- **Better outcomes.** It helps improve the performance of the product, the user experience and the business outcomes for your organisation.

<div class="practice-example">
<img src="/images/funnel-analysis-steps.webp" alt="Five bars that get shorter from left to right, each under a symbol: an eye for viewing, a gear for customising, a cart, a payment card and a green tick for the purchase. A pale red block on top of each bar shows how many people dropped off at that step. The last bar is green" loading="lazy">
<div>

#### Where do people drop off?

Each bar shows how many people reach a step. The pale part shows who dropped off since the step before. Look for the biggest drops: they tell you where to focus.

</div>
</div>

## In practice

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/funnel-analysis-goal.webp" alt="" loading="lazy">
<p class="practice-stage__label">1. Define the goal</p>

Choose the goal and the steps users take to reach it.

</div>
<div class="practice-stage">
<img src="/images/funnel-analysis-collect.webp" alt="" loading="lazy">
<p class="practice-stage__label">2. Collect data</p>

Measure how many users reach each step.

</div>
<div class="practice-stage">
<img src="/images/funnel-analysis-dropoff.webp" alt="" loading="lazy">
<p class="practice-stage__label">3. Find the drop-offs</p>

Calculate the conversion and fallout for every step.

</div>
<div class="practice-stage">
<img src="/images/funnel-analysis-experiment.webp" alt="" loading="lazy">
<p class="practice-stage__label">4. Experiment</p>

Try changes at the weakest steps, for example with A/B tests.

</div>
<div class="practice-stage">
<img src="/images/funnel-analysis-decide.webp" alt="" loading="lazy">
<p class="practice-stage__label">5. Decide</p>

Compare the funnels and decide what to keep.

</div>
</div>

Funnel Analysis is fed with data from [A/B Testing](/practice/split-testing-a-b-testing/) and [Multi-vari Testing](/practice/split-testing-multivari-testing/), and can be one of the last steps of experiments that start with [Design of Experiments](/practice/design-of-experiments/). [Feature Flags](/practice/feature-toggles/) help a lot: you can change the application based on live data and see whether a change affects the outcome. [Cohort Analysis](/practice/cohort-analysis/) adds another view, by comparing groups of users over time.

<div class="practice-example">
<img src="/images/funnel-analysis-compare.webp" alt="Two funnels drawn as stacked bars, joined by an arrow. In the second funnel the third bar is green and much wider than in the first, and the bars below it are wider too" loading="lazy">
<div>

#### Before and after

Compare the funnel before and after a change. Here, a change to the third step (adding to the cart) keeps more people in the funnel, and that carries through to more purchases.

</div>
</div>

The analysis is the last step before a decision. It aims to give actionable insight into how the team can improve the product further, and into the effect of past changes.

## Links we love

Check out these great links which can help you dive a little deeper into running the Funnel Analysis practice with your team, customers or stakeholders.

- [Wikipedia: Funnel analysis](https://en.wikipedia.org/wiki/Funnel_analysis)
- [The Lean Startup by Eric Ries](https://theleanstartup.com/)
- [Split Testing A B Testing](/practice/split-testing-a-b-testing/)
- [Split Testing - Multivariate Testing](/practice/split-testing-multivari-testing/)
- [Design Of Experiments](/practice/design-of-experiments/)
- [Feature Flag](/practice/feature-toggles/)
- [Cohort Analysis](/practice/cohort-analysis/)
