---
title: Emerging Architecture
template: practice.html
lang: en
date: '2025-06-23T08:09:37.219000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Capture enough information to get started, build something, learn and iterate.
  authors:
  - eformat
  - springdo
  - tdbeattie
  - ilaria66
  - kattekrab
  - milovanderlinden
  contributors:
  - author: eformat
    date: '2025-06-23'
  - author: springdo
    date: '2025-06-23'
  - author: tdbeattie
    date: '2025-06-23'
  - author: ilaria66
    date: '2025-06-23'
  - author: kattekrab
    date: '2025-06-23'
  - author: milovanderlinden
    date: '2026-12-22'
  mobiusTag: foundation
  icon: /images/emerging-architecture-illustration.webp
  jumbotronAlt: Four stacks of coloured blocks on a line, growing from one block to four, with orange arrows between them and a green flag on top of the tallest stack
  participants: []
---

## Introduction

Emerging Architecture is the practice of having *just enough* architecture to keep product development moving, while staying flexible enough to change the architecture as more information becomes available.

Architecture is a critical concern when building software. In a changing environment, flexibility, adaptability and the willingness to change are key to success. Emerging Architecture means experimenting with the architecture, and adapting it as business, customer or regulatory needs change.

## Why?

- **Many perspectives.** Software architecture has to work from more than the design and build viewpoint. Deployment, testing and operational management all have their own concerns, and a good architecture tries to address as many as it can.
- **A continuous balancing act.** Getting it right means reviewing current and possible future requirements again and again, and checking how well the architecture fits them.
- **Some design up front, with honesty.** A certain amount of up-front architecture and design is always needed. Pair it with the flexibility and honesty to change the initial architecture as answers to uncertain questions are found.
- **Improve throughout the life cycle.** The architecture can keep getting better for as long as the product lives.
- **No wasted work.** You don't spend time on a comprehensive architecture that doesn't add business value yet. The product's direction may change, or features may be re-prioritised, so that part of the architecture would never have been used.

The idea is to get just enough knowledge and shared understanding of the business domain, and just enough of the logical architecture, to deliver high-value features. The major architectural approaches, such as decoupled services, event-driven architecture, APIs and streaming applications, can be decided at this stage, and then refined in the following iterations.

## In practice

For example, a team built a learning platform this way, one sprint at a time.

<div class="practice-steps">

1. **Find the components.** The team used [Event Storming](/practice/event-storming/) to find the components of the platform: notification, search, payments, topics, courses and more.
2. **Sprint 1: build just the first features.** The team built only the front end and the single sign-on service. The front end registers a new user with the sign-on service, and after a successful registration the user returns to the landing page.
3. **Sprint 2: add what the next features need.** The team added two new services, each with its own database: one for courses and one for course topics. The front end now gets the catalogue of all courses for the landing page, and the topics while a new user is onboarding. After registration, the user now returns to the onboarding page.
4. **Keep iterating.** In every next sprint, add and refine only the components that the next features need.

</div>

<div class="practice-example practice-example--wide">
<img src="/images/emerging-architecture-sprints.webp" alt="On the left, a column of pink and yellow sticky notes for the components found during Event Storming. In the middle, Sprint 1: two pink components, a sign-on service and a front end, with arrows going both ways between them. On the right, Sprint 2: the same two components, plus two new services, each with a database, that the front end calls" loading="lazy">
<div>

#### Two sprints of a learning platform

On the left, the components found with Event Storming. In Sprint 1, only the front end and the sign-on service exist. In Sprint 2, the front end also calls the new course and topic services, each with its own database.

</div>
</div>

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/emerging-architecture-just-enough.webp" alt="" loading="lazy">
<p class="practice-stage__label">Just enough</p>

Enough to deliver the next features.

</div>
<div class="practice-stage">
<img src="/images/emerging-architecture-together.webp" alt="" loading="lazy">
<p class="practice-stage__label">Design together</p>

Everyone contributes in parallel.

</div>
<div class="practice-stage">
<img src="/images/emerging-architecture-automate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Automate the toil</p>

People are the most valuable asset.

</div>
<div class="practice-stage">
<img src="/images/emerging-architecture-data.webp" alt="" loading="lazy">
<p class="practice-stage__label">Data matters</p>

Use it, and don't lose it.

</div>
<div class="practice-stage">
<img src="/images/emerging-architecture-iterate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Iterate</p>

Refine in every sprint.

</div>
</div>

<div class="practice-example practice-example--wide">
<img src="/images/emerging-architecture-groupthink.webp" alt="Five people stand in front of a whiteboard covered in linked sticky notes in four colours, all contributing to the same design" loading="lazy">
<div>

#### Technical design group-think

When technical leaders set a direction, instead of describing what to do, the team can find the information it needs to get started, and collaborate to iterate.

One way to get there is parallel thinking: everyone contributes their ideas together and at the same time, instead of following the way of thinking of the most senior person in the room. The emphasis is on what *can be*, not on what *is*. It's not about who is right or wrong; it helps everyone design a way forward.

</div>
</div>

### People are your most valuable asset

In knowledge work, people are usually the most expensive resource. So it makes sense to reduce toil, the undifferentiated manual work. Automating all the things is a never-ending trend, and it gives much better quality and feedback for the products.

### Data matters

In tech, we are flooded with data. But do we make the best use of the data in our applications and systems? When you design the architecture, consider the quantity and quality of the data in the applications and infrastructure. Engineering trade-offs often move data processing closer to edge devices, because sending all the data back to a central core isn't possible, given bandwidth or latency, or is simply too expensive. Think of the cloud.

We often forget how much data is *lost*. Lost data can be a massive lost opportunity for the business. It happens in cloud, IoT, industrial and even mobile web use cases, where data is processed on our phones.

See [Event Storming](/practice/event-storming/) and [The Big Picture](/practice/the-big-picture/) for more on how to adopt Emerging Architecture. Record important decisions as you go with [Architectural Decision Records](/practice/architectural-decision-records-adr/).

## Links we love

Check out these great links which can help you dive a little deeper into running the Emerging Architecture practice with your team, customers or stakeholders.

- [DevOps Culture and Practice with OpenShift](https://developers.redhat.com/e-books/devops-culture-and-practice-openshift) by Tim Beattie, Mike Hepburn, Noel O'Connor, Donal Spring and Ilaria Doria (Packt, 2021), which has a section on Emerging Architecture
- [Martin Fowler's books](https://martinfowler.com/books/)
- [Microservices](https://microservices.io/) by Chris Richardson
- [Sam Newman's books](https://samnewman.io/books/)
