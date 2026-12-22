---
title: Domain Storytelling
template: practice.html
lang: en
date: '2018-11-07T20:41:32.665000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Learn domain language. Talk about requirements. Tell domain stories.
  authors:
  - hofstef
  - sherl0cks
  - milovanderlinden
  contributors:
  - author: hofstef
    date: '2018-11-07'
  - author: sherl0cks
    date: '2018-11-07'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - validate
  - ideate
  mobiusTag: discovery
  icon: /images/domain-storytelling-illustration.webp
  jumbotronAlt: A domain expert with a speech bubble tells a story. A moderator in red draws it on a board as pictograms, people, a speech bubble, a document and a laptop, linked by arrows with orange sequence markers
  participants:
  - moderator
  - domain experts
  - developers
  - product owner
  - business analysts
  area: discovery-loop-outcomes
  people: 2-20
  time: 10-30 min per Domain Story
  perspectives:
  - domain-driven-design
  difficulty: moderate
---

## Introduction

Domain Storytelling is a workshop format that helps people understand how other people and software systems work together. You can use it to analyse how a business process works today, or how it should work in the future. The method was developed by Stefan Hofer and Henning Schwentner, who describe it in their book *[Domain Storytelling](https://domainstorytelling.org/book)*.

The workshop is driven by domain experts. They tell typical examples of how they work: these are the *domain stories*. While they talk, a moderator records each story with a simple pictographic language, so the experts can see straight away whether the moderator has understood them. The moderator guides the experts with questions: *who* does *what*, *with what*, and *why*?

<div class="practice-example practice-example--wide">
<img src="/images/domain-storytelling-story.webp" alt="A domain story drawn in pictograms. On the left a customer, in the middle a cashier, on the right a laptop for the ticket system. Speech bubbles, two documents for the screen plan and an information sign for the reservation number lie between them, linked by arrows. Orange markers on the arrows show the order of the sentences" loading="lazy">
<div>

#### A domain story: booking cinema tickets

1. The customer asks the cashier for a reservation: movie, time and number of seats.
2. The cashier finds available seats in the screen plan of the ticket system.
3. The cashier recommends available seats to the customer.
4. The customer confirms the offered seats to the cashier.
5. The cashier marks the seats as reserved in the screen plan.
6. The ticket system generates a reservation number.
7. The cashier tells the customer the reservation number.

People and systems are *actors*. The speech bubbles, documents and the information sign are *work objects*. Each arrow is an *activity*, and the orange markers give the order of the sentences.

</div>
</div>

A domain story covers *one concrete example*. It shows what *actually* happens, rather than everything that could *possibly* happen. After a few stories, the participants can talk about the people, activities, tools, work objects and events in the domain. The conversation that starts with Domain Storytelling often continues with [user story mapping](/practice/user-story-mapping/), [example mapping](/practice/example-mapping/) or [event storming](/practice/event-storming/).

## Why?

- **Learn a new domain** and pick up its language, the start of a [ubiquitous language](/practice/ubiquitous-language/).
- **Elicit requirements** from the people who do the work.
- **Bridge gaps** between departments that only know their own part of a process.
- **Find boundaries** for (micro)services or bounded contexts, as in [Domain Driven Design](/blog/domain-driven-design/).
- **Show the change.** Make visible how new software will change current business processes.

## In practice

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/domain-storytelling-example.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Pick an example</p>

One concrete, typical case.

</div>
<div class="practice-stage">
<img src="/images/domain-storytelling-questions.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Ask</p>

Who does what, with what, why?

</div>
<div class="practice-stage">
<img src="/images/domain-storytelling-draw.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Draw while listening</p>

One sentence at a time.

</div>
<div class="practice-stage">
<img src="/images/domain-storytelling-check.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Check</p>

The experts confirm the story.

</div>
<div class="practice-stage">
<img src="/images/domain-storytelling-next.webp" alt="" loading="lazy">
<p class="practice-stage__label">5 · Continue</p>

Use it in the next practice.

</div>
</div>

<div class="practice-steps">

1. **Pick a concrete example.** Ask the domain experts for a typical case of their work, not for every variation. Each story takes 10 to 30 minutes.
2. **Ask who does what, with what, and why.** The moderator guides the experts through the story, one step at a time.
3. **Draw while listening.** Record each sentence as actor, activity and work object, and number the sentences in order.
4. **Check with the experts.** Because they see the picture grow, the experts correct misunderstandings straight away. Retell the finished story from the picture to confirm it.
5. **Tell the next story, and continue.** After a few stories, use what you learned in requirements, user stories, or the design of services and bounded contexts.

</div>

### Adapt it to your purpose

Domain Storytelling is versatile. Adapt the facilitation to what you want to learn:

- **The level of detail.** A *big picture* of a whole process, or a detailed workflow.
- **The time.** The process as it works today, or how it should work with new software.
- **The number of participants.** From a pair to a group of about 20.
- **The tools.** Pen and paper, sticky notes on a wall, or a digital modelling tool such as [Egon.io](https://egon.io/), a free tool by the creators of the method.

## Media

{{ <youtube id="63ck9AjH9O8" title="Domain Storytelling Overview with Red Hat Open Innovation Labs" /> }}

<p class="practice-credit">The cinema example is redrawn from the example on domainstorytelling.org by Stefan Hofer and Henning Schwentner.</p>

## Links we love

Check out these great links which can help you dive a little deeper into running the Domain Storytelling practice with your team, customers or stakeholders.

- [Domain Storytelling](https://domainstorytelling.org/), the website about the method, with training and articles
- [Quick start guide](https://domainstorytelling.org/quick-start-guide)
- [Domain Storytelling: A Collaborative, Visual, and Agile Way to Build Domain-Driven Software](https://domainstorytelling.org/book) by Stefan Hofer and Henning Schwentner, Addison-Wesley, 2022
- [Egon.io](https://egon.io/), a free modelling tool for domain stories
- [Awesome Domain Storytelling](https://github.com/hofstef/awesome-domain-storytelling), a curated list of resources
- [User Story Mapping](/practice/user-story-mapping/), [Event Storming](/practice/event-storming/) and [Domain Driven Design](/blog/domain-driven-design/)
