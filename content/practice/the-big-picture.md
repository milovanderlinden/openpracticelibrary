---
title: The Big Picture
template: practice.html
lang: en
date: '2020-08-02T12:04:58.410000+00:00'
updated: '2026-12-22'
extra:
  subtitle: A simple workshop for getting shared understanding in a complex space
  authors:
  - springdo
  - joishika
  - milovanderlinden
  contributors:
  - author: springdo
    date: '2020-08-02'
  - author: joishika
    date: '2020-08-02'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - foundation
  - delivery
  mobiusTag: discovery
  icon: /images/the-big-picture-illustration.webp
  jumbotronAlt: A drawn big picture of a delivery pipeline, with a local environment of coloured dots on the left, a large orange frame holding a box of gears and two rows of sticky notes with arrows to two environment boxes, and a smiling face at the end
  participants:
  - Development team
  - Product Owner
  - Designers
  area: foundation-technical
  people: 3+
  time: 60 minutes
  perspectives: []
  difficulty: easy
---

## Introduction

The Big Picture is a cheap, simple practice that builds a shared understanding of a part of a system. The team visualises all the steps that a software pipeline goes through to move code from source control, through build and test, into the hands of happy users.

Building it together bridges the gap between the technical people and the business people, and is a great way to explain why continuous delivery matters, and how complex it can be. All you need are sticky notes, tape and a clear wall. If you feel more artistic, you can doodle it too.

## Why?

You may be thinking: "Sounds fluffy. Why should I bother to make one?"

- **Shared understanding.** When the whole team builds the Big Picture together, everyone understands how the pipeline connects code to users.
- **Prototype quickly.** It is cheaper to draw than to implement. Prototype with markers and sticky notes, and move the stages of your pipeline around without opening your laptop.
- **Complexity made simple.** The Big Picture shows non-technical people the parts needed to manage the software life cycle. Build it up one step at a time, to show the complexity in a simple visual flow.
- **Information radiator.** The Big Picture evolves. As the pipeline grows, update the picture. Display it for everyone to see; do not hide it.

## In practice

<div class="practice-example">
<img src="/images/the-big-picture-wall-photo.webp" alt="A big whiteboard wall framed with red and blue tape, showing a delivery pipeline: printed tool logos for the local environment on the left, the build tools along the top, rows of yellow and pink sticky notes for the pipeline steps, drawings of construction cranes, and stacks of blue boxes for the environments on the right" loading="lazy">
<div class="practice-example__body">

### A real Big Picture

This Big Picture fills a whole wall. The local environment sits on the left, the platform is framed in red tape, and the build tooling runs along the top. The pipeline steps for the front end and the back end are sticky notes, and the environments they deploy to are on the right.

</div>
</div>

<div class="practice-example">
<img src="/images/the-big-picture-layout.webp" alt="A drawn layout: a yellow frame with coloured dots on the left, a large orange frame containing a blue segment with four gears and two rows of sticky notes, arrows to a purple and a green segment each holding a box, and a smiling face outside on the right" loading="lazy">
<div class="practice-example__body">

### The parts of the picture

- **The platform:** a big taped frame for your servers or platform, such as a container cluster.
- **Segments:** a section for each project or namespace, such as continuous integration and delivery, development and test.
- **The local environment:** your laptop and the tools the team needs locally.
- **Tooling:** the tools that run the pipeline, each with a one-line description.
- **The pipeline:** its stages and steps, from source control to the environments, and finally to the users.

</div>
</div>

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/the-big-picture-frame.webp" alt="" loading="lazy">
<p class="practice-stage__label">Frame</p>

Tape the platform

</div>
<div class="practice-stage">
<img src="/images/the-big-picture-segments.webp" alt="" loading="lazy">
<p class="practice-stage__label">Segments</p>

Projects and environments

</div>
<div class="practice-stage">
<img src="/images/the-big-picture-local.webp" alt="" loading="lazy">
<p class="practice-stage__label">Local</p>

The developer's laptop

</div>
<div class="practice-stage">
<img src="/images/the-big-picture-tooling.webp" alt="" loading="lazy">
<p class="practice-stage__label">Tooling</p>

What runs the pipeline

</div>
<div class="practice-stage">
<img src="/images/the-big-picture-pipeline.webp" alt="" loading="lazy">
<p class="practice-stage__label">Pipeline</p>

Tell the story

</div>
</div>

<div class="practice-steps">

1. **Frame the platform.** Get sticky notes, painter's tape and a lot of space. Tape a frame for your servers or platform; for example, a big red box can represent a container cluster.
2. **Add the segments.** Divide the frame into segments for each project or namespace, such as continuous integration and delivery, development and test environments. Label them, and make a key with a few sticky notes. Scaffolding with sticky notes is much easier than writing a single line of code.
3. **Add the local environment.** If that is the developer's laptop, draw it outside the frame; otherwise, put it inside. Add the local tools the team needs, as doodles.
4. **Add the tooling.** Draw the tools that run your pipeline into their segment, with a one-line description of each, to help new team members.
5. **Draw the pipeline.** Add the stages and then the steps. The lower-level detail helps the technical team most, but it is also a great chance to share it with designers, product owners and anyone else interested.
6. **Tell the story.** Add the parts to the key, and walk through how code moves from source, through the builds, into each environment and to the users.

</div>

## Media

{{ <youtube id="qXb1naW0zdY" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Big Picture practice with your team, customers or stakeholders.

- [The Big Picture with Haitham Shahin](https://anchor.fm/openpracticelibrary/episodes/The-Big-Picture-w-Haitham-Shahin-ehg7d6), an Open Practice Library podcast episode
- [Cloud Native Interactive Landscape](https://landscape.cncf.io/) by the CNCF, for an overview of tools
- [Continuous Delivery](/practice/continuous-delivery/)
- [Continuous Integration](/practice/continuous-integration/)
