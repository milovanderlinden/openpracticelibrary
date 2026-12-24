---
title: Event Storming
template: practice.html
lang: en
date: '2017-04-20T05:00:00+00:00'
updated: '2026-12-22'
extra:
  subtitle: A rapid, interactive approach to business process discovery and design that yields high quality models
  authors:
  - mtakane
  - tdbeattie
  - sudhakarau1
  - sandraarps
  - adamclark
  - milovanderlinden
  contributors:
  - author: mtakane
    date: '2017-04-20'
  - author: tdbeattie
    date: '2017-04-20'
  - author: sudhakarau1
    date: '2017-04-20'
  - author: sandraarps
    date: '2017-04-20'
  - author: adamclark
    date: '2017-04-20'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - value
  mobiusTag: discovery
  icon: /images/event-storming-illustration.webp
  jumbotronAlt: A drawn paper wall with a row of orange sticky notes along a dashed timeline. Above them blue, purple, green and small yellow notes, and a pink diamond. Below, two large yellow notes, each inside a dashed boundary
  participants:
  - Facilitator
  - Product Owner
  - User Experience Design
  - Analysts
  - Developers
  - Testers
  - Security
  - Operations / Infrastructure
  area: discovery-loop-outcomes
  people: 5+
  time: ~6 Hours not including breaks
  perspectives:
  - domain-driven-design
  - facilitation-tips-for-remote-sessions
  difficulty: hard
---

## Introduction

Event Storming is a fast, interactive way to discover and design business processes together. Alberto Brandolini [introduced it in a blog post in 2013](http://ziobrando.blogspot.com/2013/11/introducing-event-storming.html). People from the business and from IT stand together at a long wall and map out, with sticky notes, everything that happens in a process, as events on a timeline.

At the end of an event storm you have:

- A shared understanding of the business process you are building, including:
  - which steps are in scope and which are out of scope;
  - the users involved in the process;
  - a first list of the screens for the process;
  - a first list of [aggregates](https://martinfowler.com/bliki/DDD_Aggregate.html): groups of objects that belong together and change together.
- A physical model on the wall, which you can then transfer to a digital format.

{% <example img="/images/event-storming-key.webp" alt="Eight sticky notes, each with a white symbol: an orange note with a lightning bolt, a blue note with an exclamation mark, a small yellow note with a person, a wide yellow note with a box, a purple note with a gear, a green note with a screen, a wide pink note with a plug, and a magenta note turned on its corner with a question mark" wide={true}> %}
#### The colours

Each kind of sticky note has its own colour:

- **Events** (orange): something that happened that the business cares about, written in the past tense, such as "ticket bought".
- **Commands** (blue): an action or decision that causes an event, such as "buy ticket".
- **Actors** (small yellow): the person who gives the command.
- **Aggregates** (large yellow): the thing that receives the command and produces the event.
- **Policies** (purple): rules that react to an event with a new command: "whenever this happens, do that".
- **Read models** (green): the information someone needs to make a decision.
- **External systems** (large pink): services outside your own system, such as a payment provider.
- **Hot spots** (magenta, turned on the corner): questions, pain points, assumptions and disagreements.
{% </example> %}

{% <example img="/images/eventstorm-key.webp" alt="A photo of four hand-made posters on a wall that explain the key of an event storm: questions, commands, actors, events, external systems and read models, each with sticky notes in its colour"> %}
#### Put the key on the wall

Hang a key next to the wall, like these hand-made posters, so everyone can see what each colour means while they work.
{% </example> %}

## Why?

- **It is fast, and fun.** It is much faster than traditional process modelling, and you'll be surprised how much you get done in a short time.
- **It builds a shared language.** Business and IT describe the process in the same words.
- **It sets the scope.** It shows clearly where the boundaries of the process and the solution lie.
- **It is iterative.** Facilitators can add detail session by session without overwhelming people, choose who joins each session, and give people breaks. An event storm is tiring.
- **It asks the important questions early.** Questions about the customer journey come up at the start of the ideas, not during the build.
- **It shows the big picture.** Technical details are placed in the context of the business process.
- **It kick-starts [Domain Driven Design](/blog/domain-driven-design/).** The aggregates and boundaries you find are a good starting point for the design of the system.

## In practice

{% <stages count={5}> %}
{% <stage img="/images/event-storming-explore.webp" label="Explore"> %}
Everyone writes the events they know on orange notes and puts them on the wall.
{% </stage> %}
{% <stage img="/images/event-storming-timeline.webp" label="Timeline"> %}
Put the events in order and remove duplicates. Start with the happy path.
{% </stage> %}
{% <stage img="/images/event-storming-hotspots.webp" label="Hot spots"> %}
Mark questions, problems and disagreements with a hot spot.
{% </stage> %}
{% <stage img="/images/event-storming-commands.webp" label="Commands and actors"> %}
Add who does what to cause each event, and the data they need.
{% </stage> %}
{% <stage img="/images/event-storming-aggregates.webp" label="Aggregates"> %}
Group what belongs together, and draw the boundaries.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Map the business process.** The business team maps out the business process from the user's point of view. Start with the "happy scenario", where the user reaches their goal. For example: a student buys movie tickets online.
2. **Name the data.** The business team also names the data needed for the process to succeed, such as the movie name, the session time and the student discount.
3. **Bring in IT.** Once the business process is clear, the IT team joins in and adds events, data and user interfaces. This builds a shared understanding of what is needed.
4. **Find the services.** The architect groups objects that belong together, to find the services to build.
{% </steps> %}

{% <example img="/images/eventstorm.webp" alt="A photo of a long black wall, covered from end to end with hundreds of orange, yellow, blue, pink and white sticky notes in rows, with chalk lines between groups. A man stands at the right end of the wall" wide={true}> %}
#### A real event storm

A finished event storm can cover a whole wall. The orange events run in a line from left to right, with commands, actors, data and hot spots around them, and chalk lines around the groups that belong together.
{% </example> %}

### What you need

{% <example img="/images/event-storming-materials.webp" alt="A roll of paper being unrolled, two wide sticky notes in orange and blue, four small square sticky notes in yellow, purple, green and magenta, and three markers"> %}
#### Materials

- A roll of drawing paper for the wall. Sticky notes tend to fall off walls otherwise.
- Wide sticky notes (for example 10 × 15 cm) in 2 colours.
- Small square sticky notes (for example 7.5 × 7.5 cm) in 4 colours.
- Permanent markers for the sticky notes.
- Whiteboard markers for a whiteboard roll, or charcoal pencils for drawing paper, to add lines, arrows and notes.
{% </example> %}

### Running it remotely

{% <example img="/images/event-storming-remote.webp" alt="A laptop showing an online board with orange, blue, yellow and green sticky notes, and two small video tiles of participants"> %}
#### Tips for remote sessions

- You still need the right people from different areas, but keep the group small: too many people makes it hard for everyone to contribute.
- An event storm takes time. Plan several remote sessions, with breaks in each, and tell participants in advance.
- If people are new to Event Storming, share this page and examples of finished event storms beforehand, or hold a short introduction session first.
- Prepare the online board with the key, the space for the event storm and a picture of a finished one, so people can see what they are working towards.
- If you know enough about the scenario, prepare a spine of events beforehand. Explain that it is only a starting point and that anything can change.
- Ask people to switch their cameras on where possible. It keeps them engaged and makes conversation easier.
- Ask open questions, and leave silences so people speak up.
- Make an extra effort to involve everyone: remote participants easily drift into watching only.
- Ideally everyone works on the board. If the technique and the tool are both new, let the facilitators move the notes at first.
- Walk through the event storm, forwards and backwards, more often than you would in a room.
- For a large event storm, split into groups that each work on a part, and come together regularly to share progress and swap areas.
{% </example> %}

Want to run it remotely? Here is a [Mural template](https://app.mural.co/template/5cf73c69-1709-4c8f-b2d4-d9dcc7142694/f1708695-c17b-4f38-a301-fcb25da81afa) to jump-start your session. For more help, see the [remote facilitation tips](/blog/facilitation-tips-for-remote-sessions/).

## Media

Listen to the [Open Practice Podcast episode on Event Storming with Patrick Carney](https://open.spotify.com/episode/4inkxmYnAYMOmzt0Vs9ydn).

{{ <youtube id="N8fxzeZh4Kc" title="Product development with enterprise DevOps teams" /> }}

{{ <youtube id="m6h_ppEDPrU" title="Accelerate application development with Event Storming and Open Innovation Labs" /> }}

{{ <youtube id="1i6QYvYhlYQ" title="Alberto Brandolini - 50,000 Orange Stickies Later" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Event Storming practice with your team, customers or stakeholders.

- [Alberto Brandolini: Introducing Event Storming](http://ziobrando.blogspot.com/2013/11/introducing-event-storming.html)
- [EventStorming.com: training and deeper knowledge](https://www.eventstorming.com/)
- [Martin Fowler: DDD Aggregate](https://martinfowler.com/bliki/DDD_Aggregate.html)
- [Vaughn Vernon: Domain-Driven Design Distilled (chapter 7)](https://www.amazon.com/Domain-Driven-Design-Distilled-Vaughn-Vernon/dp/0134434420)
- [Open Practice Podcast: Event Storming with Patrick Carney](https://open.spotify.com/episode/4inkxmYnAYMOmzt0Vs9ydn)
- [Sandra Arps: Using the Event Storming practice at Heritage Bank](https://www.linkedin.com/pulse/using-event-storming-practice-heritage-bank-sandra-arps/)
- [A Facilitator's Recipe for Event Storming](https://medium.com/@springdo/a-facilitators-recipe-for-event-storming-941dcb38db0d)
- [Design Kit: Journey Map](https://www.designkit.org/methods/journey-map.html)
- [18F: Site mapping (archived)](https://web.archive.org/web/20231029110251/https://methods.18f.gov/decide/site-mapping/)
- [18F: Wireframing (archived)](https://web.archive.org/web/20231029120621/https://methods.18f.gov/make/wireframing/)
- [Event Modeling](/practice/event-modeling/)
- [Domain Storytelling](/practice/domain-storytelling/)
- [Remote facilitation tips](/blog/facilitation-tips-for-remote-sessions/)
