---
title: Cohort Analysis
template: practice.html
lang: en
date: '2018-12-18T18:46:49.760000+00:00'
updated: '2026-12-21'
extra:
  participants:
  - Product Owner
  - Data Scientist/Analyst
  - DevOps Team
  subtitle: Which group are you in?
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - learn
  icon: /images/cohort-analysis-illustration.webp
  jumbotronAlt: Six coloured groups of people, one per row, next to a triangle of blue squares that grow lighter from left to right. One row is outlined in orange
  area: delivery-measure-and-learn
  time: 2-4 hours
  people: 2+
  perspectives:
  - product-ownership
  difficulty: moderate
  mobiusTag: delivery
---

## Introduction

Cohort analysis is a kind of behaviour analytics that studies the differences in behaviour between groups of people, such as customers or users. These groups are called *cohorts*.

Instead of treating all users as one population, cohort analysis splits them into cohorts that share a common characteristic, and then looks for patterns in their behaviour. The characteristic can come from your main personas, such as skill level, or from the users' timeline with the product: new users, returning users, users who signed up in a given month, and so on.

## Why?

- **A fast feedback loop.** Cohort analysis gives the team prompt feedback on how real people use their changes.
- **Decisions based on data.** It produces actionable insights, which lead to better product decisions than gut feel: whether to improve, enhance, overhaul or discontinue a product or feature.
- **Compare like with like.** By comparing comparable groups, such as users who signed up in the same week, the team sees the impact of a change, instead of an average that mixes old and new users.
- **Part of a sequence.** It is a key practice in a sequence that starts with [design of experiments](/practice/design-of-experiments/), and aims to improve the product's performance in terms of business outcomes. It helps drive improvements towards a concrete, measurable goal, which in the end changes user behaviour.

## In practice

### Running a cohort analysis

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/cohort-analysis-define.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Define cohorts</p>

Group users by a shared characteristic.

</div>
<div class="practice-stage">
<img src="/images/cohort-analysis-metric.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Choose a metric</p>

For example: do they come back?

</div>
<div class="practice-stage">
<img src="/images/cohort-analysis-table.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Build the table</p>

One row per cohort, one column per period.

</div>
<div class="practice-stage">
<img src="/images/cohort-analysis-compare.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Compare</p>

What changed for the newer cohorts?

</div>
</div>

<div class="practice-steps">

1. **Define the cohorts.** Choose the characteristic that splits your users: the week or month they signed up, the channel they came from, or a persona such as skill level.
2. **Choose a metric.** Pick the behaviour that matters for your goal, such as retention (do users come back?), conversion, or the use of a feature.
3. **Build the table.** Put one cohort on each row and one period on each column: week 0, week 1, week 2, and so on. Newer cohorts have fewer periods, which gives the table its triangle shape.
4. **Compare the cohorts.** Look down the columns: do newer cohorts behave differently from older ones? Connect the differences to the changes you made, and decide what to do next.

</div>

<div class="practice-example practice-example--wide">
<img src="/images/cohort-analysis-retention.webp" alt="An example cohort table: weekly retention for six sign-up cohorts, from 1 to 7 March to 5 to 11 April, each with about 1,200 to 1,500 new users. Every cohort starts at 100% in week 0. The first three cohorts keep about 60% in week 1, dropping to 30% by week 5. A dashed line marks 22 March, when a new onboarding was released: the cohorts after it keep 74% and 77% in week 1" loading="lazy">
<div>

#### Reading a cohort table

An example of weekly retention for users who signed up in the same week. Every cohort starts at 100%; the darker a cell, the more of those users came back. On 22 March the team released a new onboarding. In the cohorts after the dashed line, week 1 retention rises from about 60% to about 75%, which shows the change worked. An average over all users would have hidden this.

</div>
</div>

<div class="practice-example">
<img src="/images/cohort-analysis-whiteboard.webp" alt="Photo of a handwritten cohort table on a whiteboard: new users per week in December, with the number of users and the percentage still active in weeks 0 to 4" loading="lazy">
<div>

#### A cohort table on a whiteboard

An example of a cohort table written by hand: four weekly cohorts of new users in December, with the percentage of each cohort that is still active in the weeks after.

</div>
</div>

### Making it a habit

- **Annotate your changes.** Keep track of your releases, marketing activities and campaigns, for example with annotations in your analytics tool or a marketing calendar. That way you can see their impact in your reports, including your cohort analysis.
- **Test your activities.** Run experiments to test audiences, channels and website design by week or by month, for example one marketing channel per month. Schedule half an hour every week to look at your cohort analysis, and check the results of these tests.
- **Drill down on unusual cohorts.** If a metric such as retention rises or drops significantly for a cohort, check your calendar to find the changes that could be driving it. Turn interesting cohorts into custom segments, to dig deeper into their behaviour.

## Links we love

Check out these great links which can help you dive a little deeper into running the Cohort Analysis practice with your team, customers or stakeholders.

- [Design Of Experiments](/practice/design-of-experiments/)
- [Funnel Analysis](/practice/funnel-analysis/)
- [A Beginner's Guide to Cohort Analysis: the Most Actionable (and Underrated) Report on Google Analytics](https://medium.com/analytics-for-humans/a-beginners-guide-to-cohort-analysis-the-most-actionable-and-underrated-report-on-google-c0797d826bf4)
