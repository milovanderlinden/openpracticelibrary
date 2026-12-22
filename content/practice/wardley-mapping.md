---
title: Wardley Mapping
template: practice.html
lang: en
date: '2022-07-14T09:48:17.086000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Make strategic decisions by visualising how a value chain evolves.
  authors:
  - karstengresch
  - milovanderlinden
  contributors:
  - author: karstengresch
    date: '2022-07-14'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - value
  - insight
  - learn
  mobiusTag: discovery
  icon: /images/wardley-mapping-illustration.webp
  jumbotronAlt: A drawn Wardley map - a user at the top connected by lines to circles below, placed across four coloured vertical bands, with a dashed red arrow showing one circle moving to the right
  people: 1+
  time: 1 to 4 hours for a first map
  difficulty: moderate
  participants:
  - Product owners
  - Architects
  - Business leaders
  - The team
---

## Introduction

Wardley Mapping is a set of practices that Simon Wardley invented in 2005.

He was inspired by Sun Tzu's [The Art of War](https://en.wikipedia.org/wiki/The_Art_of_War) and the way armies have long used maps of the terrain. Without knowing the landscape, where your own forces are and where your opponent is, it makes no sense to start a battle. Wardley applied the same idea to business: you need "situational awareness" before you start or run a business.

A Wardley map shows a value chain, from the users and their needs at the top to the capabilities that meet them below, and places each part on an axis of evolution: from new and uncertain to standard and commodity.

## Why?

Wardley Mapping helps you see the strategic landscape you are in. With that picture, decisions and collaboration are based on knowledge and awareness instead of guesses.

A map gives clear insight into what needs to be done to deliver the value you want. It shows what you don't know yet, and helps you prioritise. It also helps you decide what to build yourself, what to buy as a product, and what to use as a commodity or utility.

Wardley maps fit well with domain-driven design practices, as [this presentation by Susanne Kaiser](https://www.kaiser-consulting.net/conferences/slides/serverlessdays-virtual-2020.pdf) shows. A facilitator can also draw one on the spot to add a strategic dimension to a discussion about a value chain.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/wardley-mapping-users.webp" alt="" loading="lazy">
<p class="practice-stage__label">Users</p>

Who does the business serve?

</div>
<div class="practice-stage">
<img src="/images/wardley-mapping-needs.webp" alt="" loading="lazy">
<p class="practice-stage__label">Needs</p>

What do those users need?

</div>
<div class="practice-stage">
<img src="/images/wardley-mapping-capabilities.webp" alt="" loading="lazy">
<p class="practice-stage__label">Capabilities</p>

What is needed to meet those needs?

</div>
<div class="practice-stage">
<img src="/images/wardley-mapping-evolution.webp" alt="" loading="lazy">
<p class="practice-stage__label">Evolution</p>

How evolved is each capability?

</div>
</div>

<div class="practice-steps">

1. **Identify the users.** Who does the business serve?
2. **Identify their needs.** What needs must be met? Think of these as the top-level product offerings.
3. **Identify the capabilities.** What capabilities are needed to meet those needs, and what do they depend on in turn?
4. **Determine the evolution.** For each capability, decide which stage of evolution it is in: genesis, custom built, product or commodity. If that is hard to decide, break the capability down into smaller ones.
5. **Draw the map.** Put the users at the top, with the needs and capabilities below them, connected by their dependencies. Place each capability in its stage of evolution, from left to right.

</div>

<div class="practice-example">
<img src="/images/wardley-mapping-map.webp" alt="A drawn Wardley map: a vertical axis for the value chain and a horizontal axis for evolution, divided into four coloured bands by dashed lines. A user at the top is connected by lines to circles for needs and capabilities, placed across the bands. A dashed red arrow shows one capability moving to the right" loading="lazy">
<div class="practice-example__body">

### Reading the map

The vertical axis is the value chain. Things near the top are visible to the user; things near the bottom are further away from them.

The horizontal axis is evolution. From left to right, the four bands are genesis, custom built, product (and rental) and commodity (and utility).

Over time, everything moves to the right. An arrow on the map shows how you expect a capability to evolve, which helps you anticipate change and choose where to invest.

</div>
</div>

### Videos

{{ <youtube id="-jCFVhnf2HE" /> }}

{{ <youtube id="9jvMiq4CZJ0" /> }}

{{ <youtube id="ya9UPuZ3-1c" /> }}

{{ <youtube id="nhkAnsLixBw" /> }}

Wardley Mapping is licensed by courtesy of Simon Wardley under a [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode) licence.

Related practices are [Value Stream Mapping](/practice/vsm-and-mbpm/), [Domain Storytelling](/practice/domain-storytelling/) and [System Context Mapping](/practice/system-context-mapping/).

## Links we love

- [Wardley Maps](https://github.com/andrewharmellaw/wardley-maps-book/releases), the book by Simon Wardley
- [Simon Wardley's blog](https://blog.gardeviance.org/)
- [A list of resources about Wardley Maps](https://list.wardleymaps.com/)
- [Learn Wardley Mapping](https://www.youtube.com/c/HiredThought/featured), YouTube channel by Ben Mosior
- [Online Wardley Maps](https://onlinewardleymaps.com/), a tool to draw maps as text
- [Wardley maps on a whiteboard canvas](https://miro.com/blog/wardley-maps-whiteboard-canvas/) on the Miro blog
- [Zalando: a Wardley map about how they play the game](https://joapen.com/blog/2021/09/16/zalando-a-wardley-map-about-how-they-play-the-game/) on the joapen blog
