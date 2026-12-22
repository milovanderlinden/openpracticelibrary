---
title: Evals
template: practice.html
lang: en
date: '2026-03-05T01:52:33.618000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Systematically measuring AI output quality when there is no single right answer
  authors:
  - huntergerlach
  - milovanderlinden
  contributors:
  - author: huntergerlach
    date: '2026-03-05'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/evals-illustration.webp
  jumbotronAlt: A drawn speech bubble produced by an AI chip, with an arrow to a gauge that stands at about 85 percent. Below the gauge, two rows of green ticks with a few red crosses
  people: 2+
  difficulty: moderate
  participants: []
---

## Introduction

Evals are systematic methods for measuring the quality of the output of AI systems and large language models (LLMs). They serve the same purpose as [Test Automation](/practice/test-automation/): giving you confidence that your system behaves correctly. But they work in a fundamentally different way.

<div class="practice-example practice-example--wide">
<img src="/images/evals-confidence.webp" alt="Two cards side by side. On the left, one input with an arrow to one output, and a single large green tick. On the right, four speech bubbles with different answers, and below them a gauge that stands at about 85 percent" loading="lazy">
<div>

#### Tests give certainty, evals give confidence

A unit test is binary: the function returns 4 or it doesn't, and you can check that with complete accuracy. AI output is non-deterministic. The same prompt can produce a different response each time, and "correct" is a spectrum, not a yes or no.

No single eval can tell you the system works perfectly. Instead, several evals across different dimensions together build a **level of confidence** in the system's quality. That confidence is measurable, you can track it, and it is enough to make decisions, but it is never 100% certain.

</div>
</div>

Leaders and stakeholders need to understand this difference. If they expect evals to give the same pass or fail certainty as traditional tests, they end up with false confidence or with needless disappointment. An eval tells you "we are 85% confident the system gives helpful, accurate responses across our test scenarios". That confidence, tracked over time, is what you use to decide whether to ship, roll back or invest more in quality.

**The right level of confidence depends on the use case.** If the AI system does something that used to be impossible or far too expensive, even modest confidence can be a big step forward. If people already do the task well, the bar is much higher. Getting there follows what Andrej Karpathy calls ["the march of nines"](https://www.dwarkesh.com/p/andrej-karpathy): every extra nine of reliability (from 90% to 99% to 99.9%) takes about as much effort as all the nines before it. Set your target based on what the use case needs and what existed before, not on the idea that every AI system must be close to perfect to be valuable.

### What you can evaluate

<div class="practice-example practice-example--wide">
<img src="/images/evals-scope.webp" alt="A pipeline from left to right: a person, a database, a document, an AI chip and a speech bubble. Below it, three brackets: a short one under the chip only, a longer one from the database to the chip, and a long one under the whole pipeline" loading="lazy">
<div>

#### Components, segments and end to end

An AI system is made of many parts, and you can evaluate it at different scopes:

- **Component evals** measure one part on its own: the model (reasoning, facts, following instructions), the retrieval pipeline (are the right documents found?), the prompt template or the post-processing. The tighter the scope, the easier it is to see what works and what needs improving.
- **Segment evals** measure several components together, such as retrieval, prompt and model as a group, to see whether the right context is pulled in and used well. They catch integration problems that component evals miss.
- **End-to-end evals** measure the whole system as a user experiences it, from input to final output. They are the most realistic, but the hardest to debug, because the failure could be anywhere.

Start narrow and work outwards. Better components make better segments, and better segments make a better end result. When an end-to-end eval shows a regression, the narrower evals help you find where the problem is.

</div>
</div>

Not all evals are fuzzy. Much of the talk about evals is about subjective judgements, but some evals are fully deterministic. Is a required field present? Is the response valid JSON? Does the summary stay under a token limit? Does any forbidden content appear? These are simple checks, just like traditional tests: they pass or they fail. They are fast, cheap and reliable, and they form the base of the eval pyramid described below.

<div class="practice-example">
<img src="/images/evals-offline-online.webp" alt="Two cards side by side. On the left, a database with an arrow to a green tick, above a fixed row of coloured cards. On the right, three groups of people above a line chart that starts level and then falls" loading="lazy">
<div>

#### Offline and online evals

**Offline evals** run against a fixed dataset before you deploy. Because the inputs don't change, the results can be repeated and you can compare changes side by side. They give fast iteration and full control, which makes them your main tool for daily development. They may not reflect how real users behave, but they catch regressions before anything reaches users.

**Online evals** run against live traffic or real user interactions. They catch drift: quality that slowly gets worse because your fixed dataset no longer matches how people really use the system. They capture real queries, edge cases and usage patterns, but give slower feedback and make it harder to isolate causes.

Teams need both. Offline evals guard deployment; online evals watch production.

</div>
</div>

Evals and [A/B tests](/practice/split-testing-a-b-testing/) answer different questions. Evals measure quality against a rubric or a reference, and you can run them with no users at all. A/B tests compare two variants by measuring user behaviour at scale, so you need a lot of traffic to reach statistical significance. Low-traffic AI features may never get enough volume for a meaningful A/B test, which makes evals their main quality signal. High-traffic features can and should use both. Evals are also essential for high-risk or regulated use cases, where you need to show quality against specific criteria before users see a change, not after.

## Why?

- **Non-deterministic output needs a new way to look at quality.** Traditional tests say "this works" or "this is broken" with certainty. Evals on their own can't, and they aren't meant to. Evals across several dimensions give you a **degree of confidence**, and that confidence drives decisions: confident enough to ship, confident enough to scale, or not confident enough, and here is exactly where quality falls short. Tests and evals don't exclude each other. When AI generates code, or an agent produces deterministic artefacts, traditional tests still apply to that output. The best approach uses both: tests for what is deterministic, evals for what is not.
- **Catching regressions.** Every prompt tweak, model upgrade, change to the retrieval pipeline or change to the system prompt can subtly change the quality of the output. Evals catch regressions before your users do.
- **From guesswork to engineering.** Without evals, prompt changes are based on gut feeling. With evals, you have data that shows whether a change improved the output across all your use cases.
- **Trust.** Showing stakeholders measured confidence, and how it changes over time, builds far more trust than "it seems to work well". Be open that evals give confidence, not certainty. A stakeholder who knows they are looking at "92% confidence across 200 test cases, up from 78% last month" makes better decisions than one who believes the system is guaranteed to be correct.
- **Safety.** Evals can test systematically for harmful, biased or inappropriate output, instead of hoping it doesn't happen.
- **Governance.** Frameworks such as the [NIST AI RMF](https://airc.nist.gov/airmf-resources/playbook/measure/) (its MEASURE function) and the [EU AI Act](https://artificialintelligenceact.eu/) require evidence that AI systems are monitored and measured. Evals provide that evidence.
- **Cost.** Running the same evals against different models on your own tasks shows which model gives the best quality for its price. But evals cost money too. Model-graded evals use a second LLM to review the output of the first, and that review [can cost more than running the application itself](https://www.cio.com/article/4123029/ai-agent-evaluations-the-hidden-cost-of-deployment.html). That is why the eval pyramid matters.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/evals-rubric.webp" alt="" loading="lazy">
<p class="practice-stage__label">1. Define good</p>

With domain experts, write a rubric of 3 to 5 criteria, with examples of good, acceptable and poor output for each.

</div>
<div class="practice-stage">
<img src="/images/evals-dataset.webp" alt="" loading="lazy">
<p class="practice-stage__label">2. Build a dataset</p>

Start with 20 to 50 test cases: common scenarios, edge cases, adversarial inputs and past failures.

</div>
<div class="practice-stage">
<img src="/images/evals-layers.webp" alt="" loading="lazy">
<p class="practice-stage__label">3. Follow the pyramid</p>

Build cheap, deterministic checks first, and add model-graded and human evals only where needed.

</div>
<div class="practice-stage">
<img src="/images/evals-pipeline.webp" alt="" loading="lazy">
<p class="practice-stage__label">4. Automate</p>

Run evals locally and in continuous integration. A score below the threshold turns the build red.

</div>
<div class="practice-stage">
<img src="/images/evals-monitor.webp" alt="" loading="lazy">
<p class="practice-stage__label">5. Monitor production</p>

Run online evals on sampled live traffic to spot drift and regressions.

</div>
<div class="practice-stage">
<img src="/images/evals-feedback-step.webp" alt="" loading="lazy">
<p class="practice-stage__label">6. Use feedback</p>

Turn patterns in user feedback into new eval cases.

</div>
<div class="practice-stage">
<img src="/images/evals-trend.webp" alt="" loading="lazy">
<p class="practice-stage__label">7. Review and iterate</p>

Track scores as trends, share them, and keep the dataset fresh.

</div>
</div>

<div class="practice-steps">

1. **Define what good looks like.** Work with domain experts to write a rubric with 3 to 5 criteria. For each criterion, write down examples of good, acceptable and poor output. Everything else builds on this rubric. Without it, evals give inconsistent results that you can't reproduce.
2. **Build a representative dataset.** Start with 20 to 50 test cases that cover common scenarios, edge cases, adversarial inputs and past failures. It is fine to start with synthetic data: examples generated by a model, or real data changed to suit your needs. You don't need production traffic to begin. Grow the dataset over time from production data and [Human-in-the-Loop](/practice/human-in-the-loop/) reviews. A small, carefully chosen dataset is worth more than a large, sloppy one.
3. **Follow the eval pyramid.** Build cheap, deterministic checks first, and add model-graded and human evals only where they are needed. See the eval pyramid below.
4. **Build evals into your workflow.** Run evals locally while you work on prompts, for fast feedback. Add them to your [Continuous Integration](/practice/continuous-integration/) pipeline, so every change to a prompt, model or retrieval step is evaluated automatically. Set quality thresholds and treat them like failing tests: the build stays red until the problem is fixed. This is the idea behind [Test Driven Development](/practice/test-driven-development/), applied to AI systems. Eval-driven development applies TDD's red, green, refactor cycle directly to evals.
5. **Monitor production with online evals.** Run evals on a sample of live traffic to detect drift and regressions as they happen. Offline evals check before you deploy; online evals check that things work in the real world. When online scores move away from offline scores, your eval dataset no longer represents how people really use the system.
6. **Close the loop with user feedback.** Turn patterns in explicit and implicit user feedback into new eval cases. See "From feedback to new evals" below.
7. **Review, report and iterate.** Track eval scores as trends over time, not as one-off snapshots. Share the results with stakeholders to keep the work visible and trusted. Treat your evals as a living thing: refresh the dataset regularly with new cases from production and user feedback, so it doesn't go stale.

</div>

<div class="practice-example practice-example--wide">
<img src="/images/evals-pyramid.webp" alt="A pyramid in three layers. The wide green base holds a code symbol and a tick, the blue middle layer holds an AI symbol, and the small orange top holds a person. Next to each layer a stack of coins: one coin at the base, three in the middle and five at the top. To the left of the pyramid, separated by a dashed line, an orange shield" loading="lazy">
<div>

#### The eval pyramid

Eval costs can grow quickly, so the order in which you build your evals matters. Like the [test pyramid](https://martinfowler.com/bliki/TestPyramid.html), start with many cheap evals at the base and work upwards. Each layer adds nuance, and cost.

- **Base: code-based evals.** Format checks, schema validation, length limits and filters for forbidden content. Fast, cheap and deterministic. Run them on every change.
- **Middle: model-graded evals (LLM as judge).** A language model scores the output against your rubric. Use a more capable model as the judge than the model you evaluate. They are more nuanced than code checks, but slower and more expensive, and useful for coherence, relevance and completeness.
- **Top: human evals.** Domain experts review a sample of the output. This is the gold standard, but expensive and slow. Use human evals to calibrate and check the layers below.
- **Separate track: adversarial evals (red-teaming).** For safety-critical applications, test systematically for jailbreaks, harmful output and policy violations.

Start at the base. Don't pay for model-graded or human evals to catch problems a simple format check would catch for free.

</div>
</div>

<div class="practice-example">
<img src="/images/evals-feedback.webp" alt="A loop of four white circles around an AI chip, joined by a dashed circle with orange arrows going clockwise: a group of users, a thumbs up and a thumbs down, clusters of pink and blue sticky notes, and a database with a green plus" loading="lazy">
<div>

#### From feedback to new evals

Use both explicit and implicit feedback as a source of new eval cases. Explicit feedback is a thumbs up or down, a correction, an escalation or a complaint. Implicit feedback is behaviour: users rephrasing a question, abandoning a flow, copying an answer or ignoring it, or asking for a human.

**Group the feedback to find patterns.** A single complaint is noise; a cluster of similar feedback shows a real pattern. When you find one, turn it into a new eval case. Users bring up problems, patterns appear, new evals catch regressions and quality improves.

</div>
</div>

### Pitfalls

- **Eval-washing:** running evals and ignoring the results. If the scores don't inform decisions, the evals are theatre.
- **Relying on one kind of eval:** use the pyramid. Code checks alone miss nuance; human evals alone don't scale.
- **Teaching to the test:** tuning for a narrow dataset until the scores look great while real-world quality hasn't improved. Refresh the dataset regularly.
- **Evaluating without a rubric:** different reviewers or judge models then score the same output differently.
- **Uncalibrated judges:** model-graded evals have known biases, such as preferring longer answers, preferring the first option, and preferring output from their own model. Use a more capable model as the judge, and calibrate it against human ratings.
- **A stale dataset:** if the dataset doesn't grow with the product, new kinds of failure go unnoticed.
- **Expecting 100% accuracy:** evals are not tests. No combination of evals will say the system is perfect. Leaders who expect pass or fail certainty either over-trust high scores or dismiss evals when they can't give guarantees. Set expectations early: evals measure confidence, and confidence is what you decide with.
- **Skipping the feedback loop:** if user feedback and production failures don't become new eval cases, your evals slowly lose their relevance.

## Links we love

Check out these great links which can help you dive a little deeper into running the Evals practice with your team, customers or stakeholders.

- [Hamel Husain: Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/)
- [NIST AI RMF Playbook: the MEASURE function covers AI system evaluation](https://airc.nist.gov/airmf-resources/playbook/measure/)
- [Anthropic: Evaluating AI Systems](https://www.anthropic.com/research/evaluating-ai-systems)
- [Andrej Karpathy on the Dwarkesh Podcast: "the march of nines"](https://www.dwarkesh.com/p/andrej-karpathy)
- [CIO: AI Agent Evaluations: The Hidden Cost of Deployment](https://www.cio.com/article/4123029/ai-agent-evaluations-the-hidden-cost-of-deployment.html)
- [Martin Fowler: Test Pyramid](https://martinfowler.com/bliki/TestPyramid.html)
