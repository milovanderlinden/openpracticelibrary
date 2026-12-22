---
title: Security checklist
template: practice.html
lang: en
date: '2021-04-24T00:19:05.345000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Shift left security by running through a checklist during code review.
  authors:
  - ladynerd
  - milovanderlinden
  contributors:
  - author: ladynerd
    date: '2021-04-24'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - learn
  - delivery
  mobiusTag: delivery
  icon: /images/security-checklist-illustration.webp
  jumbotronAlt: A drawn code editor window with coloured lines of code, next to a checklist with four ticked boxes and one empty one; a green shield with a tick sits between them
  people: 2+
  time: A few minutes per code review
  difficulty: easy
  participants:
  - Code author
  - Reviewers
  - Testers
---

## Introduction

The security checklist helps development teams check their code for common security risks, every time, as part of their [code review](/practice/code-review/). The team at [SafeStack](https://safestack.io) created it to improve the security culture in development teams.

The earlier you find a vulnerability, the cheaper and easier it is to fix. Running through the checklist during code review moves security "to the left": into everyday work, instead of a check at the end.

The checklist has three phases: before the code is pushed, during the review, and before the review is marked complete.

## Why?

- **Consistent security habits:** the team applies secure coding practices every time, not only when someone remembers.
- **Better code review culture:** security becomes a normal part of reviewing code, and of the quality the team delivers.
- **A starting point:** it is a good first step towards building security into the development process. Adapt it to your own practice.

It is not complete. It isn't meant as a teaching tool on its own, a way to hold people accountable, or a full guide to secure development.

## In practice

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/security-checklist-push.webp" alt="" loading="lazy">
<p class="practice-stage__label">Before pushing</p>

The author removes all secrets.

</div>
<div class="practice-stage">
<img src="/images/security-checklist-review.webp" alt="" loading="lazy">
<p class="practice-stage__label">During review</p>

Reviewers and testers check the code.

</div>
<div class="practice-stage">
<img src="/images/security-checklist-complete.webp" alt="" loading="lazy">
<p class="practice-stage__label">Before completing</p>

Open risks are raised and logged.

</div>
</div>

### Introduce it step by step

<div class="practice-steps">

1. **Find enthusiasts.** Start with a core group of people who want to improve their code review culture.
2. **Start small.** Begin with a single system, and expand step by step.
3. **Measure.** Choose a few key quality metrics, and track them.
4. **Build it in.** Add the checklist to your code review requests as a template, and set up the review tools to require it. Printed copies near the team's desks can help too.

</div>

### The checklist

**Before pushing code to the team repository** (the author):

- Have all secrets, such as real passwords, keys and tokens, been removed from the committed code?

**During the review** (any reviewer other than the author, and testers):

- Have the right people been asked to review the code?
- Is the purpose of the change stated, and do the reviewers understand it?
- Is there debug functionality in the code? If so, can it only run in test environments?
- Is data supplied by users validated before it is used or stored, and escaped when it is passed to an interpreter?
- Do log entries cover all key events and states, include enough information to identify each event, and leave out secrets and customers' personal data?
- Are frameworks, libraries, tools and other dependencies used well, vetted when new, and up to date?
- Do responses use the right status codes, leave out information that should stay internal, and limit information to the right level of authorization?
- For testers: is the test coverage sufficient, and are misuse cases covered?

**Before completing the review:**

- Have risks that this review cannot fix been raised with the team, and logged somewhere they will be reviewed?

<div class="practice-example">
<img src="/images/security-checklist-in-review.webp" alt="A drawn code editor window next to a checklist with seven boxes, five of them ticked" loading="lazy">
<div class="practice-example__body">

### Change it to fit your team

Teams should adapt the checklist to their needs, but never drop a safety step just because they can't or don't want to do it. Involve the whole team in changes, and test the new version on a single system first. A good checklist is focused, brief, actionable, collaborative, tested and built into the workflow.

</div>
</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Security checklist practice with your team, customers or stakeholders.

- [Secure code checklist and implementation guide](http://web.archive.org/web/20220705182446/https://academy.safestack.io/wp-content/uploads/2022/03/secure_code_checklist_and_implementation_guide.pdf) by SafeStack (archived copy, PDF)
- [Agile Application Security](https://www.oreilly.com/library/view/agile-application-security/9781491938836/), the book by Laura Bell, Michael Brunton-Spall, Rich Smith and Jim Bird
- [Code Review](/practice/code-review/)
- [Threat Modeling](/practice/threat-modeling/)
