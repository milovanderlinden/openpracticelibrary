---
title: Blameless Postmortem
template: practice.html
lang: en
date: '2022-03-22T11:10:08.413000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Turn incident into an investment in future reliability
  authors:
  - jfilipcz
  - milovanderlinden
  contributors:
  - author: jfilipcz
    date: '2022-03-22'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - learn
  mobiusTag: delivery
  icon: /images/blameless-postmortem-illustration.webp
  jumbotronAlt: A team sits together at a table, looking at an incident timeline that runs from an alert, through investigation and fixes, to a green check mark
  participants: []
---

## Introduction

Something broke. Services were down, people worked hard to fix it, and now everything is running again. What do you do next? A Blameless Postmortem turns the incident into an investment in future reliability.

It is a practice to assess an incident or outage after the fact: its timeline, the conditions in the environment, and all the factors that led to it. It also looks at how the organisation influenced what people did before, during and after the outage. Participants and stakeholders quickly see which factors contributed most to the incident. And it serves a learning purpose: participants gain in-depth experience, and the postmortem summary can be shared with everyone who is interested.

A postmortem can be seen as the evolution of a Root Cause Analysis (RCA), which almost all major IT support organisations do. The big difference is the way it is run. A blameless postmortem doesn't only establish the root cause: it makes sure no harmful judgement is made along the way. It is often less formal, too, so that the actual story comes before the documentation.

> "Our job is not to point fingers at an unlucky engineer that applied a wrong configuration file, our job is to figure out why he picked the wrong one and what we personally and as an organization can do to prevent it in the future."

## Why?

- **Understand what really happened.** Identify the factors that led to the incident, and those that affected its timeline, for better or worse.
- **Improve communication,** within the team and across all teams involved in the incident response. If we can openly talk about failures, we can talk about anything.
- **Make it safe to fail.** Promote a culture in which it is all right to fail, and to learn from it.

## In practice

A successful blameless postmortem is built on two foundations: **information** about the incident, and **psychological safety** for all participants, so they can speak up openly.

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/blameless-postmortem-gather.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Gather</p>

Secure the facts: tickets, reports, and every action taken, with its outcome and a timestamp.

</div>
<div class="practice-stage">
<img src="/images/blameless-postmortem-safety.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Set the stage</p>

Agree that the goal is learning, not blame. Everyone acted with the best intentions.

</div>
<div class="practice-stage">
<img src="/images/blameless-postmortem-timeline.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Walk the timeline</p>

Go through the incident step by step, and discuss each action.

</div>
<div class="practice-stage">
<img src="/images/blameless-postmortem-act.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Act and share</p>

Raise action points, write a short summary, and follow up.

</div>
</div>

### Gather the information

Secure as much information as possible before the meeting: incident tickets, reports and, most importantly, a list of the actions taken to remediate and resolve the incident. Whatever form that track of actions takes, make sure it records what was done, preferably what the outcome was, and when. The order of actions and outcomes is often crucial to see the general picture.

Identify all parties involved in the incident response, and make sure they are all represented. Key business stakeholders may want to join. It is strongly recommended that they don't take part in the postmortem itself, because their presence can stop others from speaking freely. Involve them once senior engineers have drafted and reviewed the postmortem for accuracy.

### Set the stage

Set expectations before the meeting: a postmortem is not about establishing blame, but about what went well and what went wrong. Conclusions should be respectful, and focus only on atomic actions. If people disagree about an action that was taken, explain the subject of the disagreement in detail, and present an alternative approach.

A blameless postmortem assumes that everyone acted with the best intentions, based on the information they had at the time. It acknowledges that things fail and that human beings make mistakes. So it is the organisation's responsibility to account and prepare for failures and mistakes: the express intent of a postmortem is to help the organisation improve.

### Walk through the timeline

Once everyone accepts these rules, the information is secured and all parties are represented, you are ready to run the meeting. Follow the timeline of the incident: how it was identified, which actions were taken, and so on. Think of a role-playing game, with the track of actions as the script. Discuss whether everyone needed for the resolution was involved in time, and anything else that mattered for the response.

Be mindful of each action's context, and of the information available at the moment it was taken. Also use hindsight to choose better paths in the future. Discuss each major action with three questions:

- *What led to the action being taken?*
- *Was the outcome positive or negative?*
- *What could we do differently, knowing the outcome?*

<div class="practice-example practice-example--wide">
<img src="/images/blameless-postmortem-five-whys.webp" alt="Five whys for an incident in which the web shop was down for 40 minutes. Why? The database ran out of disk space. Why? Old log files were never cleaned up. Why? The clean-up job had been switched off during a migration. Why? Nobody noticed, because the job had no monitoring. Why? Our checklist for migrations does not include background jobs. Action: add background jobs and their monitoring to the migration checklist" loading="lazy">
<div>

#### Dig deeper with five whys

To get from what happened to why it could happen, ask [why](/practice/five-whys-5-whys/) several times in a row. Notice where this example ends: not at a person who forgot something, but at a process the organisation can improve.

</div>
</div>

### Act and share

The discussion may reveal small and large issues. When the group agrees that something affected the incident response, positively or negatively, discuss how to remediate it, and raise an action point to track it. Keep an open mind: some things can be solved by technical means, others are about procedures. All of them help to lower the risk of the next incident.

Close the meeting when all participants consider the incident explained and well understood, and the postmortem summary is prepared and accepted by everyone present. The summary for stakeholders and other interested parties should be brief and precise. It focuses on facts, leaves personal factors aside, and aims to help others avoid the same mistakes.

Last but not least, make sure the action points are followed up. Nothing boosts the next postmortem more than knowing the previous one really improved the way the organisation works. A postmortem is also a great source of scripts for another practice: the [Wheel of Misfortune](/practice/wheel-of-misfortune/).

### Tips for the facilitator

- **Lead by example,** and model the behaviour you want others to show.
- **Encourage "I" statements** rather than "you" statements.
- **Stand in their shoes:** look for the reasons why a reasonable, rational and decent person would take that course of action in that situation.
- **Keep things on track.** If the meeting veers into blaming, steer it back, even if that means pausing or ending the meeting.
- **Praise the participants** for following the blameless format.

## Links we love

Check out these great links which can help you dive a little deeper into running the Blameless Postmortem practice with your team, customers or stakeholders.

- [Measuring Psychological Safety](/practice/measuring-psychological-safety/)
- [Debriefing Facilitation Guide](https://extfiles.etsy.com/DebriefingFacilitationGuide.pdf)
- [Wheel-of-Misfortune](/practice/wheel-of-misfortune/)
- [Five Whys](/practice/five-whys-5-whys/)
