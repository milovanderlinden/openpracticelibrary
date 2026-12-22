---
title: Observability
template: practice.html
lang: en
date: '2021-03-19T11:06:35.939000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Handling the unknown unknowns.
  authors:
  - ckavili
  - milovanderlinden
  contributors:
  - author: ckavili
    date: '2021-03-19'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  - insight
  - measure
  mobiusTag: foundation
  icon: /images/observability-illustration.webp
  jumbotronAlt: A big magnifying glass over a small network of connected servers, with three cards coming out of it on the right; a line chart, a list of log lines, and a set of horizontal trace bars, with one point in each highlighted in pink
  people: 2+
  time: Ongoing, part of building and running the system
  difficulty: moderate
  participants:
  - Developers
  - Operations and site reliability engineers
  - Product owner
---

## Introduction

In [control theory](https://en.wikipedia.org/wiki/Control_theory), observability is how well you can tell the internal state of a system from its outputs.

In software, observability is your ability to find out what is going on inside your systems. It gives you a complete view and a deep understanding of the system. You find issues faster, understand what caused them, and in the end give customers a better experience.

## Why?

Systems keep getting more complex, and so the number of things that can go wrong keeps growing. Often you need answers to questions you didn't have yesterday: the *unknown unknowns*. An observable system lets you ask any question at any time, and helps you find your way from effect to cause.

- **Find problems and their cause:** what is slow, what needs optimizing, when an error happens, and most of all, why.
- **Understand users:** how people use the product, so you can scope features and fixes.
- **Prioritize:** decide which features and fixes come next.
- **Check value:** see whether the code you ship delivers the value you expected, and validate or invalidate your ideas.
- **Shared understanding:** the whole team gets a deeper, common view of the system, and of what needs a quick response.

## In practice

Observability is about being able to ask any question about how the system works. So start by asking questions, and collect the data to answer them.

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/observability-questions.webp" alt="" loading="lazy">
<p class="practice-stage__label">Ask</p>

What do we need to know?

</div>
<div class="practice-stage">
<img src="/images/observability-instrument.webp" alt="" loading="lazy">
<p class="practice-stage__label">Instrument</p>

Make the system tell.

</div>
<div class="practice-stage">
<img src="/images/observability-collect.webp" alt="" loading="lazy">
<p class="practice-stage__label">Collect</p>

Metrics, logs, traces.

</div>
<div class="practice-stage">
<img src="/images/observability-correlate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Correlate</p>

Link them together.

</div>
<div class="practice-stage">
<img src="/images/observability-answer.webp" alt="" loading="lazy">
<p class="practice-stage__label">Answer</p>

From effect to cause.

</div>
</div>

<div class="practice-steps">

1. **Ask questions.** As a team, list what you need to know about the system and its users. Include questions about failures, performance, and how the product is used.
2. **Instrument the system.** Make the code emit the data that answers those questions. Decide what is valuable for your system; you don't need everything.
3. **Collect the signals.** Gather the telemetry in one place, usually as metrics, logs and traces (see below).
4. **Correlate.** Link the signals together, for example with a unique ID for every request, so you can follow one request through all of them.
5. **Answer, and keep asking.** Use the data to go from an effect to its cause. When a new question comes up that you can't answer, go back to step 2.

</div>

### The signals

Telemetry is often described as three pillars: metrics, logs and traces. They are not the only sources of information, but usually the main ones.

- **Metrics:** numbers that measure the system, such as how many requests per second a service handles, or how much memory it uses. Metrics are usually the starting point, and a good way to watch overall performance and health.
- **Events:** a detailed record of something the system did.
- **Logs:** an unchangeable, time-stamped, human-readable record of events over time.
- **Traces:** the end-to-end path of a single request or transaction, as a series of related events. A trace shows the work done at each step, so you can see where time is lost, and which layer causes a bottleneck or a failure.

<div class="practice-example">
<img src="/images/observability-signals.webp" alt="Three drawn cards: a line chart with a pink spike, a list of log lines with one pink line, and trace bars with one red bar. A pink dashed line links the three, down to a person with a question mark and a pink dot" loading="lazy">
<div>

#### One request, three signals

A user complains, but your monitors say all is well. With a unique request ID (the pink dot), you can find that user's request in the metrics, the logs and the trace, and see what happened at that moment.

</div>
</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Observability practice with your team, customers or stakeholders.

- [Observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) by OpenTelemetry
- [What is observability?](https://newrelic.com/resources/ebooks/what-is-observability) by New Relic
- [Observability glossary](https://www.honeycomb.io/resources/getting-started/observability-glossary) by Honeycomb
- [Chaos Engineering](/practice/chaos-engineering/)
