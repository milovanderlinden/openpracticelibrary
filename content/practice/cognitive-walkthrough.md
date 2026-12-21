---
title: Cognitive walkthrough
template: practice.html
lang: en
date: '2024-02-09T09:55:10.575000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Make your service more useful
  authors:
  - brorsan2
  - milovanderlinden
  contributors:
  - author: brorsan2
    date: '2024-02-09'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - validate
  - learn
  - value
  mobiusTag: discovery
  icon: /images/cognitive-walkthrough-illustration.webp
  jumbotronAlt: Four numbered screens of a service along a dotted path. Steps 1 and 2 have a green check mark; step 3 has an orange cross and a yellow sticky note with a problem. Below, a user with an accessibility symbol and three team members walk through the steps together
  difficulty: moderate
  participants: []
---

## Introduction

A cognitive walkthrough is a method to evaluate the usability and accessibility of a service. The development team and a few users go through the service together, step by step, at a leisurely pace. At every step they ask whether a user would know what to do, and would understand what happened. Every place where the answer is "no" is a problem to fix.

Compared to other methods, a cognitive walkthrough is easy, effective and cheap to do. You don't need a finished product: a prototype or a test environment is enough.

## Why?

Poor usability and a lack of digital accessibility are costly: they lead to inefficient use, and to training and support costs. And correcting the deficiencies once the service has launched is expensive too. A cognitive walkthrough gives you:

- **Concrete feedback** on usability, accessibility and design.
- **Suggestions** on how to make your service better.
- **Early warnings**, because it helps identify potential problems in every phase of the development process.
- **A structure** for working on accessibility and usability.

## In practice

### Preparation

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/cognitive-walkthrough-assess.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Assess</p>

Check the accessibility level against WCAG.

</div>
<div class="practice-stage">
<img src="/images/cognitive-walkthrough-link.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Share a link</p>

To a prototype or test environment.

</div>
<div class="practice-stage">
<img src="/images/cognitive-walkthrough-book.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Book the users</p>

On site, hybrid or remote.

</div>
</div>

<div class="practice-steps">

1. **Assess the current accessibility level.** Get someone to assess your service with a WCAG (Web Content Accessibility Guidelines) assessment tool of your choice. Use the report to understand the technical debt that might exist.
2. **Share a link.** Give the users you want to try your service a link to the prototype or the test environment.
3. **Book the users.** Make an appointment for the review, on site, hybrid or remote, with users who are new to your service, or who have been in contact with your support for accessibility reasons.

</div>

### The walkthrough

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/cognitive-walkthrough-walk.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Walk through</p>

Step by step, at a leisurely pace.

</div>
<div class="practice-stage">
<img src="/images/cognitive-walkthrough-review.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Review each step</p>

Ask the four questions.

</div>
<div class="practice-stage">
<img src="/images/cognitive-walkthrough-report.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Report</p>

Compile a report with an action plan.

</div>
<div class="practice-stage">
<img src="/images/cognitive-walkthrough-celebrate.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Celebrate</p>

You've started, and that counts.

</div>
</div>

<div class="practice-steps">

1. **Walk through the service.** The development team and the users meet, and go through the service together, step by step, at a leisurely pace. Let the users do the steps, and keep the task realistic, such as "register as a job seeker".
2. **Review each step.** Look at every step from a usability and accessibility perspective, and against current requirements, guidelines and recommendations. The four classic questions of a cognitive walkthrough help:
   - **Q1:** Will the user try to achieve the right result?
   - **Q2:** Will the user notice that the correct action is available?
   - **Q3:** Will the user connect the correct action with the result they want?
   - **Q4:** After the action, will the user see that they are making progress?
3. **Compile a report with an action plan.** Write down every problem you found, and what you are going to do about it.
4. **Celebrate** that you have started working on accessibility and usability. It will lead to better results for your service!

</div>

<div class="practice-example practice-example--wide">
<img src="/images/cognitive-walkthrough-log.webp" alt="An example walkthrough log for registering as a job seeker, with five steps and the four questions per step. Step 2, choose Register, fails Q2: the Register button is light grey on white and can't be reached with the keyboard; action: raise the contrast and make it a real button. Step 3, fill in personal details, fails Q3: the Personal ID field has no example, so people type it in the wrong format; action: add a hint and accept both formats. Step 4, upload a CV, fails Q4: an upload error is only shown as a red border and a screen reader says nothing; action: show the error in text and announce it. Steps 1 and 5 pass" loading="lazy">
<div>

#### A walkthrough log

An example of how a team could log a walkthrough: one row per step, the answers to the four questions, the problem found, and the action that goes into the action plan.

</div>
</div>

<p class="practice-credit">Contributed by the Swedish Public Employment Service (Arbetsförmedlingen)</p>

## Links we love

Check out these great links which can help you dive a little deeper into running the Cognitive walkthrough practice with your team, customers or stakeholders.

- [Nielsen Norman Group workshop guide](https://www.nngroup.com/articles/cognitive-walkthrough-workshop/)
- [Wikipedia - Cognitive Walkthrough](https://en.wikipedia.org/wiki/Cognitive_walkthrough)
- [Usability Body of Knowledge - Cognitive Walkthrough](https://www.usabilitybok.org/cognitive-walkthrough)
