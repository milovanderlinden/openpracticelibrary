---
title: Blue Green Deployments
template: practice.html
lang: en
date: '2018-12-18T18:56:38.846000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Always have a fall back solution
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-21'
  tags: []
  mobiusTag: delivery
  icon: /images/blue-green-deployments-illustration.webp
  jumbotronAlt: Users connect to a router, which sends their traffic to the blue environment with version 1.1, while the green environment with version 1.0 stands by for a roll back
  participants:
  - DevOps Team
  area: delivery-deliver
  people: 2+
  time: 2+ hours
  perspectives:
  - product-ownership
  difficulty: moderate
---

## Introduction

Releasing a new version can feel like changing the engine of a plane in flight. Blue Green Deployment takes away most of that pressure. It relies on two production environments being available to the team.

One of them, let's call it **green**, is operational: it takes the load from the reverse proxy, load balancer or router. The other one, **blue**, is a copy that is upgraded to the new version. When blue is ready, the router simply sends the traffic there instead.

## Why?

- **Fast feedback.** This is a feedback loop practice: the team gets prompt feedback from real-life use of their changes. It enables [Continuous Delivery](/practice/continuous-delivery/).
- **Safety for complex releases.** It removes the time pressure, and reduces downtime to practically zero.
- **Customers don't notice.** Provided the new version performs on par, users see no glitches or unavailability of the service or product.
- **An instant way back.** If the new version has adverse effects, the team can roll back immediately, which limits the negative impact on customers.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/blue-green-deployments-deploy.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Deploy to blue</p>

Green serves the users. Install the new version on blue, without the rush of downtime.

</div>
<div class="practice-stage">
<img src="/images/blue-green-deployments-test.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Test blue</p>

Run smoke tests and checks on blue, while green keeps serving the users.

</div>
<div class="practice-stage">
<img src="/images/blue-green-deployments-switch.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Switch</p>

Point the router to blue. The users now get the new version.

</div>
<div class="practice-stage">
<img src="/images/blue-green-deployments-rollback.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Roll back if needed</p>

If something goes wrong, point the router back to green, instantly.

</div>
</div>

### Step by step

<div class="practice-steps">

1. **Deploy the new version to blue.** The team can perform all tasks for the upgrade on the blue environment, without the rush of downtime. Green keeps serving the users.
2. **Test blue.** Make sure blue passes all kinds of smoke tests and checks before any user sees it.
3. **Switch the router.** Redirect the reverse proxy, load balancer or router to point to blue.
4. **Watch, and keep green ready.** If things go wrong, switch back to the stable green environment instantly. If everything works fine, the now outdated green environment serves as the blue one for the next release.

</div>

### Things to consider

- **Data.** Both environments often share a database. Make sure database changes work with both the old and the new version, so you can still switch back.
- **Sessions and long-running work.** Decide what happens to users who are in the middle of something when you switch.
- **Cost.** You need two production environments, or at least enough capacity to run both versions side by side for a while.

### Related practices

Blue Green Deployment switches all users at once. A [Canary Release](/practice/canary-release/) moves a small group of users to the new version first. [Feature Toggles](/practice/feature-toggles/) and [Dark Launches](/practice/dark-launches/) let you release code without exposing new features to everyone straight away.

## Links we love

Check out these great links which can help you dive a little deeper into running the Blue Green Deployments practice with your team, customers or stakeholders.

- [BlueGreenDeployment](https://martinfowler.com/bliki/BlueGreenDeployment.html) by Martin Fowler
- [Blue-green Deployments, A/B Testing, and Canary Releases](http://blog.christianposta.com/deploy/blue-green-deployments-a-b-testing-and-canary-releases/) by Christian Posta
- [Continuous Delivery](/practice/continuous-delivery/)
- [Feature Toggles](/practice/feature-toggles/)
- [Canary Release](/practice/canary-release/)
- [Dark Launches](/practice/dark-launches/)
