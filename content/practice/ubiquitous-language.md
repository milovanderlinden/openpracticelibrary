---
title: Ubiquitous Language
template: practice.html
lang: en
date: '2023-01-10T09:22:39.364000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Unambiguously define the terms and concepts of a business domain.
  authors:
  - jtudelag
  - milovanderlinden
  contributors:
  - author: jtudelag
    date: '2023-01-10'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - culture
  - learn
  - foundation
  mobiusTag: foundation
  icon: /images/ubiquitous-language-illustration.webp
  jumbotronAlt: Two people, each with a speech bubble holding a different green shape, a square and a circle, with arrows from both to an open book in the middle that lists a square, a circle and a triangle with their descriptions
  people: 3+
  time: Ongoing
  difficulty: easy
  participants:
  - Team
  - Product Owner
  - Stakeholders
  - Users
  perspectives:
  - domain-driven-design
---

## Introduction

Ubiquitous Language is the practice of building a precise, unambiguous language that everyone involved in developing the software shares. It is usually a common language between the development team and the users, but it does not stop there: the Product Owner and other stakeholders adopt it too.

The practice comes from Domain-Driven Design. Eric Evans introduced it in 2003, in his book "Domain-Driven Design: Tackling Complexity in the Heart of Software".

## Why?

When a business domain is complex, team members and users often understand the same concept differently. Examples are "time travelling" in AI model development, or "merge versus join" in data engineering.

Without a shared understanding, the team delivers more slowly and with lower quality. Users get frustrated too, because what is built is not what they had in mind.

A Ubiquitous Language helps to:

- understand the business domain and the users better
- remove ambiguity from the development process
- create a common language for everyone involved, especially developers and users

## In practice

<div class="practice-example">
<img src="/images/ubiquitous-language-glossary.webp" alt="An open book with three entries, each a coloured shape, a green square, a blue circle and an orange triangle, followed by lines of text on both pages" loading="lazy">
<div class="practice-example__body">

### The glossary

The result of the practice is a glossary of terms and concepts, with their definitions. Make it available to everyone involved, not only the developers, so they can read and review it. A git repository works well, because changes can be tracked and suggested.

Do not be afraid to draw instead of write: some concepts are easier to explain in a diagram than in words.

</div>
</div>

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/ubiquitous-language-collect.webp" alt="" loading="lazy">
<p class="practice-stage__label">Collect</p>

Concepts from other practices

</div>
<div class="practice-stage">
<img src="/images/ubiquitous-language-define.webp" alt="" loading="lazy">
<p class="practice-stage__label">Define</p>

Write the definitions

</div>
<div class="practice-stage">
<img src="/images/ubiquitous-language-validate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Validate</p>

Ask for feedback

</div>
<div class="practice-stage">
<img src="/images/ubiquitous-language-iterate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Iterate</p>

Keep it alive

</div>
</div>

<div class="practice-steps">

1. **Collect domain concepts.** Gather them from other practices. [Event Storming](/practice/event-storming/) is the perfect place to start: listen for concepts that matter for the domain, but that not all participants understand in the same way. Other discovery practices, such as [Impact Mapping](/practice/impact-mapping/) and [Empathy Mapping](/practice/empathy-mapping/), work well too.
2. **Define them.** Write a definition for each concept, or draw it.
3. **Validate them.** Check the definitions with the development team, the users, the Product Owner and others, and ask for feedback.
4. **Iterate.** Keep refining the glossary, and use the same words in conversations, in the backlog and in the code.

</div>

## Media

{{ <youtube id="pMuiVlnGqjk" title="What is DDD - Eric Evans - DDD Europe 2019" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Ubiquitous Language practice with your team, customers or stakeholders.

- [Ubiquitous Language](https://martinfowler.com/bliki/UbiquitousLanguage.html) by Martin Fowler
- [Domain-Driven Design: Tackling Complexity in the Heart of Software](https://www.domainlanguage.com/ddd/) by Eric Evans
- [Developing the Ubiquitous Language](https://thedomaindrivendesign.io/developing-the-ubiquitous-language/)
- [Event Storming](/practice/event-storming/)
- [Domain Storytelling](/practice/domain-storytelling/)
