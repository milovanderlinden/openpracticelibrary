---
title: Offboarding
template: practice.html
lang: en
date: '2019-09-09T19:22:40.014000+00:00'
updated: '2026-12-22'
extra:
  participants:
  - The team
  subtitle: Practice destroying and re-creating your applications
  authors:
  - pcarney8
  - zenigata
  - milovanderlinden
  contributors:
  - author: pcarney8
    date: '2019-09-09'
  - author: zenigata
    date: '2019-09-09'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  - delivery
  icon: /images/offboarding-illustration.webp
  area: foundation-technical
  people: 1+
  time: 1 to 2 hours, every 1 to 3 weeks
  perspectives: []
  difficulty: moderate
  jumbotronAlt: On the left, a drawn environment of six coloured blocks that has fallen apart; a dashed arrow leads down to a code document, and a green arrow leads from the code up to an identical, neat set of six blocks on the right
  mobiusTag: foundation
---

## Introduction

With [Everything as Code](/practice/everything-as-code/), all infrastructure and configuration live in code, so you can deploy an application in a repeatable, reliable way. Offboarding puts that to the test: deploy your application in one environment, then deploy it again in another. Or destroy the first environment completely, and re-create it from code.

## Why?

- **Trust in your automation:** every time you rebuild from code, you find what the code is missing: a manual step, a forgotten setting, a hidden dependency.
- **Less downtime:** when something breaks for real, the team knows it can rebuild quickly and reliably.
- **More throughput:** reliable, repeatable deployments let the team deliver more, with less effort.
- **Shared knowledge:** when everyone in the team practises it, rebuilding doesn't depend on one person.

## In practice

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/offboarding-code.webp" alt="" loading="lazy">
<p class="practice-stage__label">Code</p>

Everything in code.

</div>
<div class="practice-stage">
<img src="/images/offboarding-deploy.webp" alt="" loading="lazy">
<p class="practice-stage__label">Deploy</p>

From code only.

</div>
<div class="practice-stage">
<img src="/images/offboarding-destroy.webp" alt="" loading="lazy">
<p class="practice-stage__label">Destroy</p>

Or move away.

</div>
<div class="practice-stage">
<img src="/images/offboarding-recreate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Re-create</p>

And fix what fails.

</div>
<div class="practice-stage">
<img src="/images/offboarding-repeat.webp" alt="" loading="lazy">
<p class="practice-stage__label">Repeat</p>

On a cadence.

</div>
</div>

<div class="practice-steps">

1. **Put everything in code.** Infrastructure, configuration and deployment, following [Everything as Code](/practice/everything-as-code/).
2. **Deploy from code.** Deploy the application to an environment using only what is in your repository.
3. **Destroy, or move.** Tear down the environment completely, or pick a different environment to deploy to.
4. **Re-create it.** Deploy again from code. Note everything that fails or needs a manual step, and fix it in code.
5. **Repeat on a cadence.** Do it every one to three weeks, and rotate who does it, so everyone in the team practises it.

</div>

<div class="practice-example">
<img src="/images/offboarding-rounds.webp" alt="Four drawn cards in a row on a timeline, each with the same set of six coloured blocks. Below the blocks, the first card has four bugs, the second two, the third one, and the fourth a green tick" loading="lazy">
<div>

#### Each round finds fewer bugs

Keep repeating until there is nothing left to catch. It gets easier every time.

</div>
</div>

{{ <youtube id="qGCt-fc8GNE" title="Container promotion on Red Hat OpenShift Container Platform in a hybrid cloud" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Offboarding practice with your team, customers or stakeholders.

- [Everything as Code](/practice/everything-as-code/)
- [GitOps](/practice/gitops/)
- [Chaos Engineering](/practice/chaos-engineering/)
- [Blue Green Deployments](/practice/blue-green-deployments/)
