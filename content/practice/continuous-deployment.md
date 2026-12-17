---
title: Continuous Deployment
template: practice.html
lang: en
date: '2018-09-10T08:38:12.013000+00:00'
extra:
  subtitle: Deploying changes more frequently to get faster end-user feedback.
  authors:
  - syvanen
  - zenigata
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/continuousdeployment_original.webp
  people: 1+
  difficulty: moderate
  participants:
  - Team members
  area: foundation-technical
---

## What Is

With Continuous Deployment (CD), the development team maintains software so that it can be released to production at any moment, specifically on demand. This practice builds on top of [Continuous Integration](/practice/continuous-integration/) and [Continuous Delivery](/practice/continuous-delivery/). As a result, the software configuration and deployment orchestration becomes part of the development team's duty.

## Why Do

* The development team maintains deployable code and configuration over new features.
* It enables fast feedback from end users.
* Each feature can be pushed out after completion.
* It enforces everything as code practices as configuration and deployment orchestration needs to be part of the automation.
* It enables fast rollbacks and recovery from failures.

## How To

The practice needs close collaboration of everyone involved in deployment and delivery of the software to production. Everything related to the deployment needs to me automated as much as possible. As new features are pushed to production right away, the use of [feature toggles](https://martinfowler.com/articles/feature-toggles.html) and [dark launches](/practice/dark-launches/) becomes important.
Continuous Deployment also needs a good level of monitoring of the application. These monitors should be visualised so that changes to response times or error to success rates can be quickly spotted when new deployment is rolled out.

## Media

![](/images/continuous%20deployment.webp)

## Links we love

Check out these great links which can help you dive a little deeper into running the Continuous Deployment practice with your team, customers or stakeholders.

- [CI/CD Open Practice Podcast Episode](https://anchor.fm/openpracticelibrary/episodes/CICD-w-Tyler-Auerbeck-ejr13l)
- [Continuous Integration](/practice/continuous-integration/)
- [Continuous Delivery](/practice/continuous-delivery/)
- [feature toggles](https://martinfowler.com/articles/feature-toggles.html)
- [Dark Launches](/practice/dark-launches/)
