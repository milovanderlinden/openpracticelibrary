---
title: Fire Drills
template: practice.html
lang: en
date: '2025-04-12T11:48:49.611000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Increase the confidence of your Team by gamifying Incident Management.
  authors:
  - joriscram
  - zeidh
  - milovanderlinden
  contributors:
  - author: joriscram
    date: '2025-04-12'
  - author: zeidh
    date: '2025-04-12'
  - author: milovanderlinden
    date: '2026-12-22'
  mobiusTag: foundation
  icon: /images/fire-drills-illustration.webp
  jumbotronAlt: A drawn server rack with a flame on top, a ringing alarm bell, and a team of people with two laptops ready to respond
  people: 5+ (2 Persons to facilitate and at least a team of 3+ to experience the Fire Drill.)
  time: 3 days (minimum)
  difficulty: hard
  participants:
  - Game Council
  - Game Moderator
  - Engineering team (the players)
---

## Introduction

Fire Drills are a fun and safe way to practise incident management and incident response. They extend [Chaos Engineering](/practice/chaos-engineering/), a discipline that increases confidence in your systems. Fire Drills focus on the people side of engineering, and aim to increase the confidence of your team.

The journey to cloud native applications changes more than code and deployments. It also changes an organisation's roles and processes. A fire drill is a series of simulated incidents, set up like a quest game, that helps teams adapt and unites the whole business around building and running software in the cloud.

<div class="practice-example">
<img src="/images/fire-drills-loop.webp" alt="A flame in the middle of a dashed circle with orange arrows going clockwise through four white circles: a magnifying glass, a red exclamation mark, a speech bubble and a green tick" loading="lazy">
<div>

#### Detect, identify, communicate, resolve

The fire drill framework is a structured set of patterns for the rulebook, the role-play and the game setup. It immerses teams in simulated incidents in realistic environments, and teaches them to:

- **detect** that something is wrong;
- **identify** what it is;
- **communicate** about it;
- **resolve** it.

Game moderators assess the players' actions, skills and collaboration in technical and non-technical incidents, in a setting where it is professionally and psychologically safe to fail.

</div>
</div>

## Why?

- **Practise for the rare moment that matters.** Fortunately incidents don't happen often, but when they do, a good response is crucial.
- **Find the gaps.** A drill shows where communication breaks down and which metrics and alerts are missing.
- **Build collaboration.** The team learns to work together on reliability problems, before a real incident forces it to.
- **Prepare for change.** Run a fire drill when the product architecture changes a lot, or when the team structure changes.
- **Safe to fail.** Mistakes during a drill are lessons, not outages.

## In practice

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/fire-drills-replica.webp" alt="" loading="lazy">
<p class="practice-stage__label">Replica</p>

Set up a copy of production where incidents can be triggered safely.

</div>
<div class="practice-stage">
<img src="/images/fire-drills-scenarios.webp" alt="" loading="lazy">
<p class="practice-stage__label">Scenarios</p>

The moderator prepares the incident scenarios, agreed with the council.

</div>
<div class="practice-stage">
<img src="/images/fire-drills-schedule.webp" alt="" loading="lazy">
<p class="practice-stage__label">Schedule</p>

Plan the game days: about one day per player.

</div>
<div class="practice-stage">
<img src="/images/fire-drills-game.webp" alt="" loading="lazy">
<p class="practice-stage__label">Game days</p>

Trigger incidents at moments during the day, and let the team respond.

</div>
<div class="practice-stage">
<img src="/images/fire-drills-learn.webp" alt="" loading="lazy">
<p class="practice-stage__label">Learn</p>

Discuss each incident afterwards, and share the post-mortems.

</div>
</div>

The fire drill itself, which we call a game day, is simply the game moderator triggering incidents on a replica of production. The engineering team has to detect, identify, communicate and resolve each one. That is the basic loop of a fire drill. If the moderator knows the team well, that's really all you need to get started.

The team reports each phase of the loop in a shared channel on a chat platform such as Slack or Teams. That is also where the team escalates, talks to vendors, submits bug reports and shares post-mortems.

A fire drill can take parts of a day or whole days. The idea is that players experience an incident as realistically as possible. So schedule the fire drills over a few days, and let the scenarios start at unexpected moments during the day. A good guideline is one day per player.

### Roles

<div class="practice-example practice-example--wide">
<img src="/images/fire-drills-roles.webp" alt="Three cards. The first shows a group of people with a green seal: the game council. The second shows one person with a die and a small flame: the game moderator. The third shows a team with a laptop: the players" loading="lazy">
<div>

#### Game council, game moderator and players

- **The game council** has a small role. It is an independent party that makes sure the scenarios match what the product owner wants.
- **The game moderator** is a cloud expert with the skill and creativity to design and run scenarios. Teaching skills help too, to handle the discussion afterwards and the communication with the players.
- **The players** are the engineering team that responds to the incidents.

One person is enough for the council and for the moderator, but two of each is better.

</div>
</div>

<div class="practice-example practice-example--wide">
<img src="/images/OPL-firedrills-template.webp" alt="A screenshot of the Fire Drills Moderator Template on GitHub: a project board listing scenarios grouped into managed outages, managed degradations and self-managed outages, such as a DNS outage, a corrupted database and disaster recovery" loading="lazy">
<div>

#### The moderator template

The [Fire Drills Moderator Template](https://github.com/orgs/Ortec-Finance/projects/17) on GitHub helps the moderator plan scenarios, grouped by the level of service you aim for: managed outages, managed degradations and self-managed outages. Start from the [fire drill template repository](https://github.com/Ortec-Finance/fire-drill-template).

</div>
</div>

Fire Drills work well with the [Wheel of Misfortune](/practice/wheel-of-misfortune/), where a team talks through a past incident, and with [Blameless Postmortems](/practice/blameless-postmortem/) to learn from each drill.

## Links we love

Check out these great links which can help you dive a little deeper into running the Fire Drills practice with your team, customers or stakeholders.

- [Fire Drill Template Repository](https://github.com/Ortec-Finance/fire-drill-template)
- [Fire Drills Moderator Template (planning)](https://github.com/orgs/Ortec-Finance/projects/17)
- [Wheel of Misfortune](/practice/wheel-of-misfortune/)
- [Chaos Engineering](/practice/chaos-engineering/)
- [Blameless Postmortem](/practice/blameless-postmortem/)
