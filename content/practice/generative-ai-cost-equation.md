---
title: Generative AI Cost Equation
template: practice.html
lang: en
date: '2026-01-09T16:07:06.541000+00:00'
updated: '2026-12-22'
extra:
  subtitle: 'Validate viability by calculating cost of AI tooling, adaptation, and supervision compared with manual efforts.'
  authors:
  - moimero
  - milovanderlinden
  contributors:
  - author: moimero
    date: '2026-01-09'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - validate
  mobiusTag: discovery
  icon: /images/generative-ai-cost-equation-illustration.webp
  jumbotronAlt: A drawn balance. On the left, three stacked blocks with a cloud, a gear and a magnifying glass. On the right, a person with papers and an hourglass. Above the balance, a warning triangle
  people: 2+
  difficulty: moderate
  participants:
  - Process owner
  - Finance
  - Tech lead or AI engineer
  - Subject matter experts
  - Sponsor
---

## Introduction

Before you automate a task with generative AI, check that it pays off. The Generative AI Cost Equation is a short sum that answers this question. George Westerman, a research scientist at the MIT Initiative on the Digital Economy, made it.

The equation puts the AI solution on one side of a balance and the task as it is done today on the other:

**Cost of using AI + Cost of adaptation + Cost of detecting and fixing errors < Cost of the manual process**

<div class="practice-example">
<img src="/images/generative-ai-cost-equation-balance.webp" alt="A drawn balance. On the left, three stacked blocks with a cloud, a gear and a magnifying glass. On the right, a person with a stack of papers and an hourglass" loading="lazy">
<div>

#### Three costs on the AI side

- **Cost of using AI** (the cloud): what you pay for the technology, such as API fees per token, subscriptions, or the servers to run an open model yourself.
- **Cost of adaptation** (the gear): the time and expertise needed to make the model good enough for this task, such as prompt engineering, fine-tuning or retrieval-augmented generation (RAG).
- **Cost of detecting and fixing errors** (the magnifying glass): generative AI makes mistakes and can hallucinate. Someone must check the output and correct it, often a [human in the loop](/practice/human-in-the-loop/).

On the other side is the manual process: people's time and the work they do today.

</div>
</div>

A separate check comes after the sum: the **cost of an error** that nobody catches.

## Why?

New technology is exciting, and it is easy to start an AI project because it is in fashion. The equation makes you check whether it solves a real problem at a lower cost.

- **It shows whether the project makes economic sense.** You spend less on the AI than you save on manual work.
- **It brings hidden costs to light.** Adaptation and review are easy to overlook, but they can be large. If checking the output takes as long as doing the work, there is nothing to gain.
- **It makes you think about risk.** Some mistakes are cheap and some are not.

<div class="practice-example">
<img src="/images/generative-ai-cost-equation-risk.webp" alt="Two cards. On the left, an envelope with a green tick. On the right, a medical cross with a red cross" loading="lazy">
<div>

#### The cost of an error

A slightly clumsy marketing email (the envelope) costs little. A wrong medical diagnosis (the cross) or a legal mistake can cost far more than all the money you saved.

When the cost of an error is too high, the project is not viable, however low the other costs are.

</div>
</div>

## In practice

Work through the steps with the people who know each cost. Use real figures where you have them and careful estimates where you do not.

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/generative-ai-cost-equation-manual.webp" alt="" loading="lazy">
<p class="practice-stage__label">1. Manual cost</p>
</div>
<div class="practice-stage">
<img src="/images/generative-ai-cost-equation-usage.webp" alt="" loading="lazy">
<p class="practice-stage__label">2. Using AI</p>
</div>
<div class="practice-stage">
<img src="/images/generative-ai-cost-equation-adapt.webp" alt="" loading="lazy">
<p class="practice-stage__label">3. Adaptation</p>
</div>
<div class="practice-stage">
<img src="/images/generative-ai-cost-equation-errors.webp" alt="" loading="lazy">
<p class="practice-stage__label">4. Fixing errors</p>
</div>
<div class="practice-stage">
<img src="/images/generative-ai-cost-equation-error-risk.webp" alt="" loading="lazy">
<p class="practice-stage__label">5. Cost of an error</p>
</div>
<div class="practice-stage">
<img src="/images/generative-ai-cost-equation-compare.webp" alt="" loading="lazy">
<p class="practice-stage__label">6. Compare</p>
</div>
</div>

<div class="practice-steps">

1. **Calculate the cost of the manual process.** Start with the status quo, before you look at any technology. Work out what the task costs when it is done the way it is done today: the hours people spend, their salaries, and the overhead. A process owner or business analyst maps the current workflow and measures the time. Finance or HR provides the labour costs.

2. **Estimate the cost of using AI.** Estimate what it costs to run the technology at the volume you expect: token or API fees, subscriptions to a provider, or the infrastructure for an open model on your own servers. A tech lead or architect chooses the model and estimates the usage. Procurement handles contracts and cloud budgets.

3. **Estimate the cost of adaptation.** Generative AI is rarely good enough out of the box for a specialised task. Estimate the effort to reach the accuracy you need through prompt engineering, fine-tuning or a RAG setup. AI engineers do the technical work. Subject matter experts provide the examples and the "ground truth" to test against.

4. **Estimate the cost of detecting and fixing errors.** You cannot automate the task and forget about it. Estimate the time people need to review the output and correct mistakes. In software, the existing code review and testing may absorb much of this cost. Reviewing legal contracts, on the other hand, may need expensive lawyer hours. Subject matter experts do the reviews, and a project manager designs the workflow so the review stays efficient.

5. **Assess the cost of an error.** Some errors will get past the review. Ask what happens when the AI is wrong and nobody notices. If the consequences are small, you can go on. If they are serious, stop here, however much money the project would save. Legal or compliance assesses liability and regulation, and leadership decides whether the risk fits the organisation's appetite.

6. **Compare and decide.** Add up the costs from steps 2, 3 and 4 and compare the total with step 1. If the AI side is cheaper and the cost of an error is acceptable, the task is a good candidate for generative AI. The sponsor makes the final decision. Run the equation again when prices, models or volumes change.

</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Generative AI Cost Equation practice with your team, customers or stakeholders.

- [Find the AI Approach That Fits the Problem You're Trying to Solve](https://hbr.org/2024/02/find-the-ai-approach-that-fits-the-problem-youre-trying-to-solve) by George Westerman, Sam Ransbotham and Chiara Farronato in Harvard Business Review
