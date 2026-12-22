---
title: Independent Service Heuristics (ISH)
template: practice.html
lang: en
date: '2023-10-23T22:55:43.067000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Sparking collaborative conversations to identify software boundaries that facilitate fast flow.
  authors:
  - matthewskelton
  - manupaisable
  - kattekrab
  - milovanderlinden
  contributors:
  - author: matthewskelton
    date: '2023-10-23'
  - author: manupaisable
    date: '2023-10-23'
  - author: kattekrab
    date: '2023-10-23'
  - author: milovanderlinden
    date: '2026-12-22'
  mobiusTag: discovery
  icon: /images/independent-service-heuristics-ish-illustration.webp
  jumbotronAlt: A drawn table with four purple sticky notes for the candidate streams in the first column and ten columns of green, yellow and red notes for yes, maybe and no
  people: 2+
  time: 1 to 2 hours
  difficulty: easy
  participants:
  - The team
  - Product owner
  - Architect
---

## Introduction

Independent Service Heuristics (ISH) is a set of questions that helps teams decide where to draw the boundaries between teams and between pieces of software, so that value can flow fast. Matthew Skelton and Manuel Pais, the authors of *Team Topologies*, created the technique, and members of the wider Domain-Driven Design community refined it.

The heuristics are openly available, under a CC BY-SA licence, in the [Independent Service Heuristics repository](https://github.com/TeamTopologies/Independent-Service-Heuristics) on GitHub.

<div class="practice-example">
<img src="/images/independent-service-heuristics-ish-saas.webp" alt="A package and a stack of coins inside a light blue cloud, with four people below and a green tick beside it" loading="lazy">
<div>

#### Could it be a cloud service?

The core question is: *"Could this thing be run as a cloud-hosted (SaaS) service or product?"* If a part of your business could stand on its own as a service, with its own customers and its own revenue, it is probably a good boundary for a team and its software.

</div>
</div>

## Why?

- **Choose an area of focus.** The questions help teams get started and avoid analysis paralysis. They show quickly where to focus, or that an area is not worth further discovery after all.
- **Meaningful conversations.** People with a range of skills and backgrounds can discuss boundaries together, and create alignment across organisational boundaries.

> "When designing organizations for fast flow of change, we need to find effective boundaries between different streams of change… The ISH approach covers many typical situations in modern software but not all. It's designed to stimulate conversation and provide a frame for thinking, not as a perfect "catch-all" tool."

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/independent-service-heuristics-ish-candidates.webp" alt="" loading="lazy">
<p class="practice-stage__label">1. Find candidates</p>

What could be independent?

</div>
<div class="practice-stage">
<img src="/images/independent-service-heuristics-ish-cluster.webp" alt="" loading="lazy">
<p class="practice-stage__label">2. Cluster</p>

Remove duplicates, group.

</div>
<div class="practice-stage">
<img src="/images/independent-service-heuristics-ish-questions.webp" alt="" loading="lazy">
<p class="practice-stage__label">3. Ask the questions</p>

Ten heuristics per candidate.

</div>
<div class="practice-stage">
<img src="/images/independent-service-heuristics-ish-count.webp" alt="" loading="lazy">
<p class="practice-stage__label">4. Count</p>

Yes, maybe or no.

</div>
</div>

### 1. Find candidates

Ask the team to think about, and write down, parts of the business, tasks, software applications and customer journeys that could become an independent domain, service or value stream.

### 2. Cluster

Remove duplicates and group similar ideas.

### 3. Ask the ten questions

For each candidate, go through the ten heuristics.

<div class="practice-steps">

1. **Sense check:** could it make any logical sense to offer this thing "as a service"? Is it independent enough? Would consumers understand or value it? Would it simplify execution?
2. **Brand:** could you imagine this thing branded as a public cloud service (like *AvocadoOnline.com* 🥑)? Would it be a viable business or "micro-business"? Would it be a compelling offering? Could a marketing campaign be convincing?
3. **Revenue and customers:** could it be managed as a viable cloud service in terms of revenue and customers? Would there be a paid offering, with recurring revenue from subscriptions? Is there a clearly defined customer base or segment?
4. **Cost tracking:** could the organisation track the costs of, and the investment in, this thing separately from similar things? Are the full costs of running it (infrastructure, data storage, data transfer, licences) transparent, or possible to find out? Is it fairly separate from other things in the organisation?
5. **Data:** can you clearly define the input data it needs from other sources? Is it fairly independent of data sources? Are the sources internal and under your control? Is the input data clean, and available "as a service", in a self-service way?
6. **User personas:** could it have a small, well-defined set of user types or customers? Does it meet specific user needs? Do you know these users and their needs, or can you describe them easily?
7. **Teams:** could a team, or a set of teams, effectively build and operate a service based on this thing? Would the cognitive load (the breadth of topics and context switching) be limited enough for the team to focus and succeed? Could it work without significant infrastructure or other platform abstractions?
8. **Dependencies:** could the team act independently of other teams most of the time? Is it logically independent of other things? Could the team "self-serve" its dependencies from a platform, without being blocked?
9. **Impact and value:** would the scope give a team an impactful and engaging challenge? Is it big enough to make an impact, and engaging for talented people? Would customers and the organisation clearly recognise its value?
10. **Product decisions:** could the team "own" its product roadmap and direction? Does it provide distinct value in a well-defined area? Can the team set its own roadmap based on what it learns is best for the product and its users, rather than the requirements and priorities of other teams?

</div>

### 4. Count the answers

<div class="practice-example">
<img src="/images/independent-service-heuristics-ish-answers.webp" alt="A table with four purple sticky notes for candidate streams in the first column and ten columns of green, yellow and red notes. The first and last rows are mostly green; the middle rows have more yellow" loading="lazy">
<div>

#### Yes, maybe or no

Record the answer to each question for each candidate: yes (green), maybe (yellow) or no (red).

The more yes and maybe answers a candidate gets, the more likely it is a good candidate for a separate stream of change.

</div>
</div>

{{ <youtube id="q8hwkDyL6Zs" title="Independent Service Heuristics - Matthew Skelton & Nick Tune - DDD Europe 2022" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Independent Service Heuristics (ISH) practice with your team, customers or stakeholders.

- [Independent Service Heuristics](https://github.com/TeamTopologies/Independent-Service-Heuristics) on GitHub
- [Finding good stream boundaries with Independent Service Heuristics](https://teamtopologies.com/key-concepts-content/finding-good-stream-boundaries-with-independent-service-heuristics) by Team Topologies
