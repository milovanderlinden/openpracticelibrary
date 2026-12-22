---
title: Continuous Deployment
template: practice.html
lang: en
date: '2018-09-10T08:38:12.013000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Deploying changes more frequently to get faster end-user feedback.
  authors:
  - syvanen
  - zenigata
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2018-09-10'
  - author: zenigata
    date: '2018-09-10'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/continuous-deployment-illustration.webp
  jumbotronAlt: Two team members send a change through a pipeline with three green ticks and an automatic green gear, straight into production, shown as a screen with a rising graph. A dotted arrow runs from production back to the team
  people: 1+
  difficulty: moderate
  participants:
  - Team members
  area: foundation-technical
---

## Introduction

With Continuous Deployment (CD), every change that passes the automated pipeline goes to production by itself, without anyone pressing a button. It is the next step after [Continuous Integration](/practice/continuous-integration/) and [Continuous Delivery](/practice/continuous-delivery/). Where Continuous Delivery makes every change *ready* to release, Continuous Deployment *releases* it.

That only works when the software can be released at any moment. So the development team keeps the code and its configuration deployable at all times, and the configuration of the software and the orchestration of its deployment become part of the team's work.

<div class="practice-example">
<img src="/images/continuous-deployment-loop.webp" alt="A loop of five circles with arrows between them: code brackets for develop, a gear for build, a flask for test, a rocket for deploy and a rising line for monitor, which leads back to develop" loading="lazy">
<div>

#### A loop without a hand-off

Develop, build, test, deploy and monitor follow each other without waiting for a person. What the team learns from monitoring production goes straight into the next change. The loop is only as fast and as safe as its slowest and weakest step, so every step is automated.

</div>
</div>

## Why?

- **Deployable beats new.** The team keeps the code and configuration deployable, and gives that priority over new features.
- **Fast feedback from users.** A change reaches users minutes after it is merged, so the team learns quickly whether it helps.
- **Every feature ships when it's done.** Nothing waits for a release date or a release train.
- **Everything as code.** Configuration and deployment orchestration have to be automated, which brings [Everything as Code](/practice/everything-as-code/) with it.
- **Fast recovery.** Small changes are easy to roll back, and the same automation that deploys a change can undo it.

## In practice

Continuous Deployment needs close collaboration between everyone involved in building, deploying and running the software. Everything related to deployment is automated as far as possible.

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/continuous-deployment-merge.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Merge</p>

A small change is merged to the main branch.

</div>
<div class="practice-stage">
<img src="/images/continuous-deployment-checks.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Check</p>

The pipeline runs every check.

</div>
<div class="practice-stage">
<img src="/images/continuous-deployment-deploy.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Deploy</p>

It goes to production, followed by a smoke test.

</div>
<div class="practice-stage">
<img src="/images/continuous-deployment-monitor.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Monitor</p>

Watch it, and roll back when it misbehaves.

</div>
</div>

<div class="practice-steps">

1. **Get Continuous Delivery right first.** The pipeline must already produce a release you would trust to go live. If people still check each release by hand, automate those checks before you take the button away.
2. **Keep changes small.** Merge small changes often. Each one is easy to understand, test and undo.
3. **Hide unfinished work.** As new code goes to production right away, use [feature toggles](/practice/feature-toggles/) and [dark launches](/practice/dark-launches/) to keep work that isn't ready out of users' sight.
4. **Deploy automatically, and smoke test.** After every deployment, run a few quick tests against production to confirm that the main functions still work.
5. **Release gradually.** [Canary releases](/practice/canary-release/) and [Blue Green Deployments](/practice/blue-green-deployments/) limit the impact of a bad change and make it quick to switch back.
6. **Watch and roll back.** Monitor the application and react to what you see, preferably automatically.

</div>

<div class="practice-example practice-example--wide">
<img src="/images/continuous-deployment-monitoring.webp" alt="A monitoring screen with two graphs, response time on top and errors below. Right after a blue dashed line, the deployment, both graphs rise; at an orange dashed line, the rollback, both drop to normal again. On the right, an alert bell leads to a green rollback arrow" loading="lazy">
<div>

#### Watch every deployment

Continuous Deployment needs good monitoring of the application. Make the monitoring visible, and mark each deployment on it, so that a change in response times or in the ratio of errors to successes is spotted as soon as a new version is rolled out. Better still, let an alert trigger the rollback.

In the drawing, the blue dashed line marks a deployment. Response times (top) and errors (bottom) go up right after it, an alert fires, and the orange dashed line marks the automatic rollback to the previous version.

</div>
</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Continuous Deployment practice with your team, customers or stakeholders.

- [CI/CD Open Practice Podcast Episode](https://anchor.fm/openpracticelibrary/episodes/CICD-w-Tyler-Auerbeck-ejr13l)
- [Continuous Integration](/practice/continuous-integration/)
- [Continuous Delivery](/practice/continuous-delivery/)
- [Feature Toggles](https://martinfowler.com/articles/feature-toggles.html), by Pete Hodgson on martinfowler.com
- [Dark Launches](/practice/dark-launches/)
