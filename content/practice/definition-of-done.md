---
title: Definition of Done
template: practice.html
lang: en
date: '2018-08-29T20:14:43.236000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Shared knowledge and understanding of what it means for a work item to be done by a team
  authors:
  - tdbeattie
  - mtakane
  - mvmaestri
  - milovanderlinden
  contributors:
  - author: tdbeattie
    date: '2018-08-29'
  - author: mtakane
    date: '2018-08-29'
  - author: mvmaestri
    date: '2018-08-29'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - culture
  mobiusTag: foundation
  icon: /images/definition-of-done-illustration.webp
  jumbotronAlt: An orange sticky note, a work item, goes through a clipboard with five ticked items, and comes out green, with a big green tick
  participants:
  - The Team
  area: foundation-culture-and-collaboration
  people: 2+
  time: 15 minutes
  perspectives:
  - facilitation-tips-for-remote-sessions
  difficulty: easy
---

## Introduction

A Definition of Done is a short list of criteria that every work item must meet before anyone in the team calls it complete. The team creates it together, keeps it up to date and holds itself to it, and shares it with the people around the team.

It is also the place for the work that has to be done for each and every work item, both functional and non-functional: reviews, tests, documentation, security checks. Instead of agreeing on those again for every item, the team agrees on them once.

<div class="practice-example">
<img src="/images/DoD.webp" alt="Photo: a handwritten flip chart sheet on a glass wall, titled Definition of Done with a ticked box. It lists: 1, has been peer-reviewed; 2, has been PM-approved; 3, code coverage, critical paths; 4, passes pipeline quality gates; 5, is deployable to OCP; 6, execution documentation has been written; 7, meets acceptance criteria" loading="lazy">
<div>

#### An example

A team's Definition of Done on a flip chart:

1. Has been peer-reviewed
2. Has been PM-approved
3. Code coverage of the critical paths
4. Passes the pipeline quality gates
5. Is deployable to OCP (OpenShift Container Platform)
6. Execution documentation has been written
7. Meets the acceptance criteria

</div>
</div>

## Why?

- **Shared expectations.** It aligns the team and its stakeholders on what "done" includes, for example quality, assurance and documentation work during delivery.
- **Quality built in.** Quality work happens for every increment, instead of being saved up for the end.
- **No hidden work.** "Done, but still needs testing" disappears. Done means done.
- **Honest progress.** Only items that meet the definition count as finished, so plans and charts show where the team really stands.

<div class="practice-example practice-example--wide">
<img src="/images/definition-of-done-vs-acceptance-criteria.webp" alt="Three work items on sticky notes, each with its own number of acceptance criteria shown as dots, all lead to one clipboard with five ticked criteria, the Definition of Done. An arrow leads on to a big green tick" loading="lazy">
<div>

#### Not the same as acceptance criteria

Acceptance criteria describe what one particular item must do, and they differ for every item. The Definition of Done applies to all items in the same way. A common rule in the Definition of Done is that the item's acceptance criteria are met. For example, *search books*, *reserve a book* and *pay a fine* each have their own acceptance criteria, but all three must be peer reviewed, pass the tests in the pipeline, be deployable, have updated documentation and meet their acceptance criteria.

Its counterpart at the start of the work is the [Definition of Ready](/practice/definition-of-ready/): what an item needs before the team starts on it.

</div>
</div>

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/definition-of-done-brainstorm.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Brainstorm</p>

What must be true of every finished item?

</div>
<div class="practice-stage">
<img src="/images/definition-of-done-agree.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Agree</p>

Check that everyone can commit to it.

</div>
<div class="practice-stage">
<img src="/images/definition-of-done-visible.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Make it visible</p>

Put it next to the team's board.

</div>
<div class="practice-stage">
<img src="/images/definition-of-done-revisit.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Revisit</p>

Improve it as the team learns.

</div>
</div>

<div class="practice-example practice-example--wide">
<img src="/images/definition-of-done-create.webp" alt="A sheet with six coloured sticky notes, the criteria. Four people stand around it; three hold a thumb up, one a thumb down" loading="lazy">
<div>

#### Create it together

The whole team writes the criteria on sticky notes, groups them, and agrees on a short list. Typical criteria: peer reviewed, tests pass, deployable, documentation updated, accessible, security scan done. A quick vote, such as roman voting, shows whether everyone can commit to it. A thumb down is a good moment to talk, not a veto to ignore.

</div>
</div>

<div class="practice-steps">

1. **Bring the whole team together,** with the product owner, for about fifteen minutes.
2. **Ask: what must be true of every item before we call it done?** Everyone writes ideas on sticky notes: reviews, tests, documentation, deployment, security, accessibility.
3. **Group and discuss** the notes, and remove duplicates.
4. **Agree** on a short list that everyone can commit to. Check with roman voting (everyone shows a thumb up, sideways or down at the same time), [confidence voting](/practice/confidence-voting/), or a sticky note with each person's name.
5. **Make it visible.** Hang it next to the team's board, or pin it in your digital tools, and share it with stakeholders.
6. **Use it** whenever someone wants to move an item to Done.
7. **Revisit it** regularly, for example in a [retrospective](/practice/retrospectives/). As the team gets better, the definition can grow stronger.

</div>

### Tips

- **Start small.** A few criteria that the team really meets beat a long list that it ignores.
- **Make the criteria checkable.** "Tests pass in the pipeline" is clear; "good quality" isn't.
- **Follow your organisation's standard.** If your organisation has a Definition of Done, your team's definition includes it as a minimum, as the [Scrum Guide](https://scrumguides.org/scrum-guide.html#commitment-definition-of-done) describes.

### Tips for remote working

- It's quite easy to agree on a Definition of Ready and a Definition of Done remotely.
- One person can facilitate and write it down from everyone's input, or everyone can edit it together.
- Use a virtual whiteboard, and techniques such as roman voting or adding a sticky note with your name, to reach consensus. See also the [remote facilitation tips](/blog/facilitation-tips-for-remote-sessions/).

## Links we love

Check out these great links which can help you dive a little deeper into running the Definition of Done practice with your team, customers or stakeholders.

- [The Definition of Done in the Scrum Guide](https://scrumguides.org/scrum-guide.html#commitment-definition-of-done)
- [Scrum Inc 5 minute course](https://www.scruminc.com/definition-of-done/)
- [Walking through the Definition of Done](https://www.scrum.org/resources/blog/walking-through-definition-done)
- [How to create your team's Definition Of Done](https://agilelearninglabs.com/2018/02/how-to-create-your-teams-definition-of-done/)
- [Definition of Ready](/practice/definition-of-ready/)
- [Remote Facilitation Tips](/blog/facilitation-tips-for-remote-sessions/)
