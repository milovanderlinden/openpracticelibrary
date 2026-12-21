---
title: Bytesize Architecture Sessions
template: practice.html
lang: en
date: '2025-04-23T07:58:03.150000+00:00'
updated: '2026-12-21'
extra:
  subtitle: 'Iteratively collaborate to learn about your systems '
  authors:
  - andrea
  - milovanderlinden
  contributors:
  - author: andrea
    date: '2025-04-23'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/bytesize-architecture-sessions-illustration.webp
  jumbotronAlt: Three people each draw their own diagram of a system, with people, boxes and a database. Arrows bring the three diagrams together into one shared diagram, next to a timer
  people: 2 to 10
  time: 45 to 90 minutes
  difficulty: easy
  participants: []
---

## Introduction

How well does your team really know the system it works on? Bytesize Architecture Sessions are a workshop format that helps teams understand their systems, one small slice at a time.

A session lasts between 45 and 90 minutes and has four well-defined parts: **Goal**, **Alone Together**, **Consensus** and **Summary**. First everyone models the same part of the system on their own, then the team builds one shared model together. After a few sessions, the team's understanding of its systems becomes more homogeneous, the team grows a consistent vocabulary, and ultimately it builds the tools to design the future together.

You can model your systems with different tools. A good place to start is the [C4 model](/practice/c4-architecture/).

## Why?

<div class="practice-options">
<div>

#### Signs that you need it

- **Codebase knowledge.** Planning large work requires a solid understanding of the current systems. Teams can end up with silos of knowledge, and not see the big picture.
- **Technical debt.** The system has grown and accidental complexity has not been addressed. Solving the debt while still shipping features requires some planning.
- **Evolving teams.** It is difficult to keep knowledge cohesive in a team that has changed over time.
- **All of the above,** likely compounded with process problems.

</div>
<div>

#### What teams gain

These improvements have been consistently observed after a series of sessions with different teams. The teams:

- think about their systems;
- develop skills in systems modelling;
- learn to model systems **together**, which improves team dynamics;
- increasingly have a **consistent** understanding of their system;
- see the value of a shared mental model;
- have better tools to model potential solutions;
- learn to actively listen.

</div>
</div>

Bytesize Sessions are especially valuable for new team members and those with less experience, and in teams that don't do [pair programming](/practice/pair-programming/) or have deep silos. The sessions "open up the world". It is hard to overstate how important it is to have an accurate mental model.

## In practice

<div class="practice-example practice-example--wide">
<img src="/images/bytesize-infographic.webp" alt="Infographic: What is the Bytesize Architecture Session format? A team workshop format to help teams build a congruent system view and a ubiquitous language, in order to communicate and share knowledge efficiently. A 45 to 90 minute session with four parts. 1, Session goal: the team agrees on the system, or slice of system, to model. 2, Alone together: each person quietly and separately models the system, then they take turns sharing how the system works while everyone actively listens. 3, Consensus: after hearing each person's story, the team moves towards consensus to create the one diagram to rule them all. 4, Summary: review learnings and designate someone to create a clean architectural diagram. Repeat the session after a week or two to embed continuous learning" loading="lazy">
<div>

#### The format at a glance

Before the first session, prepare the people. Then each session has the same four parts. Repeat it after a week or two, to embed continuous learning.

<p class="practice-credit">Infographic by Andrea Magnorsky, <a href="https://www.roundcrisis.com/">roundcrisis.com</a></p>

</div>
</div>

### Before the session: prepare the people

One of the main objectives is for the team to have a homogeneous understanding of the system it works with. So the right people to attend are all the people with a high level of influence on that system.

Invite those who know what needs to be done, those who build the system, and those who understand the stakeholder requirements best. If you're not sure, start with the people in the [stand-up](/practice/daily-standup/). Sessions work best with up to 10 people: with more people on the guest list, consider splitting into smaller groups.

The recommended modelling tool to start with is [C4](https://c4model.com/). If the team isn't experienced with it, train them before the first session. During a session, the attendees should focus on modelling, not on the modelling tool.

### Running a session

The key to a good session is that everyone knows what to do, so nobody feels lost. At the start, explain the overall format. Then, for each part, explain the specifics.

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/bytesize-architecture-sessions-goal.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Goal · about 5 min</p>

Agree on the system, or the slice of it, to model.

</div>
<div class="practice-stage">
<img src="/images/bytesize-architecture-sessions-alone-together.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Alone Together · 10 min</p>

Everyone models it quietly, then explains their model.

</div>
<div class="practice-stage">
<img src="/images/bytesize-architecture-sessions-consensus.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Consensus · 20 to 30 min</p>

Together, create one diagram from scratch.

</div>
<div class="practice-stage">
<img src="/images/bytesize-architecture-sessions-summary.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Summary · a few min</p>

A mini retro: what did we learn, what's next?

</div>
</div>

#### Goal

This part takes about five minutes, and is about having a *goal* for this particular session. A good first session is to model the system the team actively works on, *as it is right now*. Bear in mind that the attendees will have a handful of minutes or less to model it. If the system is too big, choose a part of it to focus on.

It's good to have a suggestion of what to model before the session starts, but the final goal should be the result of team agreement. Before moving on, check that every attendee understands the goal and how the rest of the session will work.

#### Alone Together

This part takes ten minutes or less. Set a timer for three to five minutes. During this time, everyone works individually and quietly on the same modelling task. When the timer goes off, each person explains their own diagram to the group, while everyone else listens.

This way of working might be unusual, but it is useful:

- The quiet time lets people think on their own, without other people's voices. It strengthens their focus on the part of the system the session is about.
- It leads to higher engagement for the rest of the session.
- It helps participants evaluate their own understanding of the system, and shows where they can learn more.
- Everyone hears how the others in the team think about the system.

#### Consensus

This is the longest part, lasting twenty to thirty minutes. Set a timer, and be strict with it.

**Consensus** is about coming together to create one diagram from scratch, with the combined knowledge of the team. It's normal for things to get a little hectic. Consensus doesn't mean avoiding disagreement: it means the group working together to understand how things work, and to work through the issues.

The work stops when the timer goes off. If the model isn't finished, continue in the next session.

#### Summary

The last few minutes are a mini retrospective about what just happened: review what was achieved and what needs to be done next. Set a timer for one minute, and have everyone write what they learned, and any other feedback, on sticky notes. Designate someone to turn the diagram into a clean architecture diagram.

<div class="practice-example practice-example--wide">
<img src="/images/bytesize-architecture-sessions-timeline.webp" alt="A 60-minute session on a timeline: intro 5 minutes, goal 5 minutes, alone together 10 minutes, consensus 30 minutes, summary 5 minutes and 5 minutes to spare" loading="lazy">
<div>

#### Planning an hour

An example of how a 60-minute session could be divided. Consensus gets the most time, and a few minutes to spare keep the timers strict without rushing the summary.

</div>
</div>

### Do it again!

Repetition is a great way to learn: ideally, run another session in a week or two. Not so often that it overwhelms people, but often enough to keep what was discussed at the top of their minds.

Bytesize Sessions can be used for continuous learning. You can also set long-running goals: for example, use the sessions to create a target architecture, or to enable communication between teams for a complicated piece of work.

## Media

{{ <youtube id="SIIiNLoPDFA" /> }}

{{ <youtube id="guZphWx5Clk" /> }}

{{ <vimeo id="842232215" title="Knowledge sharing is Systems building" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Bytesize Architecture Sessions practice with your team, customers or stakeholders.

- [The home for Bytesize Architecture Sessions](https://bytesizearchitecturesessions.com/)
- [[History] Original post about Bytesize Architecture Sessions](https://www.roundcrisis.com/2021/09/28/bytesize-architecture-sessions/)
- [The C4 model](https://c4model.com/)
- [C4 Architecture](/practice/c4-architecture/)
