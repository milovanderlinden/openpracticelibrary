---
title: Canary Release
template: practice.html
lang: en
date: '2018-12-18T19:00:46.071000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Exposing a small number of real users to a new version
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
  mobiusTag: delivery
  icon: /images/canary-release-illustration.webp
  jumbotronAlt: Users connect to a router, which sends 95 percent of the traffic to version 1.0 along a thick line and 5 percent to version 1.1 along a thin line. A yellow canary sits on top of version 1.1
  participants:
  - DevOps Team
  area: delivery-measure-and-learn
  people: 2+
  time: 2+ hours
  perspectives:
  - product-ownership
  difficulty: moderate
---

## Introduction

Miners used to take a canary in a cage down into the coal mine. The bird would react to dangerous gases long before they became life-threatening for the miners: an early warning, in time to get out.

A Canary Release brings that early warning to software. It is a form of [Continuous Delivery](/practice/continuous-delivery/) in which only a small part of the real users of a product is exposed to the new version. The team monitors for regressions, performance issues and other adverse effects, and can easily move those users back to the old, working version if a problem shows up. If all is well, more and more users move to the new version, until everyone is on it.

## Why?

- **Fast feedback from real use.** This is a feedback loop practice: the team gets prompt feedback on its changes from real-life use. It enables [Continuous Delivery](/practice/continuous-delivery/).
- **Safety through a phased roll-out.** The number of users on the new version grows gradually, while the team closely watches the performance of the platform and the risks of regressions, slowness or even downtime.
- **Most customers never notice a problem.** If adverse effects show up, the team rolls back the release before the majority of the customers is affected, even for a short time.

## In practice

{% <stages> %}
{% <stage img="/images/canary-release-deploy.webp" label="1 · Deploy next to the old version"> %}
The new version runs, but no users see it yet.
{% </stage> %}
{% <stage img="/images/canary-release-expose.webp" label="2 · Send a few users"> %}
A small share of real users gets the new version.
{% </stage> %}
{% <stage img="/images/canary-release-monitor.webp" label="3 · Watch and compare"> %}
Errors, response times and resources, next to the old version.
{% </stage> %}
{% <stage img="/images/canary-release-grow.webp" label="4 · Grow, or roll back"> %}
More users at each step, until everyone is on it.
{% </stage> %}
{% </stages> %}

<p class="practice-credit">The canary in the drawings is based on <a href="https://commons.wikimedia.org/wiki/File:Domestic_canary_silhouette.svg">Domestic canary silhouette</a> by Skimel. The drawings with the canary are licensed under <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</p>

### Step by step

{% <steps> %}
1. **Deploy the new version next to the old one.** Both versions run in production. The router, load balancer or a [feature toggle](/practice/feature-toggles/) decides which users get which version.
2. **Expose a small group of users.** Start with a small percentage, or with a group you choose, such as your own staff or one region.
3. **Monitor and compare.** Watch the error rates, response times and resource use of the new version, and compare them with the old one. Agree beforehand what counts as a problem.
4. **Increase step by step, or roll back.** If everything looks good, move more users to the new version, and check again. If something goes wrong, move the users back to the old version right away.
{% </steps> %}

{% <example img="/images/canary-release-rollout.webp" alt="A rollout plan in five steps: 1 percent, staff and test accounts, for an hour; 5 percent, one region, for a day; 25 percent, more regions, for a day; 50 percent, half of all users, for a day; then 100 percent, everyone. Between every step there is a check. If a check fails, everyone moves back to version 1.0" wide={true}> %}
#### A rollout plan

An example of how a team could plan the steps of a Canary Release. Between every step, the team checks the monitoring against limits it agreed on beforehand. When a check fails, everyone moves back to the old version, and the team investigates before trying again.
{% </example> %}

### How it relates to other practices

{% <options count={3}> %}
{% <option> %}
#### A/B Testing

Like a Canary Release, [A/B Testing](/practice/split-testing-a-b-testing/) exposes only part of the users to something new. But A/B Testing usually compares small tweaks of an existing feature, to improve business outcomes. A Canary Release can be a completely new version, and is about technical performance.
{% </option> %}
{% <option> %}
#### Dark Launches

A [Dark Launch](/practice/dark-launches/) also exposes part of the users to a new feature. It focuses on how users react to and use the feature. A Canary Release focuses on the technical performance of the changed product, or of a feature that can be isolated in the architecture.
{% </option> %}
{% <option> %}
#### Blue Green Deployments

[Blue Green Deployments](/practice/blue-green-deployments/) switch all users to the new version at once, with an instant way back. A Canary Release moves users over gradually.
{% </option> %}
{% </options> %}

[Feature Toggles](/practice/feature-toggles/) are an enabling practice: they make it possible to implement Canary Releases in existing products.

## Media

{{ <youtube id="FT2O-qLj9Hc" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Canary Release practice with your team, customers or stakeholders.

- [Canary Release](https://martinfowler.com/bliki/CanaryRelease.html) by Danilo Sato, on Martin Fowler's site
- [Blue-green Deployments, A/B Testing, and Canary Releases](http://blog.christianposta.com/deploy/blue-green-deployments-a-b-testing-and-canary-releases/) by Christian Posta
- [Continuous Delivery](/practice/continuous-delivery/)
- [Split Testing A B Testing](/practice/split-testing-a-b-testing/)
- [Dark Launches](/practice/dark-launches/)
- [Blue Green Deployments](/practice/blue-green-deployments/)
- [Feature Toggles](/practice/feature-toggles/)
