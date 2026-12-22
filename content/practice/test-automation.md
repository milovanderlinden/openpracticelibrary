---
title: Test Automation
template: practice.html
lang: en
date: '2021-04-13T00:30:23.187000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Shortening the feedback loop and increasing the quality of code.
  authors:
  - syvanen
  - zenigata
  - itblaked
  - rmarting
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2021-04-13'
  - author: zenigata
    date: '2021-04-13'
  - author: itblaked
    date: '2021-04-13'
  - author: rmarting
    date: '2021-04-13'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  - foundation
  - delivery
  mobiusTag: foundation
  icon: /images/test-automation-illustration.webp
  jumbotronAlt: A screen with a code symbol, connected to three circles, a gear, a cloud and an eye, each with a green tick, that lead to a rocket, with a person below the screen
  people: 1+
  time: Ongoing
  difficulty: moderate
  participants:
  - Team
  area: foundation-technical
---

## Introduction

Test automation lets teams replace slow, manual test cycles in software development with tests that run automatically, every time the code changes. It can include:

- static code analysis
- linting
- unit tests
- end-to-end tests
- configuration and policy checks
- security tests, such as dependency and vulnerability scans and penetration tests

## Why?

- **Better quality.** Practices such as [Test Driven Development](/practice/test-driven-development/) and [Behavior-Driven Development](/practice/behavior-driven-development/) build a shared understanding of what the code should do, and improve its quality.
- **Reliable delivery at speed.** As features are built, you can release them with confidence, without a big manual regression test each time.
- **Fewer bottlenecks.** Without automated tests, work queues up in front of the testers.
- **Faster feedback.** Problems are found early, before changes reach production.
- **A standard approach to testing.** Testing becomes part of how the whole team works, not a separate phase.

## In practice

<div class="practice-example">
<img src="/images/test-automation-pyramid.webp" alt="A test pyramid with three layers: an eye at the narrow top, a cloud in the middle and a gear at the wide base. On the left, a two-headed arrow runs from connected nodes at the top to separate boxes at the bottom; on the right, from a timer at the top to a lightning bolt at the bottom" loading="lazy">
<div class="practice-example__body">

### The test pyramid

Write many small, fast unit tests at the base, fewer service tests in the middle, and only a few user interface tests at the top. Tests higher in the pyramid cover more integration, but are slower and more fragile. Tests lower in the pyramid are isolated and fast. The higher you go, the more you may still test by hand; the lower you go, the more you automate.

</div>
</div>

<div class="practice-example">
<img src="/images/test-automation-value.webp" alt="A balance scale: on one side a pile of many small grey balls, on the other side three large gold stars, which weigh more" loading="lazy">
<div class="practice-example__body">

### Value over numbers

The number of tests says little. Ten tests that check a really important piece of functionality are worth more than a thousand tests that check very little. Measure what your tests protect, not how many there are.

</div>
</div>

### What to automate

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/test-automation-static.webp" alt="" loading="lazy">
<p class="practice-stage__label">Static analysis</p>

Find problems in the code

</div>
<div class="practice-stage">
<img src="/images/test-automation-lint.webp" alt="" loading="lazy">
<p class="practice-stage__label">Linting</p>

Consistent style

</div>
<div class="practice-stage">
<img src="/images/test-automation-unit.webp" alt="" loading="lazy">
<p class="practice-stage__label">Unit tests</p>

Small and fast

</div>
<div class="practice-stage">
<img src="/images/test-automation-e2e.webp" alt="" loading="lazy">
<p class="practice-stage__label">End-to-end</p>

The whole flow

</div>
<div class="practice-stage">
<img src="/images/test-automation-policy.webp" alt="" loading="lazy">
<p class="practice-stage__label">Policy checks</p>

Configuration rules

</div>
<div class="practice-stage">
<img src="/images/test-automation-security.webp" alt="" loading="lazy">
<p class="practice-stage__label">Security</p>

Dependencies and vulnerabilities

</div>
</div>

<div class="practice-steps">

1. **Add the tests to the pipeline.** Automated tests are steps in the [continuous integration](/practice/continuous-integration/) and [continuous delivery](/practice/continuous-delivery/) pipeline, like the other main steps of the software delivery life cycle.
2. **Run fast tests first.** Run quick tests right after the application is built, or when code is pushed or merged in source control. End-to-end and security tests usually run once the software is deployed to a non-production environment.
3. **Run tests in parallel.** Many tests can run at the same time, which shortens the total time a test run takes.
4. **Publish the results.** Publish and visualise the test reports, so everyone can quickly see the state of quality and the results of every step in the life cycle. Code quality and security scanning tools often provide dashboards for this.

</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Test Automation practice with your team, customers or stakeholders.

- [Test Driven Development](/practice/test-driven-development/)
- [Behavior-Driven Development](/practice/behavior-driven-development/)
- [Continuous Integration](/practice/continuous-integration/)
- [Test automation](https://en.wikipedia.org/wiki/Test_automation) on Wikipedia
- [The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html) by Ham Vocke
- Pipeline tools to run the tests: [Tekton](https://tekton.dev/), [Jenkins](https://jenkins.io/) and [Travis CI](https://www.travis-ci.com/)
- Tools with test reporting dashboards: [SonarQube](https://www.sonarsource.com/products/sonarqube/) and [ZAP](https://www.zaproxy.org/)
