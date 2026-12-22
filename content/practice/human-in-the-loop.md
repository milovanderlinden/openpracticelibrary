---
title: Human in the loop
template: practice.html
lang: en
date: '2026-03-05T00:37:53.721000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Keeping people at the center of AI-assisted decision-making
  authors:
  - huntergerlach
  - milovanderlinden
  contributors:
  - author: huntergerlach
    date: '2026-03-05'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - culture
  - methods
  mobiusTag: foundation
  icon: /images/human-in-the-loop-illustration.webp
  jumbotronAlt: A green loop with a dark blue chip on the left and a person in an orange circle on the right. A green tick sits on top of the loop and a red cross at the bottom
  people: 2+
  time: ongoing
  difficulty: moderate
  participants:
  - Reviewers with domain expertise
  - The team that maintains the AI system
  - Risk, legal or compliance
---

## Introduction

Human-in-the-Loop (HITL) is a design pattern in which people stay actively involved in the decisions of an automated or AI-driven system. Instead of handing full control to a machine, a person reviews, approves or corrects the system's output before it takes effect.

<div class="practice-example">
<img src="/images/human-in-the-loop-models.webp" alt="Three cards, each with a green loop and a chip. In the first, a person in an orange circle sits in the loop, with a green tick. In the second, a person stands outside the loop, with an orange eye. In the third, a person with an orange flag stands above the loop, which is inside a dashed orange frame" loading="lazy">
<div>

#### Three levels of oversight

- **Human-in-the-Loop (HITL):** a person approves or rejects every decision the system makes. Best for high-risk tasks with serious consequences, such as medical diagnoses, legal judgements or financial approvals.
- **Human-on-the-Loop (HOTL):** the system runs on its own, but a person monitors it (the eye) and can step in when needed. Suitable for moderate-risk tasks where speed matters but oversight is still needed.
- **Human-in-Command (HIC):** a person sets the goals, constraints and boundaries (the frame) for the system, and can override it or shut it down at any time. Fits the governance of AI systems at a strategic or organisational level.

</div>
</div>

Which model fits depends on the risk of the task, the maturity of the AI system and the consequences of a wrong decision.

## Why?

- **Safety.** AI systems can hallucinate, produce biased output or fail in unexpected ways. Human oversight catches errors before they do real harm.
- **Accountability.** As a widely cited [IBM training slide from 1979](https://simonwillison.net/2025/Feb/3/a-computer-can-never-be-held-accountable/) put it: *"A computer can never be held accountable, therefore a computer must never make a management decision."* When decisions affect people's lives, livelihoods or rights, a responsible person must be able to explain the outcome and stand behind it.
- **Ethical oversight.** People bring moral judgement and an understanding of context that AI systems lack. They can see when a technically correct answer is ethically wrong.
- **Regulatory compliance.** Frameworks such as [Article 14 of the EU AI Act](https://artificialintelligenceact.eu/article/14/) and [GOVERN 3.2 of the NIST AI RMF](https://airc.nist.gov/airmf-resources/playbook/govern/#govern-3-2) require human oversight of high-risk AI systems. Building HITL practices now prepares you for current and future regulation.
- **Better quality.** Every human correction is feedback. Reviewers' corrections can be used to improve the AI system over time, so it serves its users better.
- **Trust.** Teams, customers and stakeholders are more likely to trust and adopt AI-assisted processes when they know a person checks the output.

## In practice

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/human-in-the-loop-classify.webp" alt="" loading="lazy">
<p class="practice-stage__label">1. Classify by risk</p>

Sort workflows into risk tiers.

</div>
<div class="practice-stage">
<img src="/images/human-in-the-loop-gates.webp" alt="" loading="lazy">
<p class="practice-stage__label">2. Define review gates</p>

Where must a person decide?

</div>
<div class="practice-stage">
<img src="/images/human-in-the-loop-roles.webp" alt="" loading="lazy">
<p class="practice-stage__label">3. Give reviewers authority</p>

And the time to use it.

</div>
<div class="practice-stage">
<img src="/images/human-in-the-loop-precedent.webp" alt="" loading="lazy">
<p class="practice-stage__label">4. Build on precedent</p>

Record decisions to scale review.

</div>
<div class="practice-stage">
<img src="/images/human-in-the-loop-feedback.webp" alt="" loading="lazy">
<p class="practice-stage__label">5. Create feedback loops</p>

Corrections improve the system.

</div>
<div class="practice-stage">
<img src="/images/human-in-the-loop-monitor.webp" alt="" loading="lazy">
<p class="practice-stage__label">6. Monitor and adapt</p>

A living process.

</div>
</div>

<div class="practice-example">
<img src="/images/human-in-the-loop-risk.webp" alt="Three rows. A high red bar chart leads to a loop with a person inside it. A medium yellow bar chart leads to a loop with a person and an eye beside it. A low green bar chart leads to a loop with a magnifying glass beside it" loading="lazy">
<div>

#### Match oversight to risk

Map your AI-assisted workflows into risk tiers:

- **High risk** (safety, finances, legal standing or individual rights): Human-in-the-Loop.
- **Moderate risk:** Human-on-the-Loop.
- **Low risk,** with well-understood ways of failing: the system can run on its own, with regular audits (the magnifying glass).

</div>
</div>

<div class="practice-steps">

1. **Classify workflows by risk.** Sort your AI-assisted workflows by how much harm an error can do, and match the level of human oversight to that risk. See "Match oversight to risk" above.

2. **Define review gates.** For each workflow, decide exactly where a person must review, approve or reject the AI output before it moves on. Make these gates explicit in your process documentation and tooling, so nobody can skip them.

   There is a tension between flow and governance. Practices such as [Continuous Delivery](/practice/continuous-delivery/) and [Continuous Deployment](/practice/continuous-deployment/) rightly teach us to remove manual gates that slow delivery. HITL review gates are not a step back: they apply only where AI makes or influences decisions with real risk. For lower-risk AI tasks, rely on automated checks, [Test Automation](/practice/test-automation/), [Canary Release](/practice/canary-release/) and [Feature Flag](/practice/feature-toggles/) to keep work flowing. Keep human gates for where the cost of being wrong justifies the cost of slowing down.

3. **Give reviewers real authority.** Name the people who review, and give them the authority and the time to reject or override AI output. A review gate is meaningless if the reviewer feels pressure to rubber-stamp results, or lacks the expertise to judge them.

4. **Build on precedent to scale review.** The number of AI-assisted decisions will only grow. Instead of reviewing every output from scratch, record earlier human judgements and treat them as precedent. When a reviewer approves a pattern or rejects an approach, capture the reasoning, so similar outputs can be reviewed quickly, or even automatically, in the future. This is how you scale human verification without scaling headcount.

5. **Create feedback loops.** Give reviewers a way to report errors and patterns to the team that maintains the AI system. Track which types of errors occur, how often, and whether they decrease. Use this data to retrain models and refine prompts. Over time, these feedback loops grow into structured [Evals](/practice/evals/): systematic evaluations that measure the quality of AI output against criteria set by people, and show whether the system really gets better.

6. **Monitor and adapt.** Review your oversight model regularly. As the AI system matures and error rates change, you may be able to move some workflows from HITL to HOTL. If new kinds of failure appear, you may need to tighten oversight. The goal is a living process, not a one-time setup.

</div>

### Anti-patterns to avoid

- **Rubber-stamping:** reviewers approve everything without really looking. Track rejection rates, and review a sample of the approvals.
- **Automation bias:** people trust the AI too much and stop thinking critically about its output. Rotate reviewers, and train them on known AI failure modes.
- **Reviewer fatigue:** asking people to review too much, too fast, lowers the quality of oversight. Set sustainable review volumes and plan breaks.

## Links we love

Check out these great links which can help you dive a little deeper into running the Human in the loop practice with your team, customers or stakeholders.

- [NIST AI RMF Playbook: GOVERN 3.2](https://airc.nist.gov/airmf-resources/playbook/govern/#govern-3-2), on human-AI configurations and oversight roles
- [EU AI Act: Article 14, Human Oversight](https://artificialintelligenceact.eu/article/14/)
- [Human-in-the-loop](https://en.wikipedia.org/wiki/Human-in-the-loop) on Wikipedia
- [A computer can never be held accountable](https://simonwillison.net/2025/Feb/3/a-computer-can-never-be-held-accountable/) by Simon Willison
- [Generative AI Cost Equation](/practice/generative-ai-cost-equation/), which counts human review as a cost
