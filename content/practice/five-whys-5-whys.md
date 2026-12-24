---
title: Five Whys (5 Whys)
template: practice.html
lang: en
date: '2023-09-12T13:15:03.044000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Get past the symptoms of a problem to the root cause
  authors:
  - tenfourty
  - milovanderlinden
  contributors:
  - author: tenfourty
    date: '2023-09-12'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/five-whys-5-whys-illustration.webp
  jumbotronAlt: A drawn plant with one green and one grey, wilting leaf above the ground. Below ground, its root runs down past four blue question marks to an orange target at the bottom
  people: 1+
  difficulty: easy
  participants:
  - People who know the problem
  - Facilitator
---

## Introduction

The Five Whys is a way to find out what really causes a problem. You keep asking "why?" until you reach the real reason. [Taiichi Ohno](https://en.wikipedia.org/wiki/Taiichi_Ohno) developed it at Toyota, as part of the Toyota Production System.

What you see first is usually a symptom. Each "why?" takes you one step further down the chain of cause and effect, until you reach a cause you can actually fix.

### An example: the car won't start

{% <stages count={5}> %}
{% <stage img="/images/five-whys-5-whys-car.webp" label="Why won't it start?"> %}
The battery is dead.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-battery.webp" label="Why is it dead?"> %}
The alternator isn't working.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-alternator.webp" label="Why not?"> %}
The alternator belt broke.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-belt.webp" label="Why did it break?"> %}
The belt was old and worn out.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-maintenance.webp" label="Why was it worn?"> %}
The car wasn't maintained as recommended. This is the root cause.
{% </stage> %}
{% </stages> %}

You can ask "why?" five times, or more, until you find the real reason. Don't guess: follow the chain of cause and effect to the root. In this example, the fifth "why?" shows a process, or a habit, that needs to change.

## Why?

- **Fix causes, not symptoms.** Replacing the battery gets the car going today, but it will fail again. Fixing the maintenance stops it from happening again.
- **Fast and simple.** You need no special tools or training. A team can do it in minutes.
- **Deeper understanding.** Asking "why?" several times uncovers the factors at play, and often surprises people.
- **A culture of improvement.** Using the Five Whys regularly builds a habit of solving problems at the root, as part of continuous improvement.

{% <example img="/images/five-whys-5-whys-process.webp" alt="Two cards. On the left, a person struck through with a red line. On the right, a gear inside a green dashed circle, with an orange magnifying glass"> %}
#### Look at the process, not at people

The Five Whys is about finding a process that doesn't work well, or that doesn't exist at all. Sometimes people say the problem is a lack of time, money or resources. You often can't control those, so ask why the process failed instead. And don't stop at "someone made a mistake": ask why the process allowed that mistake. See also [Blameless Postmortem](/practice/blameless-postmortem/).
{% </example> %}

## In practice

{% <steps> %}
1. **Get a team together.** Invite people who know the problem, and someone to keep the group on track.
2. **Describe the problem.** Look at the problem and write it down where everyone can see it.
3. **Ask "why?" the first time.** Why does the problem happen? Use facts, not guesses.
4. **Keep asking "why?".** For each answer, ask "why?" again, based on the last answer, about four more times, until you reach a cause you can act on.
5. **Act on the root cause.** Agree what to change, and check later whether the problem has gone.
{% </steps> %}

{% <example img="/images/five-whys-5-whys-hardware.webp" alt="Five white circles in a row, joined by orange arrows, with a blue question mark above each of the last four: a drill, a brick wall with a hole, a cable, a globe, and a wifi symbol with a red cross. An orange target sits under the wifi symbol" wide={true}> %}
#### Why go to the hardware store?

The questions can also run the other way, to find the real need behind a request, as in [KatteKrab's example](https://www.kattekrab.net/five-whys). Someone wants to go to the hardware store. Why? To buy a drill. Why? To make a hole. Why? To run a cable through the wall. Why? To connect to the internet. Why? Because the wifi is bad. The real problem is the wifi, and there may be a better solution than a drill.
{% </example> %}

### Tips

- One problem can have more than one cause. If an answer branches, follow each branch separately.
- Five is a rule of thumb, not a rule. Stop when you reach a cause you can fix, whether that takes three whys or seven.
- Write every answer down, so the whole chain stays visible.

## Links we love

Check out these great links which can help you dive a little deeper into running the Five Whys (5 Whys) practice with your team, customers or stakeholders.

- [Wikipedia: Five whys](https://en.wikipedia.org/wiki/Five_whys)
- [KatteKrab: Why go to a hardware store? The Five Whys](https://www.kattekrab.net/five-whys)
- [Blameless Postmortem](/practice/blameless-postmortem/)
- [Abstraction Ladder](/practice/abstraction-ladder/)
