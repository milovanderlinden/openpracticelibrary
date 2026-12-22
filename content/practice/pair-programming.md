---
title: Pair Programming
template: practice.html
lang: en
date: '2019-05-09T21:15:43.697000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Increasing the knowledge sharing and communication between team members
  authors:
  - syvanen
  - trncb
  - mabulgu
  - hsavolai
  - mvmaestri
  - ilaria66
  - jonathanjohnston
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2019-05-09'
  - author: trncb
    date: '2019-05-09'
  - author: mabulgu
    date: '2019-05-09'
  - author: hsavolai
    date: '2019-05-09'
  - author: mvmaestri
    date: '2019-05-09'
  - author: ilaria66
    date: '2019-05-09'
  - author: jonathanjohnston
    date: '2019-05-09'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  - culture
  - delivery
  mobiusTag: foundation
  icon: /images/pair-programming-illustration.webp
  jumbotronAlt: Two drawn people at one desk with one screen showing code brackets; the person on the left has the keyboard, next to the person on the right is a compass, and an arrow above the screen shows them swapping
  people: '2'
  time: From an hour to a whole day, with breaks
  participants:
  - Two team members
  area: foundation-culture-and-collaboration
  perspectives: []
  difficulty: easy
---

## Introduction

In pair programming, two team members work together on one task at one workstation: one screen, one keyboard and mouse. One of them types, the other thinks ahead and reviews, and they swap roles often.

## Why?

- **Knowledge sharing:** what one person knows, the other learns as they go, so knowledge doesn't sit with one person.
- **Higher quality:** the work is reviewed and improved while it is being done.
- **Trust:** working this closely builds trust between team members.
- **Faster flow:** there is no waiting for a review afterwards. Review happens as the code is written, so work is finished sooner.

<div class="practice-example practice-example--wide">
<img src="/images/pair-programming-async-vs-pair.webp" alt="Two drawn timelines. At the top, two people with one long bar each: short pieces of work bounce back and forth between them with dashed lines, with long waits in between, and a long double arrow underneath. At the bottom, a group works on one bar without interruption, with a short double arrow and a green tick" loading="lazy">
<div>

#### Waiting for reviews, or pairing

At the top, one person writes code and asks the other for a review. Every question and change bounces back and forth, with waiting in between, so the work takes a long time to finish. At the bottom, the pair reviews while they work, and finishes much sooner.

</div>
</div>

## In practice

<div class="practice-example">
<img src="/images/pair-programming-driver-navigator.webp" alt="Two drawn people at a desk with one screen. Above the person on the left, who has the keyboard, a bubble with code brackets; above the person on the right, a bubble with a compass, a flag and a dotted route" loading="lazy">
<div>

#### Driver and navigator

- **The driver** (left) has the keyboard and mouse, and focuses on the work at hand: writing the code.
- **The navigator** (right) focuses on the bigger picture: reviewing the code as it is written, keeping the goal in mind, and making sure the current task works towards it.

</div>
</div>

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/pair-programming-task.webp" alt="" loading="lazy">
<p class="practice-stage__label">Pick a task</p>

One at a time.

</div>
<div class="practice-stage">
<img src="/images/pair-programming-roles.webp" alt="" loading="lazy">
<p class="practice-stage__label">Take roles</p>

Driver and navigator.

</div>
<div class="practice-stage">
<img src="/images/pair-programming-review.webp" alt="" loading="lazy">
<p class="practice-stage__label">Review</p>

As you go.

</div>
<div class="practice-stage">
<img src="/images/pair-programming-switch.webp" alt="" loading="lazy">
<p class="practice-stage__label">Switch</p>

Every 15 minutes or so.

</div>
<div class="practice-stage">
<img src="/images/pair-programming-integrate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Integrate</p>

Small, often.

</div>
</div>

<div class="practice-steps">

1. **Pick a task** together, and agree on what done looks like.
2. **Take roles.** One person drives, at the keyboard; the other navigates.
3. **Review as you go.** The navigator reviews the work while it is done, asks questions, and keeps the goal in view.
4. **Switch roles often**, for example every 15 minutes, so both experience both sides of the work.
5. **Integrate often.** Commit and integrate small changes; the review has already happened.

</div>

### What pairing is not

Pairing is about working on the task together, as equals. It is not one person teaching the domain, mentoring, showing their code, asking for confirmation, or hunting for bugs in finished code. For those, other practices fit better, such as [Mentorship](/practice/mentorship/) or a [Code Review](/practice/code-review/).

### Pairing remotely

- **Share the same tools,** for code, documents and a whiteboard, so switching is easy.
- **Keep cameras on,** and use a continuous video call, so it feels like being in the same room. Breakout rooms work well for several pairs.
- **One shared screen:** whoever drives shares their screen, so it's clear where the focus is.
- **Rotate often:** short rotations keep both people engaged.
- **Silence is fine:** you don't have to talk all the time. Periods of quiet thinking and working are normal.

With more than two people, see [Mob Programming](/practice/mob-programming/).

## Links we love

Check out these great links which can help you dive a little deeper into running the Pair Programming practice with your team, customers or stakeholders.

- [Pair programming](https://en.wikipedia.org/wiki/Pair_programming) on Wikipedia
- [The last unicorn developer: pairing and mobbing](https://medium.com/@springdo/the-last-unicorn-developer-pairing-and-mobbing-c2caaa29b54) on Medium
- [The unwritten manual for pair programming](https://speakerdeck.com/lemiorhan/unwritten-manual-for-pair-programming) on Speaker Deck
- [Dragan Stepanovic's blog](https://draganstepanovic.com/), on pairing, mobbing and asynchronous code reviews
- [Mob Programming](/practice/mob-programming/)
