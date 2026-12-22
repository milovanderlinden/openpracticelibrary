---
title: Mutation Testing
template: practice.html
lang: en
date: '2022-07-25T12:46:12.353000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Design new software tests and evaluate the quality of existing ones.
  authors:
  - sebw
  - milovanderlinden
  contributors:
  - author: sebw
    date: '2022-07-25'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - delivery
  - measure
  mobiusTag: foundation
  icon: /images/mutation-testing-illustration.webp
  jumbotronAlt: Two drawn blocks of code side by side with an arrow between them; in the second block one line is changed and highlighted in orange, and an orange bug sits next to it. Below, one test passes with a green tick and one fails with a red cross, linked by a red dotted line to the bug
  people: 1+
  time: Minutes to hours per run, depending on the size of the code
  difficulty: moderate
  participants:
  - Developers
  - Testers
---

## Introduction

Mutation testing changes a program in small ways, to check whether your tests notice. Each changed version is a **mutant**. When a test fails on a mutant, because its behaviour now differs from the original, the test has **killed** the mutant. A mutant that no test notices has **survived**.

<div class="practice-example">
<img src="/images/mutation-testing-illustration.webp" alt="Two drawn blocks of code side by side with an arrow between them; in the second block one line is changed and highlighted in orange, and an orange bug sits next to it. Below, one test passes with a green tick and one fails with a red cross, linked by a red dotted line to the bug" loading="lazy">
<div>

#### A mutant, and the test that kills it

The tool copies the code and changes one small thing, for example a `<` into a `<=`. If one of your tests now fails, it has caught the change: the mutant is killed.

</div>
</div>

## Why?

- **Find weakly tested code:** the code where mutants are not killed.
- **Find weak tests:** the tests that never kill a mutant.
- **Measure test quality** with the mutation score: the number of mutants killed divided by the total number of mutants.
- **Learn how errors spread** through the program, and how a wrong state propagates.

<div class="practice-example">
<img src="/images/mutation-testing-killed-survived.webp" alt="Two drawn cases side by side. Left: a mutant with a crossed-out bug, one of its three tests failing, and a green tick at the bottom. Right: a mutant with a bug and an orange exclamation mark, all three tests passing, and a red cross at the bottom" loading="lazy">
<div>

#### Killed or survived

- **Killed** (left): a test fails on the mutant. Your tests protect this code. That's good.
- **Survived** (right): every test still passes on the changed code. Your tests don't notice this change, so a real bug here could slip through as well.

</div>
</div>

## In practice

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/mutation-testing-mutate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Mutate</p>

Small changes.

</div>
<div class="practice-stage">
<img src="/images/mutation-testing-run.webp" alt="" loading="lazy">
<p class="practice-stage__label">Run the tests</p>

On every mutant.

</div>
<div class="practice-stage">
<img src="/images/mutation-testing-killed.webp" alt="" loading="lazy">
<p class="practice-stage__label">Killed</p>

A test failed.

</div>
<div class="practice-stage">
<img src="/images/mutation-testing-survived.webp" alt="" loading="lazy">
<p class="practice-stage__label">Survived</p>

Improve the tests.

</div>
<div class="practice-stage">
<img src="/images/mutation-testing-score.webp" alt="" loading="lazy">
<p class="practice-stage__label">Score</p>

Killed out of total.

</div>
</div>

<div class="practice-steps">

1. **Choose a tool** for your language, for example:
   - Python: [Mutatest](https://mutatest.readthedocs.io/en/latest/), [MutPy](https://github.com/mutpy/mutpy) or [mutmut](https://github.com/boxed/mutmut);
   - Java: [PIT](https://pitest.org/);
   - C#, Scala and JavaScript: [Stryker](https://stryker-mutator.io/).
2. **Start from passing tests.** Make sure your test suite passes on the original code.
3. **Generate and test the mutants.** The tool creates the mutants and runs your tests against each one.
4. **Study the survivors.** For each mutant that survived, decide whether the change matters. If it does, write or improve a test that kills it.
5. **Track the mutation score.** Watch the score over time as a measure of how good your tests are.

</div>

{{ <youtube id="Ua97prXLohk" title="Mutation Testing: Did my test break my code ? 🤔 (Maha Alsayasneh, Olivier Leplus)" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Mutation Testing practice with your team, customers or stakeholders.

- [Practical mutation testing at scale: a view from Google](https://ieeexplore.ieee.org/document/9524503) on IEEE Xplore
- [Mutation testing](https://en.wikipedia.org/wiki/Mutation_testing) on Wikipedia
- [Mutation testing by example: execute the test](https://opensource.com/article/19/9/mutation-testing-example-execute-test) by Alex Bunardzic on Opensource.com
- [Test-Driven Development](/practice/test-driven-development/)
