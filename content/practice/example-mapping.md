---
title: Example Mapping
template: practice.html
lang: en
date: '2019-09-23T00:25:52.711000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Involving stakeholders in defining acceptance criteria
  authors:
  - jacobsee
  - milovanderlinden
  contributors:
  - author: jacobsee
    date: '2019-09-23'
  - author: milovanderlinden
    date: '2026-12-22'
  area: options
  tags: []
  perspectives: []
  icon: /images/example-mapping-illustration.webp
  jumbotronAlt: A drawn example map. A yellow sticky note at the top, a row of four blue sticky notes below it, and columns of green sticky notes under the blue ones. Three red sticky notes to the right
  people: 2+
  time: up to 30 minutes per story
  difficulty: easy
  participants:
  - The Team
  - Product Owner
  - Stakeholders
  mobiusTag: options
---

## Introduction

Example Mapping is a short conversation that clarifies the acceptance criteria of a single story, before the team starts on it. Matt Wynne of Cucumber [introduced it in 2015](https://cucumber.io/blog/bdd/example-mapping-introduction/). It is based on the idea that several concrete examples explain a rule better than one abstract description.

{% <example img="/images/example-mapping-map.webp" alt="An example map. A yellow sticky note at the top, four blue sticky notes in a row below it, and green sticky notes in columns under the blue sticky notes: two under the first, one under the second, two under the third and one under the fourth. Three red sticky notes to the right" wide={true}> %}
#### Four colours

You use cards or sticky notes in four colours:

- **Yellow:** the story itself, at the top of the map.
- **Blue:** the rules, or acceptance criteria, for the story, in a row under the story.
- **Green:** examples that illustrate a rule, in a column under that rule.
- **Red:** questions that nobody in the room can answer yet, set aside.
{% </example> %}

## Why?

- **Shared understanding.** The team checks that it really understands what the story asks, before any work starts.
- **Stakeholders take part.** The people who know the business help write the acceptance criteria, instead of only approving them.
- **Misunderstandings surface early.** Talking through concrete examples quickly shows where people mean different things.
- **It shows how ready a story is.** The map gives instant feedback on the story, while you are still talking.
- **It feeds the tests.** The examples become automated tests and acceptance criteria.

Use Example Mapping when you have the right people together: people who can explain the business rules and give examples, and a technical team that can ask the right questions about those rules.

{% <example img="/images/example-mapping-feedback.webp" alt="Three small example maps on cards. The first has a story with two rules and a big pile of red sticky notes. The second has a very wide row of six rules, with a dashed line and scissors through the middle. The third has three rules, one of which has a long column of six green examples" wide={true}> %}
#### Read the map

- **Lots of red** means there is still a lot to learn about this story.
- **Lots of blue** means the story is big and complicated. Can you split it? Write the part you cut off on a new yellow card and put it on the backlog.
- **A rule with many examples** may be too complex. Are there several rules mixed together?
- **A rule without examples** is fine, if everyone understands it. You don't need to invent examples for the sake of it.
{% </example> %}

## In practice

{% <stages count={5}> %}
{% <stage img="/images/example-mapping-story.webp" label="1. Story"> %}
Write the story on a yellow card and put it at the top.
{% </stage> %}
{% <stage img="/images/example-mapping-rules.webp" label="2. Rules"> %}
Write each known rule on a blue card, in a row under the story.
{% </stage> %}
{% <stage img="/images/example-mapping-examples.webp" label="3. Examples"> %}
Put green examples under each rule they illustrate.
{% </stage> %}
{% <stage img="/images/example-mapping-questions.webp" label="4. Questions"> %}
Write open questions on red cards, set them aside and move on.
{% </stage> %}
{% <stage img="/images/example-mapping-vote.webp" label="5. Decide"> %}
Stop when the scope is clear or time is up, and decide whether the story is ready.
{% </stage> %}
{% </stages> %}

Pick one story and write it on a yellow card. In a row underneath, write the business rules you already know on blue cards. Under each rule, add green cards with examples of that rule. An example can be an informal "the one where…", like the titles of Friends episodes, or a full scenario in [Gherkin](https://cucumber.io/docs/gherkin/reference/) (given, when, then).

When a question comes up that nobody in the room can answer, write it on a red card and carry on. The red cards are the homework: who will find out the answer before the story starts? Discovering new rules or new stories is fine too: a new rule gets a blue card, a story that is out of scope gets a new yellow card.

{% <example img="/images/example-mapping-amigos.webp" alt="Three people standing around a table with an example map on it, and a 25-minute timer next to them"> %}
#### Keep it short

A small group, often a product owner, a developer and a tester (the "three amigos"), should be able to map a well-understood, well-sized story in about 25 minutes. If you can't, the story is probably too big or still too uncertain. That is useful to know too.
{% </example> %}

When there are enough examples that everyone is comfortable with what the story asks, rewrite them as acceptance criteria and as automated tests. This makes Example Mapping a natural first step in [Behaviour Driven Development](/practice/behavior-driven-development/).

## Media

{{ <youtube id="VwvrGfWmG_U" title="Introducing Example Mapping" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Example Mapping practice with your team, customers or stakeholders.

- [Matt Wynne: Introducing Example Mapping (Cucumber)](https://cucumber.io/blog/bdd/example-mapping-introduction/)
- [Steering the Conversation with Example Mapping (Xebia)](https://xebia.com/blog/example-mapping-steering-the-conversation/)
- [Gherkin reference](https://cucumber.io/docs/gherkin/reference/)
- [Behaviour Driven Development](/practice/behavior-driven-development/)
- [User Story Mapping](/practice/user-story-mapping/)
