---
title: Chaos Engineering
template: practice.html
lang: en
date: '2022-07-22T09:16:22.656000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Chaos engineering is a practice of testing distributed software that deliberately introduces failure and faulty scenarios to verify its resilience in the face of random disruptions.
  authors:
  - sebw
  - milovanderlinden
  contributors:
  - author: sebw
    date: '2022-07-22'
  - author: milovanderlinden
    date: '2026-12-21'
  mobiusTag: delivery
  icon: /images/chaos-engineering-illustration.webp
  jumbotronAlt: Three servers behind a load balancer. A lightning bolt strikes the middle server, which is crossed out. The other two keep running, and a dashboard shows a steady line, well below its limit
  participants: []
---

## Introduction

What happens when a server dies in the middle of the day? With Chaos Engineering, you don't wait to find out. It is a practice in which an organization tries to predict the unpredictable, by introducing failures on purpose, on production systems, to see how they withstand the chaos. It helps to build resilience against infrastructure failures, network failures and application failures.

Tests, for example in [test-driven development](/practice/test-driven-development/), typically check for mishaps that can be predicted: that 2 + 2 = 4, or that a database is available before writing to it. Chaos engineering goes further, with disruptions that make applications respond in unpredictable ways. When a disruption causes a problem, the application is improved to withstand that specific failure scenario.

## Why?

- **Improve applications.** Developers can make their applications withstand failure scenarios that are hard to replicate in a CI/CD pipeline.
- **Test what pipelines can't.** Operations can test failure scenarios that are hard to build into CI/CD pipelines, such as network latency.
- **Confidence before it's real.** The team finds weaknesses at a moment it chose, instead of at three in the morning.

## In practice

### The experiment cycle

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/chaos-engineering-hypothesis.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Hypothesis</p>

Define the steady state, and predict that it will hold.

</div>
<div class="practice-stage">
<img src="/images/chaos-engineering-testing.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Testing</p>

Introduce a real-world disruption.

</div>
<div class="practice-stage">
<img src="/images/chaos-engineering-blast-radius.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Blast radius</p>

Keep the impact small, and be ready to stop.

</div>
<div class="practice-stage">
<img src="/images/chaos-engineering-insights.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Insights</p>

Learn, improve the system, and run it again.

</div>
</div>

<div class="practice-steps">

1. **Form a hypothesis.** Describe the steady state of the system in measurable terms, such as response times or orders per minute. Predict that it will stay the same when a specific failure happens.
2. **Test it.** Introduce the failure, as close to a real-world event as you can, and watch the steady state.
3. **Limit the blast radius.** Start small: one instance, a small share of the traffic, or a test environment first. Know how to stop the experiment and undo the disruption straight away.
4. **Turn it into insights.** If the steady state held, your confidence grows, and you can widen the experiment. If it didn't, you found a weakness before your users did: improve the application, and run the experiment again.

</div>

### Kinds of disruption

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/chaos-engineering-shutdown.webp" alt="" loading="lazy">
<p class="practice-stage__label">Server shutdown</p>

Shut down a service, a server or a whole data centre.

</div>
<div class="practice-stage">
<img src="/images/chaos-engineering-latency.webp" alt="" loading="lazy">
<p class="practice-stage__label">Latency injection</p>

Simulate degradation or outages in a network.

</div>
<div class="practice-stage">
<img src="/images/chaos-engineering-exhaustion.webp" alt="" loading="lazy">
<p class="practice-stage__label">Resource exhaustion</p>

Burn up a CPU, or fill up a disk.

</div>
</div>

### Tools

- [Chaos Mesh](https://chaos-mesh.org/) is a chaos engineering platform for Kubernetes.
- [Chaos Monkey](https://netflix.github.io/chaosmonkey/) randomly terminates instances in production.
- [Chaos Blade](https://chaosblade.io/) is a cloud-native chaos engineering platform that supports multiple environments, clusters and languages.

### Things to consider

- **Make sure you can see what happens.** Without good [observability](/practice/observability/) and [service level indicators](/practice/service-level-indicators/), you can't tell whether the steady state held.
- **Tell people.** Let the teams and the people on call know when an experiment runs, at least in the beginning.
- **Learn without blame.** When an experiment uncovers a weakness, a [blameless postmortem](/practice/blameless-postmortem/) helps the team learn from it.

## Links we love

Check out these great links which can help you dive a little deeper into running the Chaos Engineering practice with your team, customers or stakeholders.

- [Principles of Chaos Engineering](https://principlesofchaos.org/)
- [Chaos Engineering explained by Dynatrace](https://www.dynatrace.com/news/blog/what-is-chaos-engineering/)
- [Wikipedia definition of Chaos Engineering](https://en.wikipedia.org/wiki/Chaos_engineering)
- [Observability](/practice/observability/)
- [Blameless Postmortem](/practice/blameless-postmortem/)
