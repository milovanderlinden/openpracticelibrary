---
title: Split Testing - Multivariate Testing
template: practice.html
lang: en
date: '2018-12-17T21:55:06.953000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Quantitatively test how multiple factors influence the success of a design
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-17'
  - author: milovanderlinden
    date: '2026-12-22'
  area: delivery-measure-and-learn
  perspectives:
  - product-ownership
  icon: /images/multivariate-testing-illustration.webp
  jumbotronAlt: A drawn group of people fanning out over four versions of a web page, combining an orange circle or a red triangle with a green square or blue rounded button, next to a bar chart where one bar is much taller and has a green tick
  people: 2+
  time: 2 to 12 weeks
  difficulty: hard
  participants:
  - Product Owner
  - Data Scientist
  - UX Designer
  - DevOps Team
  tags:
  - validate
  - measure
  mobiusTag: delivery
---

## Introduction

Multivariate testing, also called multi-variable testing, shows how several factors together influence how well a product performs.

In an [A/B test](/practice/split-testing-a-b-testing/) you compare two versions that differ in one factor. In a multivariate test, the versions differ in several factors at once, for example both the main image and the button. As in A/B testing, all versions run live in production, and users are randomly sent to one of them.

## Why?

- **Saves time and effort:** with many factors at play, testing them one at a time with A/B tests takes a huge number of tests, or becomes impossible.
- **Shows how factors interact:** an A/B test can't tell you whether two changes reinforce or cancel each other out. A multivariate test can.
- **Finds the best combination:** the result tells you which combination of factors, such as features, performs best.

That makes it an important practice when you are deciding whether to pivot a product.

## In practice

{% <stages count={5}> %}
{% <stage img="/images/multivariate-testing-factors.webp" label="Factors"> %}
What to vary
{% </stage> %}
{% <stage img="/images/multivariate-testing-combine.webp" label="Combine"> %}
Build versions
{% </stage> %}
{% <stage img="/images/multivariate-testing-split.webp" label="Split"> %}
Random users
{% </stage> %}
{% <stage img="/images/multivariate-testing-analyse.webp" label="Analyse"> %}
Effects and interplay
{% </stage> %}
{% <stage img="/images/multivariate-testing-best.webp" label="Best"> %}
Winning combination
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Choose the factors.** Pick the factors you think influence performance, and the values to test for each, for example two main images and two button styles.
2. **Build the versions.** Combine the values into versions of the product. Two factors with two values each give four versions.
3. **Split the traffic.** Make all versions available in production and send each user randomly to one of them. Collect the raw data on how users interact with each version.
4. **Analyse the results.** Use analysis of variance (ANOVA, or MANOVA for several outcomes) to find the effect of each factor, and of the factors together.
5. **Pick the best combination.** Roll out the version that performs best, and use it as the start for your next test.
{% </steps> %}

A multivariate test needs much more traffic than an A/B test, because the users are spread over more versions. Without enough data for statistically significant results, the results won't represent all your users, and won't mean much.

{% <example img="/images/multivariate-testing-factorial.webp" alt="A drawn comparison: on the left, four versions of a web page that combine two images and two buttons, each with a green tick; on the right, the same four, but only two are clear and ticked while the other two are faded"> %}
### Full or fractional?

- **Full factorial testing** tests every possible combination of the factors (left). It gives the most complete answer, but needs the most traffic.
- **Fractional factorial testing** tests only some of the combinations (right), chosen so you can still estimate the main effects.
- **Taguchi testing** chooses the partial set of combinations with heuristics or other methods.
{% </example> %}

## Links we love

Check out these great links which can help you dive a little deeper into running the Split Testing - Multivariate Testing practice with your team, customers or stakeholders.

- [Multivariate testing 101: a scientific method of optimizing design](https://www.smashingmagazine.com/2011/04/multivariate-testing-101-a-scientific-method-of-optimizing-design/) by Paras Chopra, on Smashing Magazine
- [Multivariate testing in action: five simple steps to increase conversion rates](https://www.smashingmagazine.com/2010/11/multivariate-testing-in-action-five-simple-steps-to-increase-conversion-rates/) by Paras Chopra, on Smashing Magazine
- [Split Testing - A/B Testing](/practice/split-testing-a-b-testing/)
- [Design of Experiments](/practice/design-of-experiments/)
