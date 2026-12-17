---
title: Blue Green Deployments
template: practice.html
lang: en
date: '2018-12-18T18:56:38.846000+00:00'
extra:
  subtitle: Always have a fall back solution
  authors:
  - valyonchev
  tags: []
  mobiusTag: delivery
  icon: /images/bluegreendeployments-deliver.webp
  participants:
  - DevOps Team
  area: delivery-deliver
  people: 2+
  time: 2+ hours
  perspectives:
  - product-ownership
  difficulty: moderate
---

## What Is

Blue Green Deployment is a technique in software development which relies on two productive environments being available to the team. One of them, let’s call it “green” is operational and takes load from the reverse proxy (load balancer/router). The other environment, let’s call it “blue” is a copy upgraded to a new version.

![Blue Green Deployment](/images/blue-green.webp)

The team can perform all required task for an upgrade of the product version on the “blue” environment without the rush of downtime. Once the “blue” environment is ready, past all kind of smoke tests and checks, the team simply redirects the reverse proxy (load balancer/router) to point to the “blue” environment.

If everything works fine with the “blue” environment, the now outdated “green” can be used to serve as the “blue” for the next release. If things go bad the team can switch back to a stable environment instantly using the reverse proxy/load balancer/router.

## Why Do

This is a feedback loop practice, which allows the team to get prompt feedback from real life use of their changes. It enables [Continuous Delivery.](/practice/continuous-delivery/)

The practice provides safety for performing complex releases. It removes the time pressure and reduces the downtime to practically zero. This is beneficial for both technical team as for the customers, who will not notice glitches or unavailability of the service/product, provided that the new version is performing at par. In case of adverse effects, it allows the teams to have an instant roll back alternative and limit the negative impact on customers.

## How To

Check out the following links for steps and more:

[Blue-green Deployments, A/B Testing, and Canary Releases](http://blog.christianposta.com/deploy/blue-green-deployments-a-b-testing-and-canary-releases/) by Christian Posta

[BlueGreen Deployments](https://martinfowler.com/bliki/BlueGreenDeployment.html) by Martin Fowler

## Media

![](/images/blue-green.webp)

## Links we love

Check out these great links which can help you dive a little deeper into running the Blue Green Deployments practice with your team, customers or stakeholders.

- [Continuous Delivery](/practice/continuous-delivery/)
- [Feature Toggles](/practice/feature-toggles/)
- [Canary Release](/practice/canary-release/)
- [Dark Launches](/practice/dark-launches/)
- [Blue-green Deployments, A/B Testing, and Canary Releases](http://blog.christianposta.com/deploy/blue-green-deployments-a-b-testing-and-canary-releases/)
- [BlueGreen Deployments](https://martinfowler.com/bliki/BlueGreenDeployment.html)
