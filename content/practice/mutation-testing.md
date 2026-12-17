---
title: Mutation Testing
template: practice.html
lang: en
date: '2022-07-25T12:46:12.353000+00:00'
extra:
  subtitle: Mutation testing is used to design new software tests and evaluate the quality of existing software tests.
  authors:
  - sebw
  mobiusTag: foundation
  icon: /images/mutation-testing.webp
  participants: []
---

## What Is

Mutation testing involves modifying a program in small ways.

Each mutated version is called a mutant and tests detect and reject mutants by causing the behavior of the original version to differ from the mutant. This is called killing the mutant.

## Why Do

The goals of mutation testing are multiple:

* identify weakly tested pieces of code (those for which mutants are not killed)
* identify weak tests (those that never kill mutants)
* compute the mutation score, the mutation score is the number of mutants killed / total number of mutants.
* learn about error propagation and state infection in the program

## How To

Python

* [Mutatest](https://mutatest.readthedocs.io/en/latest/) 
* [Mutpy](https://github.com/mutpy/mutpy)

C#, Scala, Javascript

* [Stryker](https://stryker-mutator.io/)

## Media
{{ <youtube id="Ua97prXLohk" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Mutation Testing practice with your team, customers or stakeholders.

- [Practical Mutation Testing at Scale: A view from Google](https://ieeexplore.ieee.org/document/9524503)
- [Mutation testing definition by Wikipedia](https://en.wikipedia.org/wiki/Mutation_testing)
- [Mutation testing by example: Execute the test - by Alex Bunardzic](https://opensource.com/article/19/9/mutation-testing-example-execute-test)
