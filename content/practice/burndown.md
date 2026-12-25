---
title: Burndown
template: practice.html
lang: en
date: '2018-04-07T22:33:55+00:00'
updated: '2026-12-21'
extra:
  subtitle: Visualisation of work left to do within a specified time period
  authors:
  - tdbeattie
  - mtakane
  - milovanderlinden
  contributors:
  - author: tdbeattie
    date: '2018-04-07'
  - author: mtakane
    date: '2018-04-07'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - culture
  mobiusTag: foundation
  icon: /images/burndown-illustration.webp
  jumbotronAlt: A canvas with a sprint burndown chart. An orange line of the work left follows the dashed target line down to zero, where a green flag marks the end of the sprint. Next to the chart are two sticky notes and a pencil
  difficulty: moderate
  participants:
  - Facilitator (such as a ScrumMaster)
  - The full team who are responsible for delivering the work visualised on the chart.
  area: foundation-culture-and-collaboration
  people: 2+
  time: 5-10 minutes
---

## Introduction

How much work is left, and will we make it in time? A burndown chart answers both questions at a glance. It is a visualisation of the work left to do within a specified time period. The remaining work, or backlog, is on the vertical axis, and time runs along the horizontal axis.

Every day, the team marks how much work is left. The line "burns down" towards zero. Next to it, a straight target line shows where the team would be if the work went down at an even pace.

Teams often use burndown charts to track progress within fixed time periods, such as a Sprint Burndown chart. They can also show progress over longer periods and towards milestones, such as a Release Burndown chart.

## Why?

- **See where you stand.** The chart gives real data about the team's pace, every day, without a status meeting.
- **Spot trouble early.** Comparing the actual line with the target line shows whether the current pace will get the team to its committed goal, while there is still time to act.
- **Start the right conversation.** A flat line or a line that goes up is a question for the team: are we blocked, did the work grow, did we underestimate it?
- **Radiate information.** On the wall, the chart keeps the team and interested stakeholders informed, without anyone having to ask.

## In practice

{% <stages> %}
{% <stage img="/images/burndown-axes.webp" label="1 · Draw the axes"> %}
Time along the bottom, the work to do up the side.
{% </stage> %}
{% <stage img="/images/burndown-target.webp" label="2 · Draw the target line"> %}
From all the work at the start to zero at the end.
{% </stage> %}
{% <stage img="/images/burndown-track.webp" label="3 · Burn it down"> %}
Every day, mark how much work is left.
{% </stage> %}
{% <stage img="/images/burndown-discuss.webp" label="4 · Talk about it"> %}
What is the chart telling the team?
{% </stage> %}
{% </stages> %}

### Step by step

{% <steps> %}
1. **Draw the axes.** Draw a horizontal and a vertical line on the flip chart.
2. **Mark the time.** Mark the horizontal axis with the time measurement. For a Sprint Burndown, this is likely to be each day in the Sprint.
3. **Mark the work.** Mark the vertical axis with the work being measured. This may be the number of tasks, the number of stories or features, the number of story points, or the estimated time.
4. **Draw the target line.** Draw a diagonal line from the maximum work units at the start to zero at the last time measurement. This line represents the target, or aspirational, trend.
5. **Burn down the work.** As work is completed, draw a line in a different colour that shows, for each point in time, how much work is remaining.
6. **Talk about it.** Revisit the chart regularly, for example at the [daily stand-up](/practice/daily-standup/), and discuss with the team and interested stakeholders what information it is radiating.
{% </steps> %}

{% <example img="/images/burndown-example.webp" alt="A Sprint 2 task burndown chart with 31 tasks, from Wednesday to Tuesday. The actual line stays just above the dashed target line, drops steeply between Thursday and Friday, and ends on Tuesday with 3 tasks left, where the target line reaches zero" wide={true}> %}
#### A sprint, burned down

This team started its second sprint with 31 tasks. On Thursday they fell behind, then caught up with a big drop on Friday. For most of the sprint the actual line stayed close to the target line, but at the end of Tuesday 3 tasks were left. That is a good topic for the [retrospective](/practice/retrospectives/): what slowed down the last days, and what can the team do about it?
{% </example> %}

{% <example img="/images/burndown.webp" alt="Photo of a Sprint Two task burndown drawn by hand on gridded flip chart paper, with a black target line and a red actual line"> %}
#### A burndown on a flip chart

An example of a burndown chart drawn by hand on gridded flip chart paper, with a black target line and a red line for the actual work. Open the photo to see it full size.
{% </example> %}

### Reading the chart

The shape of the line tells a story. These are four shapes you will often see, and the questions they raise.

{% <stages> %}
{% <stage img="/images/burndown-shape-on-track.webp" label="On track"> %}
The actual line follows the target line to zero. Keep going.
{% </stage> %}
{% <stage img="/images/burndown-shape-late.webp" label="Slow start"> %}
Little is finished early on. Is work started but not done? Are the tasks too big?
{% </stage> %}
{% <stage img="/images/burndown-shape-scope.webp" label="Work added"> %}
The line goes up: work was added. Was that agreed, and what can come out instead?
{% </stage> %}
{% <stage img="/images/burndown-shape-flat.webp" label="Stuck"> %}
The line stays flat for days. Is the team blocked, or is nobody updating the chart?
{% </stage> %}
{% </stages> %}

### Things to consider

- **A burndown hides added work.** When work is added and finished on the same day, the line doesn't move. If the scope changes often, a [Burnup Chart](/practice/burnup-chart/) shows the finished work and the total work as two separate lines.
- **Count what you can finish.** Tasks or stories that are either done or not done make a more honest line than hours that are "almost done".
- **Keep it up to date, and visible.** A chart on the wall that the team updates every day says more than a perfect chart in a tool that nobody opens.

### Facilitation materials needed

- A large piece of flip chart paper, ideally with gridded lines
- Flip chart pens, in at least two colours
- A long ruler

## Media

{{ <youtube id="HV76WzqpSI0" title="Jeff Sutherland's background to the Burndown Chart" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Burndown practice with your team, customers or stakeholders.

- [JIRA Burndown Charts](https://www.atlassian.com/agile/tutorials/burndown-charts)
- [Burnup Chart](/practice/burnup-chart/)
- [Realtime Retrospective](/practice/realtime-retrospective/)
- [Visualisation of Work](/practice/visualisation-of-work/)
