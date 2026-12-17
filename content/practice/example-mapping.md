---
title: Example Mapping
template: practice.html
lang: en
date: '2019-09-23T00:25:52.711000+00:00'
extra:
  subtitle: Involving stakeholders in defining acceptance criteria
  authors:
  - jacobsee
  area: options
  tags: []
  perspectives: []
  icon: /images/example-mapping-2-.webp
  people: 2+
  time: up to 30 minutes per story
  difficulty: easy
  participants:
  - The Team
  - Product Owner
  - Stakeholders
  mobiusTag: options
---

## What Is

Example mapping is a technique for fleshing out and gaining clarity around the acceptance criteria for a given story. It is based on the idea that multiple examples of specific cases convey information better than a single bad abstraction of a concept.

## Why Do

Example mapping should be used when you have the right people in the room to be able to explain business rules and example scenarios, and a technical team that can ask the right questions about those rules. It should be used as a tool to ensure that the team appropriately understands what is expected of the story, and to get the stakeholders involved in the development of acceptance criteria. 

It also brings to light misunderstandings while discussing specific examples of business rules.

## How To

Example mapping uses four different colors of sticky notes, which are:

<ol>
<li>Yellow - for the story itself (as a header for the example map)</li>
<li>Blue - for specific rules associated with the story</li>
<li>Green - for examples of rules</li>
<li>Red - for questions that arise during the discussion</li>
</ol>

Begin by selecting a story and write it on a yellow sticky note. Place it at the top of your example map as a header. In a horizontal row underneath that, begin writing business rules on blue sticky notes. Beneath the blue business rules, create columns of green sticky notes with individual examples of those business rules. These could be relatively unstructured, Friends-style "The one where..." examples, or full blown Gherkin criteria.

As misunderstandings arise surrounding individual examples or entire business rules, add red stickies with questions written on them if the right people to answer the question or resolve the misunderstanding are not in the room.

When there are enough examples that everyone is comfortable with what is being asked in the story, they can be rewritten as both automated tests and acceptance criteria.

## Media

![](/images/example-mapping-2-.webp)

{{ <youtube id="VwvrGfWmG_U" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Example Mapping practice with your team, customers or stakeholders.

- [Example Mapping Introduction from Cucumber.io](https://cucumber.io/blog/example-mapping-introduction/)
- [Steering the Conversation with Example Mapping](https://xebia.com/blog/example-mapping-steering-the-conversation/)