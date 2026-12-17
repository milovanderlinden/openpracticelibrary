---
title: Behavior-Driven Development
template: practice.html
lang: en
date: '2023-02-09T16:56:48.187000+00:00'
extra:
  subtitle: Creating a shared understanding of requirements in product teams
  authors:
  - rmarting
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/bdd.webp
  difficulty: moderate
  participants:
  - Product_Owner
  - Development_Team
  - Test_Team
  - Business_Owner
---

## What Is

Behavior-Driven Development (BDD) is a software development process focused on a test-first, agile testing practice that provides built-in quality by defining tests (and potentially automating them) specifying system behavior.

This practice is focused on the business value using patterns such as *Given/When/Then* to capture the behavior of the system from a conversation between business and technical people.

## Why Do

This is a way for product teams to work that closes the gap between business and technical people by:

* Creating a shared understanding of requirements using an ubiquitous language
* Helping guide development, decreasing rework, and increasing flow
* Creating business-facing scenarios that attempt to describe the behavior of a story, feature, or capability from a user’s perspective

## How To

The BDD process requires to specify the tests of any software in terms of the desired behavior of the unit. The desired behavior consists of the requirements set by the business that has business value for whatever software unit under construction, this is referred to as an “outside-in” activity.

This process is based on conversations between business and technical people, sometimes identified as discovery workshops. Example Mapping, one of the examples of discovery workshops, is based on the idea that multiple examples of specific cases convey information better than a single bad abstraction of a concept.

Finally, the technical people will use these tests as part of the acceptance criteria of the building activities, or could automate them to guide the development life cycle.

This process could be summarized as:

<ol>
<li>Set up the scenario or desired behavior of the system</li>
<li>Document the different tests during the discovery workshops</li>
<li>Implement the tests or include them as part of the acceptance criteria of the development life cycle</li>
</ol>

## Media

![](/images/bdd.webp)

![](/images/example-mapping.webp)

## Links we love

Check out these great links which can help you dive a little deeper into running the Behavior-Driven Development practice with your team, customers or stakeholders.

- [Behavior-Driven Development (Wikipedia)](https://en.wikipedia.org/wiki/Behavior-driven_development)
- [Example Mapping - Open Practice Library](/practice/example-mapping/)