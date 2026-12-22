---
title: Feature Flag
template: practice.html
lang: en
date: '2018-12-18T19:02:25.307000+00:00'
updated: '2026-12-22'
extra:
  subtitle: AKA Feature Toggle / Bits / Flipping / Controls
  authors:
  - valyonchev
  - tenfourty
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: tenfourty
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-22'
  tags: []
  mobiusTag: options
  icon: /images/feature-toggles-illustration.webp
  jumbotronAlt: A drawn path that splits at a green switch. The switch is on, so a solid green path leads up to a star, while a dotted grey path leads down to a grey box
  participants:
  - Product Owner
  - Product Team
  area: foundation-technical
  people: 1+
  time: 1+ hours
  perspectives:
  - product-ownership
  difficulty: moderate
---

## Introduction

Feature flags, also called feature toggles, bits, flipping or controls, are an engineering practice that lets you **change what your software does without changing and redeploying the code**.

In software, a flag is a value that is either true or false. A feature is a piece of functionality that delivers some kind of value. In its simplest form, a feature flag is just an `if` statement around a piece of functionality.

<div class="practice-example practice-example--wide">
<img src="/images/feature-toggles-config.webp" alt="A configuration file with a green switch that is on, and an arrow to a screen that now shows a yellow banner with a star at the top" loading="lazy">
<div>

#### A simple example

This pseudo-code comes from the [CloudBees guide to feature flags](https://www.cloudbees.com/blog/ultimate-feature-flag-guide), formerly Rollout:

```
if(configFile["IsHoliday"] == true) {
  writeGreetingMessage("Happy holidays!");
}
```

The code reads the variable `IsHoliday` from a configuration file, outside the program's source code. When it is `true`, the code calls `writeGreetingMessage()` with the message "Happy holidays!".

You change what the software does by updating the configuration file while it runs. You don't change or redeploy the code.

</div>
</div>

So feature flags separate **deploying** code from **releasing** a feature. The decision can come from a configuration file, from a screen at runtime, or be made per request, based on the context: a specific user or organisation, for example.

## Why?

- **Experiments.** Show a new feature to some users and not to others, and measure the difference.
- **Safer releases.** Switch a new feature on for a small group first, and switch it off again straight away if it causes problems.
- **Deploy whenever you want.** Unfinished work can go to production switched off, so developers can merge into the main branch every day instead of keeping long-lived branches.
- **Control in production.** Operators can turn off or reduce an expensive or risky feature without a new release.
- **The business decides when.** The product owner can release a feature when it suits the business, not when the deployment happens.

<div class="practice-example">
<img src="/images/feature-toggles-release.webp" alt="A timeline. At the start, a rocket for the deployment with a switch that is off. Further along, three points with switches that are on, with first one person, then two people, then four people above them" loading="lazy">
<div>

#### Deploy first, release later

The code is deployed with the flag switched off: nobody sees the feature yet. Later you switch it on, for one person, for a group, and finally for everyone. If something goes wrong, you switch it off again.

</div>
</div>

## In practice

Feature flags are used in many ways:

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/feature-toggles-canary.webp" alt="" loading="lazy">
<p class="practice-stage__label">Canary releases</p>

Release to a small group first. See [Canary Release](/practice/canary-release/).

</div>
<div class="practice-stage">
<img src="/images/feature-toggles-dark.webp" alt="" loading="lazy">
<p class="practice-stage__label">Dark launches</p>

Run new code in production without users seeing it. See [Dark Launches](/practice/dark-launches/).

</div>
<div class="practice-stage">
<img src="/images/feature-toggles-ab.webp" alt="" loading="lazy">
<p class="practice-stage__label">Experiments</p>

[A/B tests](/practice/split-testing-a-b-testing/) and [multivariate tests](/practice/split-testing-multivari-testing/).

</div>
<div class="practice-stage">
<img src="/images/feature-toggles-kill.webp" alt="" loading="lazy">
<p class="practice-stage__label">Kill switches</p>

Turn something off immediately when it misbehaves.

</div>
<div class="practice-stage">
<img src="/images/feature-toggles-migrate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Migrations</p>

Switch between an old and a new service during a migration or upgrade.

</div>
<div class="practice-stage">
<img src="/images/feature-toggles-trunk.webp" alt="" loading="lazy">
<p class="practice-stage__label">Trunk-based development</p>

Merge unfinished work daily, switched off. See [Continuous Deployment](/practice/continuous-deployment/).

</div>
</div>

### Four kinds of flags

[Pete Hodgson's article on martinfowler.com](https://www.martinfowler.com/articles/feature-toggles.html) sorts feature flags along two dimensions: **how long the flag lives** (days to years) and **how dynamic the decision is** (fixed at deployment, changed by reconfiguring at runtime, or decided for each request).

<div class="practice-example practice-example--wide">
<img src="/images/feature-toggles-kinds.webp" alt="A chart with two axes. Along the horizontal axis the decision becomes more dynamic, along the vertical axis the flag lives longer. A wide area near the bottom left holds a rocket, a tall area in the middle holds a gear, an area at the top right holds a lock and an area at the middle right holds a flask" loading="lazy">
<div>

#### Release, experiment, ops and permission flags

- **Release flags** (rocket) let you ship unfinished or untested code to production, switched off. They should live for days or weeks.
- **Experiment flags** (flask) are used for A/B and multivariate tests. Each user is placed in a group, and at runtime each group gets its own code path. The decision is made per request.
- **Ops flags** (gear) control how the system behaves in operation. You might add one when releasing a feature whose effect on performance is unclear, so operators can turn it off or degrade it quickly. Some live for a long time.
- **Permission flags** (lock) change the features or experience certain users get, such as premium features for paying customers, or alpha and beta features for internal users and beta testers. They often live for years and are decided per request.

</div>
</div>

### Tips

- **Remove flags you no longer need.** Every flag is an extra branch in the code to test and maintain. Plan the removal of a release flag when you add it.
- **Keep track of your flags.** Know which flags exist, who owns them and when they should go.
- **Test both paths.** As long as a flag exists, the code with the flag on and with the flag off must both work.
- **Consider a standard.** [OpenFeature](https://openfeature.dev/) is an open standard for feature flags that works with many tools.

### Combining with other practices

Feature flags make it much easier to do [A/B Testing](/practice/split-testing-a-b-testing/), [Canary Release](/practice/canary-release/) and [Dark Launches](/practice/dark-launches/), where the flag switches the new feature or version on for a certain group of users. They are essential for the [Design of Experiments](/practice/design-of-experiments/) practice, and they work well with [Blue Green Deployments](/practice/blue-green-deployments/) and the [Expand and Contract Pattern](/practice/expand-and-contract-pattern/).

## Links we love

Check out these great links which can help you dive a little deeper into running the Feature Flag practice with your team, customers or stakeholders.

- [Pete Hodgson: Feature Toggles (aka Feature Flags), on martinfowler.com](https://www.martinfowler.com/articles/feature-toggles.html)
- [Wikipedia: Feature toggle](https://en.wikipedia.org/wiki/Feature_toggle)
- [Stack Overflow: What is a "feature flag"?](https://stackoverflow.com/questions/7707383/what-is-a-feature-flag)
- [CloudBees: The ultimate feature flag guide](https://www.cloudbees.com/blog/ultimate-feature-flag-guide)
- [featureflags.io: literature](https://featureflags.io/literature/)
- [OpenFeature](https://openfeature.dev/)
- [Canary Release](/practice/canary-release/)
- [Dark Launches](/practice/dark-launches/)
- [Split Testing A B Testing](/practice/split-testing-a-b-testing/)
- [Split Testing - Multivariate Testing](/practice/split-testing-multivari-testing/)
- [Blue Green Deployments](/practice/blue-green-deployments/)
