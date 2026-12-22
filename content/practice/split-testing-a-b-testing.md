---
title: Split Testing - A/B Testing
template: practice.html
lang: en
date: '2018-12-17T22:03:07.370000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Quantitative testing of two alternative designs to learn which better leads to a specific goal
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-17'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - measure
  - validate
  - options
  mobiusTag: options
  icon: /images/split-testing-illustration.webp
  jumbotronAlt: A drawn group of people split by two curved arrows towards two versions of the same web page, one with a green square button and one with a blue rounded button, next to a bar chart where the blue bar is tallest and has a green tick
  participants:
  - Product Owner
  - Data Scientist
  - UX Designer
  - DevOps Team
  area: delivery-measure-and-learn
  people: 2+
  time: Several days
  perspectives:
  - product-ownership
  difficulty: moderate
---

## Introduction

A/B testing, also called split testing, is a randomised experiment that compares two versions of a product. Both versions run live in production at the same time, and each user randomly gets one or the other.

While the test runs, you collect data on traffic, interaction, time spent and other relevant metrics. The change in user behaviour then shows which version performs better against the outcome you set out to improve.

You can test more than two versions, as long as you always compare them in pairs. The two versions in a pair should be identical except for one characteristic. To test several changes at once, see [Split Testing - Multivariate Testing](/practice/split-testing-multivari-testing/).

## Why?

- **Objective decisions:** real user behaviour, not opinion, decides on design, features and behaviour.
- **Simple and fast:** often you can draw a conclusion just by comparing the conversion or activity of the two versions.
- **Tune the engine:** in [The Lean Startup](https://theleanstartup.com/), Eric Ries calls this kind of small, measured improvement "tuning the engine". It improves product performance, the user experience and the results the product brings your organization.

A/B testing has limits, though. The two versions should not differ much, so a bigger change to the product may need many tests.

## In practice

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/split-testing-variants.webp" alt="" loading="lazy">
<p class="practice-stage__label">Variants</p>

One difference

</div>
<div class="practice-stage">
<img src="/images/split-testing-split.webp" alt="" loading="lazy">
<p class="practice-stage__label">Split</p>

Random users

</div>
<div class="practice-stage">
<img src="/images/split-testing-run.webp" alt="" loading="lazy">
<p class="practice-stage__label">Run</p>

At the same time

</div>
</div>

<div class="practice-steps">

1. **Pick a target outcome.** Decide which behaviour you want to change, and which metric shows it, such as sign-ups or purchases.
2. **Create two versions.** Start from the current version and change exactly one thing, such as the colour, shape or text of a button.
3. **Split the traffic.** Randomly send each user to version A or version B. Make sure you compare like with like, for example new users with new users and returning users with returning users (cohorts).
4. **Run both at the same time.** Always run the versions simultaneously, because many factors change over time and could skew the results.

</div>

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/split-testing-measure.webp" alt="" loading="lazy">
<p class="practice-stage__label">Measure</p>

Compare the data

</div>
<div class="practice-stage">
<img src="/images/split-testing-choose.webp" alt="" loading="lazy">
<p class="practice-stage__label">Choose</p>

Keep the winner

</div>
<div class="practice-stage">
<img src="/images/split-testing-repeat.webp" alt="" loading="lazy">
<p class="practice-stage__label">Repeat</p>

Test the next idea

</div>
</div>

<div class="practice-steps" style="--step-start: 4">

5. **Compare the results.** Look at the metric for each version. If there is no significant difference, run the test longer or try a different pair.
6. **Keep the winner.** Roll out the better version to everyone.
7. **Test again.** Use the winner as the starting point for the next test.

</div>

<div class="practice-example">
<img src="/images/split-testing-one-change.webp" alt="A drawn pair of identical web pages, one with a green square button and one with a blue rounded button; the buttons are circled in red, with an equals sign and a cross between the pages, and a mouse pointer on the blue button" loading="lazy">
<div class="practice-example__body">

### Change one thing

Two versions of a page are the same in every way except one, here the button. When the results differ, you know what caused it. If you change several things at once, you can't tell which change made the difference.

</div>
</div>

To release versions to some users and not others, you can use the same techniques as for [Canary Releases](/practice/canary-release/) and [Blue/Green Deployments](/practice/blue-green-deployments/).

{{ <youtube id="zFMgpxG-chM" title="What is A/B Testing? | Data Science in Minutes" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Split Testing - A/B Testing practice with your team, customers or stakeholders.

- [The ultimate guide to A/B testing](https://www.smashingmagazine.com/2010/06/the-ultimate-guide-to-a-b-testing/) by Paras Chopra, on Smashing Magazine
- [The ABCs of A/B testing](https://marketingland.com/the-abcs-of-ab-testing-42554) by Cara Olson, on Marketing Land
- [Blue-green deployments, A/B testing, and canary releases](https://web.archive.org/web/20151224232923/http://blog.christianposta.com/deploy/blue-green-deployments-a-b-testing-and-canary-releases/) by Christian Posta (archived copy)
- [The Lean Startup](https://theleanstartup.com/) by Eric Ries
- [Split Testing - Multivariate Testing](/practice/split-testing-multivari-testing/)
- [Design of Experiments](/practice/design-of-experiments/)
