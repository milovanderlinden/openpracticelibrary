---
title: Ping-Pong Programming
template: practice.html
lang: en
date: '2020-03-30T21:31:10.661000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Where Pair Programming meets TDD
  authors:
  - mabulgu
  - milovanderlinden
  contributors:
  - author: mabulgu
    date: '2020-03-30'
  - author: milovanderlinden
    date: '2026-12-22'
  area: foundation-culture-and-collaboration
  perspectives: []
  icon: /images/ping-pong-programming-illustration.webp
  jumbotronAlt: Two developers on either side of one screen, with a dashed arc between them like the path of a ball; a red cross marks the failing test on one side of the arc and a green tick marks the passing test on the other; a second arc below shows the turn going back
  people: 2+
  time: The length of a coding session
  difficulty: medium
  participants:
  - Developers
  tags:
  - culture
  - delivery
  mobiusTag: foundation
---

## Introduction

Ping-Pong Programming, also called Ping-Pong Pair Programming, combines [Pair Programming](/practice/pair-programming/) with [Test-Driven Development](/practice/test-driven-development/) (TDD). Two developers share one piece of work and take turns: one writes a failing test, the other writes just enough code to make it pass and then writes the next failing test. The work bounces back and forth like a ball over a table tennis net.

## Why?

On top of the benefits of [Pair Programming](/practice/pair-programming/) itself, Ping-Pong Programming:

- **Builds in TDD:** you can't skip the tests, because every turn starts with one. See the [three rules of TDD](http://butunclebob.com/ArticleS.UncleBob.TheThreeRulesOfTdd).
- **Gives a rhythm:** the clear handover makes it easy to find a pace, even right after switching pairs.
- **Keeps the problem small:** each turn deals with one test, so both developers stay in sync and pick up the flow quickly.
- **Balances the pair:** when one developer knows more than the other, taking turns at writing tests and making them pass keeps both at the keyboard and both learning.
- **Makes it a game:** passing the ball back and forth adds a bit of fun and motivation.

## In practice

Say there are two developers, A and B.

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/ping-pong-programming-red.webp" alt="" loading="lazy">
<p class="practice-stage__label">Red</p>

A writes a failing test.

</div>
<div class="practice-stage">
<img src="/images/ping-pong-programming-green.webp" alt="" loading="lazy">
<p class="practice-stage__label">Green</p>

B makes it pass.

</div>
<div class="practice-stage">
<img src="/images/ping-pong-programming-next.webp" alt="" loading="lazy">
<p class="practice-stage__label">Serve back</p>

B writes the next failing test.

</div>
<div class="practice-stage">
<img src="/images/ping-pong-programming-refactor.webp" alt="" loading="lazy">
<p class="practice-stage__label">Refactor</p>

Either tidies up, tests green.

</div>
</div>

<div class="practice-steps">

1. **A writes a failing test.**
2. **B makes it pass,** writing only enough code to do so.
3. **B writes the next failing test.**
4. **A makes that one pass,** again with only enough code.
5. **Refactor when it helps.** Either developer can refactor, but only while all tests pass.
6. **Keep going** until both agree there are no more tests to write for the unit you are working on.

</div>

The best setup is two developers side by side at one computer, with two monitors, two keyboards and two mice. Remote pairs can do the same with a shared editing tool, such as [Live Share](https://marketplace.visualstudio.com/items?itemName=MS-vsliveshare.vsliveshare).

<div class="practice-example">
<img src="/images/ping-pong-programming-mob.webp" alt="Five drawn developers in a ring around one screen, with a dashed line passing from each to the next; red crosses and a green tick near some of them show failing and passing tests going round" loading="lazy">
<div class="practice-example__body">

### Ping-Pong Mob Programming

You can play Ping-Pong with a whole group too, as a form of [Mob Programming](/practice/mob-programming/):

- One developer writes a failing unit test.
- The next developer, for example the one sitting beside them, writes as little code as possible to make it pass.
- The developer after that writes the next failing test, and so it goes round.
- Anyone can refactor any code when needed, but only while the tests pass.
- When the person at the keyboard asks for help, the rest of the group helps out, without other interruptions.

</div>
</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Ping-Pong Programming practice with your team, customers or stakeholders.

- [Pair Programming Ping Pong Pattern](http://wiki.c2.com/?PairProgrammingPingPongPattern) on the C2 wiki
- [Ping-Pong Pair Programming](http://web.archive.org/web/20211023085328/https://dzone.com/articles/ping-pong-pair-programming) on DZone (archived copy)
- [Ping-Pong Programming: Enhance Your TDD and Pair Programming Practices](http://web.archive.org/web/20250327164324/https://www.agileconnection.com/article/ping-pong-programming-enhance-your-tdd-and-pair-programming-practices) on AgileConnection (archived copy)
- [Ping-Pong Pair Programming](https://anthonysciamanna.com/2015/04/18/ping-pong-pair-programming) by Anthony Sciamanna
- [The Three Rules of TDD](http://butunclebob.com/ArticleS.UncleBob.TheThreeRulesOfTdd) by Robert C. Martin
- [Pair Programming](/practice/pair-programming/)
- [Mob Programming](/practice/mob-programming/)
- [Test-Driven Development](/practice/test-driven-development/)
