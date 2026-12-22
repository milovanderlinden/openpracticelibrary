---
title: Test Driven Development
template: practice.html
lang: en
date: '2018-09-10T11:36:21.873000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Improving your software in short development cycles.
  authors:
  - syvanen
  - zenigata
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2018-09-10'
  - author: zenigata
    date: '2018-09-10'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  - foundation
  - delivery
  mobiusTag: foundation
  icon: /images/test-driven-development-illustration.webp
  jumbotronAlt: A screen with a code symbol inside a cycle of three arrows connecting a red circle with a cross, a green circle with a tick, and a blue circle with a wrench
  people: 1+
  time: Minutes per cycle, ongoing
  difficulty: moderate
  participants:
  - Developers
  area: foundation-technical
---

## Introduction

Test Driven Development (TDD) is a way of developing software by repeating a very short cycle. Each requirement is first turned into a test, and only then is the code written to pass that test. This gives the developer a safety net, which keeps bugs out and makes it safe to improve the code.

This is the opposite of development where code can be added without proof that it meets the requirements.

## Why?

- **Small steps.** Developers make small improvements, because the code at first only needs to pass the test.
- **Modular, flexible code.** Code grows in small, independent units.
- **Fast feedback.** The tests tell you straight away whether your last change, or refactoring, broke something that used to work.
- **A detailed specification.** Together, the tests describe precisely what the code does.

## In practice

<div class="practice-example">
<img src="/images/test-driven-development-cycle.webp" alt="A cycle of three arrows around a screen with a code symbol: from a red circle with a cross, to a green circle with a tick, to a blue circle with a wrench, and back to red" loading="lazy">
<div class="practice-example__body">

### Red, green, refactor

TDD follows a cycle of three steps, which each take only minutes. Red: a new test fails. Green: the simplest code makes it pass. Refactor: you clean up the code, while all tests stay green. Then you start again with the next small piece of behaviour.

</div>
</div>

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/test-driven-development-red.webp" alt="" loading="lazy">
<p class="practice-stage__label">Red</p>

Write a failing test

</div>
<div class="practice-stage">
<img src="/images/test-driven-development-green.webp" alt="" loading="lazy">
<p class="practice-stage__label">Green</p>

Make it pass

</div>
<div class="practice-stage">
<img src="/images/test-driven-development-refactor.webp" alt="" loading="lazy">
<p class="practice-stage__label">Refactor</p>

Clean up the code

</div>
<div class="practice-stage">
<img src="/images/test-driven-development-repeat.webp" alt="" loading="lazy">
<p class="practice-stage__label">Repeat</p>

Next small step

</div>
</div>

<div class="practice-steps">

1. **Write a test.** Pick the next small piece of behaviour, and write a test for it. Run it, and check that it fails for the right reason.
2. **Make it pass.** Write the simplest code that makes the test pass. Do not add more than the test asks for.
3. **Refactor.** Improve the code and the tests, remove duplication and clarify names. Run all tests after each change, and keep them green.
4. **Repeat.** Continue with the next test, in small steps, until the feature is done.

</div>

TDD works well together with [Pair Programming](/practice/pair-programming/), and the tests become part of the [Test Automation](/practice/test-automation/) in your pipeline.

## Links we love

Check out these great links which can help you dive a little deeper into running the Test Driven Development practice with your team, customers or stakeholders.

- [Test-driven development](https://en.wikipedia.org/wiki/Test-driven_development) on Wikipedia
- [Programmer Test Principles](https://medium.com/@kentbeck_7670/programmer-test-principles-d01c064d7934) by Kent Beck
- [Test Automation](/practice/test-automation/)
- [Behavior-Driven Development](/practice/behavior-driven-development/)
