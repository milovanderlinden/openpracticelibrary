---
title: Continuous Integration
template: practice.html
lang: en
date: '2018-08-10T12:22:43+00:00'
updated: '2026-12-21'
extra:
  subtitle: Submit small, frequent changes instead of large, infrequent changes
  authors:
  - tdbeattie
  - rdebeasi
  - mtakane
  - springdo
  - zenigata
  - rmarting
  - itblaked
  - milovanderlinden
  contributors:
  - author: tdbeattie
    date: '2018-08-10'
  - author: rdebeasi
    date: '2018-08-10'
  - author: mtakane
    date: '2018-08-10'
  - author: springdo
    date: '2018-08-10'
  - author: zenigata
    date: '2018-08-10'
  - author: rmarting
    date: '2018-08-10'
  - author: itblaked
    date: '2018-08-10'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/continuous-integration-illustration.webp
  difficulty: moderate
  participants:
  - Team Members
  area: foundation-technical
  people: 1+
  time: Minutes
  jumbotronAlt: A thick blue main line with an arrow. Five short coloured branches leave it and merge back into it a little further on, each with a green tick
---

## Introduction

With Continuous Integration (CI), developers submit small, frequent changes instead of large, infrequent ones. Every change is merged into the shared main branch, and every time, automated build steps and tests run to make sure the code still works as expected. This happens many times a day, so the code base is integrated continuously, rather than in one big and painful step at the end.

<div class="practice-example practice-example--wide">
<img src="/images/continuous-integration-small-changes.webp" alt="Two ways of working. Top: six short branches leave the main line and come back quickly, each with a green tick. Bottom: three long branches, each with many commits, all come back at the same point, marked with a red exclamation mark" loading="lazy">
<div>

#### Small and often, not big and rare

When work stays on a separate branch for weeks, all the changes meet at once when it's merged. Conflicts pile up, and when the build breaks, nobody knows which change did it. When each change is small and merged within a day, it is checked on its own, and a problem is found while the developer still remembers what they changed.

</div>
</div>

## Why?

- **Less busy work, better software.** Automated testing replaces repetitive manual checks, and catches mistakes before they reach anyone else.
- **Fewer integration problems.** Small, regular commits mean small, easy merges.
- **Faster feedback.** A developer knows within minutes whether a change works with everyone else's.
- **Easier for newcomers.** Fast feedback makes it safe for new contributors to make their first changes.
- **It's fun!** Shipping working software in small steps is more enjoyable than waiting for someone to test a giant change by hand.
- **The foundation for what comes next.** [Continuous Delivery](/practice/continuous-delivery/) and [Continuous Deployment](/practice/continuous-deployment/) build on it.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/continuous-integration-code.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Code</p>

Make a small change on a short-lived branch.

</div>
<div class="practice-stage">
<img src="/images/continuous-integration-review.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Review</p>

A colleague reviews and accepts it.

</div>
<div class="practice-stage">
<img src="/images/continuous-integration-build.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Build and test</p>

The automation builds and tests it.

</div>
<div class="practice-stage">
<img src="/images/continuous-integration-feedback.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Feedback</p>

Green: merge. Red: fix it first.

</div>
</div>

<div class="practice-example practice-example--wide">
<img src="/images/continuous-integration-loop.webp" alt="Five cards in a loop: code brackets for a small change, a colleague with a tick for the review, a gear for the build, a flask for the tests and three ticks for the feedback. A dotted arrow runs from the feedback back to the code. Below, a green tick and a red cross" loading="lazy">
<div>

#### The integration loop

The loop is short on purpose: a small change, a quick review, an automatic build and test, and an answer within minutes. Green means the change is merged and the developer starts on the next one. Red means fixing it comes first, before anyone builds more on top of it.

</div>
</div>

The tests and build steps typically run on an automation server such as [Jenkins](https://www.jenkins.io/) or [Travis CI](https://www.travis-ci.com/), or in the pipelines that come with code platforms such as [GitLab CI/CD](https://docs.gitlab.com/ci/) and [GitHub Actions](https://docs.github.com/en/actions). There are also cloud-native solutions for Kubernetes, such as [Tekton](https://tekton.dev/).

<div class="practice-steps">

1. **Keep everything in version control.** The code, the tests, the build scripts and the pipeline itself, as in [Everything as Code](/practice/everything-as-code/).
2. **Automate the build.** One command, or one push, builds the software from scratch, with no manual steps.
3. **Make the build test itself.** Add automated tests that run on every build. [Test-Driven Development](/practice/test-driven-development/) helps you grow them along with the code.
4. **Merge into main at least once a day.** Keep branches short-lived. Unfinished work can be hidden behind [feature toggles](/practice/feature-toggles/) instead of waiting on a branch.
5. **Run the checks on every change,** before and after it is merged. A [code review](/practice/code-review/), or [pairing](/practice/pair-programming/), adds a second pair of eyes.
6. **Keep it fast.** Aim for feedback within about ten minutes. Run the quickest tests first, and move slow ones to a later stage.
7. **Fix a broken build at once.** A red main branch is the team's first priority, because nobody can integrate safely until it is green again.

</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Continuous Integration practice with your team, customers or stakeholders.

- [CI/CD Open Practice Podcast Episode](https://anchor.fm/openpracticelibrary/episodes/CICD-w-Tyler-Auerbeck-ejr13l)
- [Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html), by Martin Fowler
- [Trunk Based Development](https://trunkbaseddevelopment.com/)
- [Jenkins](https://www.jenkins.io/)
- [Travis CI](https://www.travis-ci.com/)
- [Tekton](https://tekton.dev/)
- [GitLab CI/CD Documentation](https://docs.gitlab.com/ci/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
