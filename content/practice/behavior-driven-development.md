---
title: Behavior-Driven Development
template: practice.html
lang: en
date: '2023-02-09T16:56:48.187000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Creating a shared understanding of requirements in product teams
  authors:
  - rmarting
  - milovanderlinden
  contributors:
  - author: rmarting
    date: '2023-02-09'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/behavior-driven-development-illustration.webp
  jumbotronAlt: A business person with a bag and a developer with a thought in their head share one speech bubble with the three steps of a scenario, and a green check mark
  difficulty: moderate
  participants:
  - Product_Owner
  - Development_Team
  - Test_Team
  - Business_Owner
---

## Introduction

A business person and a developer read the same requirement, and picture two different things. Behavior-Driven Development (BDD) closes that gap. It is a software development process built around a test-first, agile testing practice: the team defines tests that specify the behaviour of the system, and possibly automates them. Quality is built in from the start.

BDD focuses on business value. The behaviour is captured in a conversation between business and technical people, using a simple pattern: *Given* a context, *When* an event happens, *Then* this is the outcome.

{% <example img="/images/bdd.webp" alt="A drawing of a developer with a gear for a head and a product owner in a top hat. Their shared speech bubble reads: given context, when event, then outcome. Labels: systems behaviors, and understanding requirements"> %}
#### One conversation, one language

The developer and the product owner describe the system's behaviour together, in the same words: the context, the event, and the expected outcome.
{% </example> %}

## Why?

BDD is a way for product teams to work that closes the gap between business and technical people. It:

- **Creates a shared understanding** of requirements, using a ubiquitous language that everyone understands.
- **Guides development,** which decreases rework and increases flow.
- **Describes behaviour from the user's perspective,** in business-facing scenarios for a story, a feature or a capability.

## In practice

BDD specifies the tests of any software in terms of its desired behaviour. That behaviour comes from the requirements set by the business, which have business value for the software under construction. This is called working "outside in".

{% <stages count={3}> %}
{% <stage img="/images/behavior-driven-development-discover.webp" label="1 · Discover"> %}
Business and technical people explore the desired behaviour together, with concrete examples.
{% </stage> %}
{% <stage img="/images/behavior-driven-development-formulate.webp" label="2 · Formulate"> %}
Write the examples down as scenarios: Given, When, Then.
{% </stage> %}
{% <stage img="/images/behavior-driven-development-automate.webp" label="3 · Automate"> %}
Use the scenarios as acceptance criteria, or automate them as tests that guide development.
{% </stage> %}
{% </stages> %}

### Discover the behaviour with examples

The process is based on conversations between business and technical people, sometimes called discovery workshops. One of them is [Example Mapping](/practice/example-mapping/), based on the idea that several examples of specific cases convey information better than a single, poor abstraction of a concept.

{% <example img="/images/example-mapping.webp" alt="An example map: a yellow story card at the top, three blue rule cards below it, green example scenario cards under each rule, and red question cards on the side"> %}
#### An example map

A story (yellow) is broken down into the rules it must follow (blue). Each rule gets concrete examples (green), which become scenarios. Questions that nobody can answer yet go on red cards, so they don't block the conversation.
{% </example> %}

### Formulate the scenarios

Each example becomes a scenario, written in the Given, When, Then pattern. For example:

```text
Feature: Borrow a book

  Scenario: The book is available
    Given a member with no overdue books
    And the book "Thinking, Fast and Slow" is on the shelf
    When the member borrows the book
    Then the loan is registered
    And the return date is three weeks from today

  Scenario: The member has an overdue book
    Given a member with an overdue book
    When the member tries to borrow another book
    Then the loan is refused
    And the member is asked to return the overdue book first
```

Business people can read and check these scenarios, and developers can build from them.

### Automate, or use them as acceptance criteria

Finally, the technical people use the scenarios as part of the acceptance criteria of their work, or automate them as tests that guide the development life cycle. Tools such as Cucumber or Behave run scenarios written in this format directly.

## Links we love

Check out these great links which can help you dive a little deeper into running the Behavior-Driven Development practice with your team, customers or stakeholders.

- [Behavior-Driven Development (Wikipedia)](https://en.wikipedia.org/wiki/Behavior-driven_development)
- [Example Mapping - Open Practice Library](/practice/example-mapping/)
