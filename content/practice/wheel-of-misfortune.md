---
title: Wheel-of-Misfortune
template: practice.html
lang: en
date: '2021-08-03T10:33:49.317000+00:00'
updated: '2026-12-22'
extra:
  subtitle: A game that builds the confidence of on-call engineers through simulated outages.
  authors:
  - msanecki
  - milovanderlinden
  contributors:
  - author: msanecki
    date: '2021-08-03'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - learn
  - culture
  - methods
  mobiusTag: foundation
  icon: /images/wheel-of-misfortune-illustration.webp
  jumbotronAlt: A drawn prize wheel with coloured segments and a yellow pointer, a curved arrow showing it spinning, a red alarm bell and a person next to it
  people: 3 to 12
  time: 1 to 2 hours
  difficulty: easy
  participants:
  - The team
  - A game master
  - A volunteer on-call engineer
---

## Introduction

The Wheel of Misfortune is an informal exercise, or game, that builds the confidence of on-call engineers through simulated outage scenarios. A volunteer spins a wheel, gets an incident, and talks the group through how they would solve it.

With the game you:

- practise debugging and solving problems under stress
- make sure everyone understands the incident response protocol
- encourage effective communication within your team and organisation
- promote a blameless culture
- share the experience of past incidents

Many thanks to Pavlos Ratis ([dastergon](https://github.com/dastergon)) for creating and publishing tooling for the game, and to Jakub Filipczak ([jfilipcz](https://github.com/jfilipcz)) and Pavlos Ratis for discussing the idea and how to extend it for other purposes.

## Why?

The game is a great way to train new hires, interns and experienced engineers to become well-rounded on-call engineers.

You can also go beyond the original idea and use it to check how well your team or organisation is prepared for unexpected events of any kind.

Depending on how you run the exercise, it is also a chance to check that your monitoring and alerting work the way you think they do.

## In practice

Three terms are used in the game:

- **Scenario:** a past or made-up incident.
- **Game master:** the person who hosts and coordinates the session.
- **Volunteer:** the trainee on-call engineer.

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/wheel-of-misfortune-spin.webp" alt="" loading="lazy">
<p class="practice-stage__label">Spin</p>

Pick a scenario at random

</div>
<div class="practice-stage">
<img src="/images/wheel-of-misfortune-investigate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Investigate</p>

Explain each step you would take

</div>
<div class="practice-stage">
<img src="/images/wheel-of-misfortune-communicate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Communicate</p>

Keep the group in the loop

</div>
<div class="practice-stage">
<img src="/images/wheel-of-misfortune-debrief.webp" alt="" loading="lazy">
<p class="practice-stage__label">Debrief</p>

Share what everyone learned

</div>
</div>

<div class="practice-example">
<img src="/images/wheel-of-misfortune-session.webp" alt="A drawn session: a large screen with a bar chart in which one bar is red, a volunteer at a laptop in front of it, a game master with a speech bubble on the left, and three team members on the right" loading="lazy">
<div class="practice-example__body">

### The session

The volunteer sits in front of the group and works on the incident. The game master answers their questions, for example about what a dashboard shows. The rest of the team watches, suggests other ways to debug the problem, and can be called in to help with their expertise.

You can use the [Wheel of Misfortune tool](https://dastergon.github.io/wheel-of-misfortune/) by Pavlos Ratis, with its [instructions](https://dastergon.github.io/wheel-of-misfortune/instructions.html). It has a wheel to spin, a list of incident actions (acknowledge, mitigate, triage, resolve) and a timer.

</div>
</div>

### The game master

<div class="practice-steps">

1. **Choose a volunteer.** Pick a volunteer to be the primary on-call engineer, in front of the group.
2. **Match the difficulty.** Balance the volunteer's experience with the difficulty of the incident.
3. **Assist.** Answer the questions that come up with each action or dashboard the volunteer looks at. Involve the rest of the team and ask them for other ways to debug the problem. Over time, team members can be made available to help with particular topics.
4. **Debrief.** At the end, talk about what everyone learned.

</div>

### The volunteer

<div class="practice-steps">

1. **Spin the wheel.** Try to fix the simulated outage you get.
2. **Explain your actions.** Tell the game master and the group what you would do to find the root cause and solve the incident, such as queries to run or dashboards to check.
3. **Watch the time.** This is a simulated incident response, not routine troubleshooting. In a real incident, you might breach a service level agreement or objective, so time matters.
4. **Involve the group.** Keep everyone in the loop, and ask questions to people with the right expertise.

</div>

Most importantly: have fun!

To test your systems for real, see [Chaos Engineering](/practice/chaos-engineering/). To learn from real incidents, see [Blameless Postmortem](/practice/blameless-postmortem/).

## Links we love

- [Wheel of Misfortune](https://dastergon.github.io/wheel-of-misfortune/), a tool by Pavlos Ratis
- [Accelerating SREs to on-call and beyond](https://sre.google/sre-book/accelerating-sre-on-call/), with an example of the exercise, in the Site Reliability Engineering book by Google
