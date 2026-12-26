---
title: User Story Mapping & Value Slicing
template: practice.html
lang: en
date: '2017-04-20T05:00:00+00:00'
updated: '2026-12-22'
extra:
  subtitle: Create lightweight release plans by slicing value out of collections of features
  authors:
  - mtakane
  - rdebeasi
  - milovanderlinden
  contributors:
  - author: mtakane
    date: '2017-04-20'
  - author: rdebeasi
    date: '2017-04-20'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - insight
  - options
  mobiusTag: options
  icon: /images/user-story-mapping-illustration.webp
  jumbotronAlt: "A story map on a board: an arrow along the top, a row of magenta activity sticky notes, columns of blue story sticky notes below them, and three dashed slice lines in green, yellow and grey, each slice with a rocket in its colour on the left"
  people: 4+
  time: About 4 hours, in sessions of about 90 minutes
  difficulty: easy
  participants:
  - Facilitator
  - Product Owner
  - User experience design
  - Analysts
  - Developers
  - Testers
  area: discovery-loop-outcomes
  perspectives: []
---

## Introduction

User Story Mapping is an evolution of the traditional agile backlog, made popular by Jeff Patton in 2008. It is an effective way to create lightweight release plans that drive standard agile delivery. At the end of a story mapping session you have:

- a backlog of scope items, as stories or simple feature titles, that the team believes it can deliver in the planning window, which means some items are placed out of scope
- the backlog sliced into about three iterations, as the outline of a plan
- enough detail in the first iteration to start the work

## Why?

- **Estimation people can live with.** Nobody likes estimating, but it is often needed. Many teams find story mapping much more tolerable than planning poker or t-shirt sizing.
- **A natural order.** Much work has a natural progression from beginning to middle to end. A flat backlog loses this; a story map keeps it, and plans more than one iteration at a time.
- **The big picture.** Backlog items are shown in the context of the whole business process, so the team does not lose sight of the big picture, a common pitfall in Scrum.

## In practice

{% <example img="/images/user-story-mapping-slices.webp" alt="A story map on a board: an arrow along the top, a row of magenta activity sticky notes, columns of blue story sticky notes below, and three dashed slice lines in green, yellow and grey. The stories above the green line are highlighted as the first slice"> %}
### The map and the slices

The backbone along the top holds the user's activities, from left to right in the order they happen. Below each activity, the stories that support it are stacked from most to least important. Horizontal lines slice the map into releases: each slice cuts across all the activities, so every release delivers a thin, working version of the whole journey.
{% </example> %}

{% <stages> %}
{% <stage img="/images/user-story-mapping-backbone.webp" label="Backbone"> %}
The user's activities
{% </stage> %}
{% <stage img="/images/user-story-mapping-stories.webp" label="Stories"> %}
Stack by importance
{% </stage> %}
{% <stage img="/images/user-story-mapping-slice.webp" label="Slice"> %}
Draw the release lines
{% </stage> %}
{% <stage img="/images/user-story-mapping-plan.webp" label="Plan"> %}
Detail the first slice
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Build the backbone.** Map the user's journey as a row of activities, from left to right, on wide sticky notes. An [Event Storming](/practice/event-storming/) session or an impact map is a good source.
2. **Add the stories.** Under each activity, add the stories or features that support it, on small sticky notes. Stack them vertically, with the most important at the top.
3. **Slice the value.** Draw horizontal lines across the map to form about three releases. Move stories up or down until each slice delivers value on its own, across the whole journey. Stories below the last line are out of scope for now.
4. **Size the slices.** Check with the team whether each slice fits in its planning window, and adjust.
5. **Detail the first slice.** Add enough detail to the stories in the first slice for the team to start the work.
{% </steps> %}

### What you need

- A roll of drawing paper for the wall: sticky notes tend to fall off walls otherwise.
- Wide sticky notes in 3 colours, and small square sticky notes in 2 colours.
- Markers, and tape or string for the slice lines.

Plan about 4 hours, not including breaks. Run it in sessions of about 90 minutes, on different days if needed. User Story Mapping usually happens in the Options part of the Mobius loop.

## Media

{{ <youtube id="So_nQ7zdyQs" title="Why user story mapping?" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the User Story Mapping & Value Slicing practice with your team, customers or stakeholders.

- [The new user story backlog is a map](http://jpattonassociates.com/the-new-backlog/) by Jeff Patton
- [User story mapping materials](http://jpattonassociates.com/user-story-mapping/) by Jeff Patton
- [PI Planning](http://www.scaledagileframework.com/pi-planning/) in SAFe
- [Site mapping](https://web.archive.org/web/20231029110251/https://methods.18f.gov/decide/site-mapping/) by 18F (archived copy)
- [How to apply a design thinking process from scratch](https://medium.com/digital-experience-design/how-to-apply-a-design-thinking-hcd-ux-or-any-creative-process-from-scratch-b8786efbf812), on the Double Diamond model
- [Backlog Refinement](/practice/backlog-refinement/)
- [Remote facilitation tips](/blog/facilitation-tips-for-remote-sessions/)
