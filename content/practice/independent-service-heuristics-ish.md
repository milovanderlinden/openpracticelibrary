---
title: Independent Service Heuristics (ISH)
template: practice.html
lang: en
date: '2023-10-23T22:55:43.067000+00:00'
extra:
  subtitle: Sparking collaborative conversations to identify software boundaries that facilitate fast flow.
  authors:
  - matthewskelton
  - manupaisable
  - kattekrab
  mobiusTag: discovery
  icon: /images/opl-tt-ish2.webp
  people: 2+
  time: 1-2 hours
  difficulty: easy
  participants:
  - TheTeam
  - ProductOwner
  - Architect
---

## What Is

Independent Service Heuristics (ISH) is a set of questions teams can use to find where to set team and software boundaries that will enable Fast Flow of value. T﻿his technique was invented by the authors of *Team Topologies*, Matthew Skelton and Manuel Pais, and subsequently refined by other members of the wider Domain Driven Design community.

You'll find more information via the [Independent Service Heuristics GitHub Repository](https://github.com/TeamTopologies/Independent-Service-Heuristics) which is openly provided via the CC BY-SA license.

## Why Do

***C﻿hoosing an area of focus***

T﻿his practice helps teams to get started and avoid analysis paralysis by using a series of questions to help identify where to focus attention, or quickly decide an area of focus is not suitable for further discovery after all.

> "When designing organizations for fast flow of change, we need to find effective boundaries between different streams of change… The ISH approach covers many typical situations in modern software but not all. It's designed to stimulate conversation and provide a frame for thinking, not as a perfect "catch-all" tool."

I﻿SH is a good way to enable people with a range of skills and backgrounds to have meaningful conversations, and create alignment across organisational boundaries.

## How To

S﻿tart by asking “Could this thing be run as a cloud-hosted (SaaS) service or product?”

* A﻿sk the team to think about, and write down aspects of the business, relevant tasks, software applications, and customer journeys which could become an independent domain, service, or value stream.
* Remove duplicates and cluster similar ideas.
* Use this checklist to confirm, or discard areas of focus.

<ol>
<li><strong>Sense-check</strong>: \</li>
</ol>
   Could it make any logical sense to offer this thing "as a service"?

   * Is this thing independent enough?
   * Would consumers understand or value it?
   * Would it simplify execution?
<ol>
<li><strong>Brand</strong>: \</li>
</ol>
   Could you imagine this thing branded as a public cloud service (like *AvocadoOnline.com* 🥑)?

   * Would it be a viable business (or "micro-business") or service?
   * Would it be a compelling offering?
   * Could a marketing campaign be convincing?
<ol>
<li><strong>Revenue/Customers</strong>: \</li>
</ol>
   Could this thing be managed as a viable cloud service in terms of revenue and customers?

   * Would it be viable service with a paid offering?
   * Would it bring recurring revenue with subscription plans?
   * Is there a clearly-defined customer base or segment?
<ol>
<li><strong>Cost tracking</strong>: \</li>
</ol>
   Could the organisation currently track costs and investment in this thing separately from similar things?

   * Are the full costs of running this thing transparent or possible to discover considering infrastructure costs, data storage costs, data transfer costs, licence costs, etc.?
   * Is this thing fairly separate, disconnected from other things in the organisation?
   * Does the organisation track this separately?
<ol>
<li><strong>Data</strong>: \</li>
</ol>
   Is it possible to define clearly the input data (from other sources) that this thing needs?

   * Is the thing fairly independent from any data sources?
   * Are the sources internal (under our control, not external)?
   * Is the input data clean (not messy)?
   * Is the input data provided in a self-service way? Can the team consume the input data "as a service"?
<ol>
<li><strong>User Personas</strong>: \</li>
</ol>
   Could this thing have a small/well-defined set of user types or customers (user personas)?

   * Is the thing meeting specific user needs?
   * Do we know (or can we easily articulate) these user types and their needs?
<ol>
<li><strong>Teams</strong>: \</li>
</ol>
   Could a team or set of teams effectively build and operate a service based on this thing?

   * Would the cognitive load (breadth of topics/context switching) be bounded to help the team focus and succeed?
   * Would significant infrastructure or other platform abstractions be unnecessary?
<ol>
<li><strong>Dependencies</strong>: \</li>
</ol>
   Would this team be able to act independently of other teams for the majority of the time to achieve their objectives?

   * Is this thing logically independent from other things?
   * Could the team "self-serve" dependencies in a non-blocking manner from a platform?
<ol>
<li><strong>Impact/Value</strong>: \</li>
</ol>
   Would the scope of this thing provide a team with an impactful and engaging challenge?

   * Is the scope big enough to provide an impact? Would the scope be engaging for talented people?
   * Is there sufficient value to customers and the organization that the value would be clearly recognized?
<ol>
<li><strong>Product Decisions</strong>: \</li>
</ol>
    Would the team working on this thing be able to "own" their own product roadmap and the product direction?

    * Does this thing provide discrete value in a well-defined sphere of execution?
    * Can the team define their own roadmap based on what they discover is best for the product and its users (so that the team is not driven by the requirements and priorities of other teams)?

Answer these questions for each of the candidate streams you have identified. The more 'yes' or 'maybe' answers a possible stream has, the greater the chance that you have found a good candidate for being a separate stream of change.

## Media
{{ <youtube id="q8hwkDyL6Zs" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Independent Service Heuristics (ISH) practice with your team, customers or stakeholders.

- [GitHub repo for Team Topologies ISH](https://github.com/TeamTopologies/Independent-Service-Heuristics)
- [Finding good stream boundaries with Independent Service Heuristics](https://teamtopologies.com/key-concepts-content/finding-good-stream-boundaries-with-independent-service-heuristics)