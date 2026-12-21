---
title: 5 Elements Canvas
template: practice.html
lang: en
date: '2020-08-05T09:29:46.723000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Building empathy and collaboration between silos to solve complex problems.
  authors:
  - only-chrisbh
  - milovanderlinden
  contributors:
  - author: only-chrisbh
    date: '2020-08-05'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - validate
  - value
  - insight
  mobiusTag: discovery
  icon: /images/5-elements-canvas-illustration.webp
  jumbotronAlt: Five stakeholder groups around two crossing axes, with pain points and arrows that lead to their causes, a star at the group that owns the problem and sticky notes with ideas
  time: Quick pass = 30 minutes, fully completed and validated = several hours
  difficulty: moderate
  participants:
  - Leads/ owners from each stakeholder grouping as a minimum.
  perspectives: []
---

## Introduction

Some problems are too big for one team. Slow delivery, unhappy users or a platform nobody wants to use rarely have a single cause: they come from the way several groups work, and from the way those groups depend on each other.

The 5 Elements Canvas helps you look at such a problem through the eyes of everyone involved. It places five stakeholder groups around a central challenge and maps the pains each group feels, where those pains come from and who owns the problem in the end. From there, you can find use cases and design experiments that the groups take on together.

<p><a class="practice-download" href="/downloads/5-elements-canvas.pdf" download>Download the canvas for printing <span>PDF · black and white · A3, also fits A4</span></a></p>

## Why?

Teams often try to solve complex problems from inside their own silo. With the best intentions, they improve their own part and find that the problem is still there. Two familiar examples:

<div class="practice-options">
<div>

#### Water-scrum-fall

A development team wants to bring new features to market faster and adopts Agile practices. But the work before and after the team still follows a traditional waterfall process. The team is quicker, but the organisation as a whole is not.

</div>
<div>

#### Build it and they won't come

An operations team wants the same thing and introduces a Kubernetes platform, without asking the software engineers who will use it what they need. The result is usually over-engineered, takes too long to build and lacks the features developers want.

</div>
</div>

**The canvas helps teams that are trying to solve similar problems separately to find their mutual interests and benefits.** Once they see these, they can build empathy and a shared understanding, and work together on a solution that everybody is keen to deliver.

What you get out of it depends on your role and your relationship with the stakeholders. Typical outcomes are:

- **Lower silo walls:** fewer barriers to working together.
- **A broader stakeholder group:** teams introduce you to the people you were missing.
- **More empathy:** a deeper understanding of the problem as others experience it.
- **The right to have the conversation:** you have done your homework, so people are willing to talk.
- **Support to escalate:** stakeholders get help raising their problem with leadership and budget holders.

## In practice

### The canvas

The canvas has two axes. From left to right, it runs from **change** to **stability**: the groups on the left want to move fast and bring something new, while those on the right want to keep things reliable. From top to bottom, it runs from **tactical**, the day-to-day work, to **strategic**, the long view. Each corner holds one stakeholder group, and the fifth sits in the middle.

<div class="practice-elements">
<div class="practice-element">
<img src="/images/5-elements-canvas-dev.webp" alt="" loading="lazy">
<div>

#### Development

<p class="practice-element__position">Change · Tactical</p>

The people who build the product. They feel it first when releases are slow or when they lose touch with the users.

</div>
</div>
<div class="practice-element">
<img src="/images/5-elements-canvas-ops.webp" alt="" loading="lazy">
<div>

#### Operations

<p class="practice-element__position">Stability · Tactical</p>

The people who keep the systems running. They are judged on reliability, so every change is a risk to them.

</div>
</div>
<div class="practice-element">
<img src="/images/5-elements-canvas-prod.webp" alt="" loading="lazy">
<div>

#### Product

<p class="practice-element__position">Change · Strategic</p>

The people who decide what gets built, and why. They need the product to keep up with customers and the market.

</div>
</div>
<div class="practice-element">
<img src="/images/5-elements-canvas-arch.webp" alt="" loading="lazy">
<div>

#### Architecture

<p class="practice-element__position">Stability · Strategic</p>

The people who look after standards and the long-term structure of the systems, so that today's choices still work tomorrow.

</div>
</div>
<div class="practice-element practice-element--centre">
<img src="/images/5-elements-canvas-lead.webp" alt="" loading="lazy">
<div>

#### Leadership

<p class="practice-element__position">In the centre</p>

The people who set direction and budgets. They are connected to every other group, and a problem that spans silos often ends up on their table.

</div>
</div>
</div>

<p><a class="practice-download" href="/downloads/5-elements-canvas.pdf" download>Download the canvas for printing <span>PDF · black and white · A3, also fits A4</span></a></p>

Write the challenge you are exploring at the top of the canvas. Make sure everyone shares the same understanding of it first: a practice such as [Target Outcomes](/practice/target-outcomes/) can help with that.

There is no fixed route around the canvas. Where you start usually depends on your relationships with the different teams and on how much time your stakeholders can give you. You can fill in the first version with the stakeholders or on your own.

### Map the pains

<div class="practice-steps">

1. **Agree on the challenge.** Make sure the group has a shared understanding of the problem you are looking at.
2. **Pick a stakeholder group.** Set a timer for five minutes and focus on one group, for example Operations. Add sticky notes with the pain points you have observed, deduced or assumed for that group with respect to the challenge. [Silent brainstorming](/practice/silent-brainstorming-brainwriting/) works well for this.
3. **Consolidate.** Extend the time if needed, then use [affinity mapping](/practice/affinity-mapping/) to group similar pains.
4. **Draw the causes.** Draw a line from each pain to the group it comes from. Too much technical debt, for example, gets a line from Product, because the product owner decides which work enters a sprint.
5. **Follow the arrows.** Set the timer again and move to the next group, ideally the one the arrows point to. Identify its pains and look at the problem from its perspective.
6. **Repeat.** Continue until you have covered all the groups.
7. **Find the owner.** Decide who cares most about the problem. Engineers certainly feel the pain of technical debt, but it is the product that suffers most when new features slow to a halt and costs go up. Everybody has a part to play, but if one group needs to own the problem and make a business case for it, that would be the product team.

</div>

After these seven steps, you have a strong understanding of the problem, of the causes of the pain and of each group's point of view. And you have a canvas to start a conversation with.

### An example, step by step

Here is how a completed canvas reads, piece by piece. The team behind it explored one problem, written across the top: they were **unable to respond to customer needs and user feedback**. Each red circle is a pain point of the group that feels it. In the panels below, the pains are redrawn per group so they are easy to read. The original canvas also has lines that show where the team thought each pain came from: [see the whole canvas](/images/5-elements-example-full.webp "The completed 5 Elements Canvas for problem 1, unable to respond to customer needs and user feedback, with all pains, the lines between them, the star at Product and the sticky notes with ideas").

<div class="practice-example practice-example--wide">
<img src="/images/5-elements-example-dev.webp" alt="Development, with four pains: low automation and low morale; slow feedback loops and a slow release cycle; no engagement with end users; escalations and a poor perception of dev capability" loading="lazy">
<div>

#### Development: slow, and far from the users

The developers have little automation and low morale. Feedback loops are slow, and so is the release cycle. They have no contact with the people who use what they build, and problems get escalated because others doubt what the team can do.

</div>
</div>
<div class="practice-example practice-example--wide">
<img src="/images/5-elements-example-ops.webp" alt="Operations, with five pains: siloed teams and low trust in development; a heavy release process with many approval steps; low morale; accused of being the bottleneck or straitjacket; too few people to solve the issues" loading="lazy">
<div>

#### Operations: the bottleneck nobody wants to be

Operations has its own version of the story. Teams are siloed and trust in development is low, so every release passes through a heavy process with several approval steps. That makes Operations look like the bottleneck, or a straitjacket, while too few people are available to solve the actual problems. Morale is low here as well.

</div>
</div>
<div class="practice-example practice-example--wide">
<img src="/images/5-elements-example-lead.webp" alt="Leadership, with two pains: risk-averse; too much management time in release boards" loading="lazy">
<div>

#### Leadership: careful, and busy with releases

In the centre, Leadership is risk-averse and spends a lot of management time in release boards. Those release boards are part of the heavy approval process that Operations struggles with.

</div>
</div>
<div class="practice-example practice-example--wide">
<img src="/images/5-elements-example-arch.webp" alt="Architecture, with three pains: accused of restricting developer freedom; architecture standards not implemented; seen as an ivory tower" loading="lazy">
<div>

#### Architecture: the ivory tower

Architecture is accused of restricting developer freedom, while its standards aren't being implemented anyway. The result is that it is seen as an ivory tower: setting rules that nobody follows and that only seem to get in the way.

</div>
</div>
<div class="practice-example practice-example--wide">
<img src="/images/5-elements-example-prod.webp" alt="Product, marked with a star as the owner, with five pains: speed to market; unable to respond to customers; poor product adoption; poor product market fit; poor end-user engagement" loading="lazy">
<div>

#### Product: where the pain ends up

The lines come together at Product. Speed to market is poor, product adoption and end-user engagement are low, the product doesn't fit the market well, and the company can't respond to what its customers need. Because Product feels the effects of all the other pains, it cares most about solving the problem, which is why it has the star as its owner.

</div>
</div>
<div class="practice-example practice-example--wide">
<img src="/images/5-elements-example-ideas.webp" alt="Three sticky notes with ideas: shorten feedback loops and engage end users and develop purpose and passion; adopt DevOps practices to break silos and automate the pipeline and security; select an application and take a slice of value with impact on the business as the pilot" loading="lazy">
<div>

#### From pains to experiments

The yellow sticky notes are the first ideas for experiments. One is to shorten feedback loops and engage end users, giving teams a sense of purpose. Another is to adopt DevOps practices that break down silos and automate the pipeline and security. The third is to pick one application, and take a slice of value with impact on the business as the pilot for the new way of working.

</div>
</div>

### Check it with the stakeholders

The exercise works best when you run it with the stakeholder groups themselves, but that isn't always possible. A great alternative is to fill in the canvas first and then use it to check your understanding with each group. It's fine if it isn't completely right. People see that you have done your homework, and pointing out what is wrong or missing is a much easier way into the conversation than starting from a blank page. In this sense, you have earned the right to have the conversation.

Seeing the whole canvas helps each group understand the others and realise that they can't solve the problem on their own. That can broaden your stakeholder group, as teams introduce you to key people elsewhere, and it gives you a reason to bring the teams together.

### Turn it into experiments

Once the stakeholders have confirmed the canvas, it is a natural springboard for use cases and experiments that get the siloed teams working together. The [Experiment Canvas](/practice/experiment-canvas/) can help you design them.

## Links we love

Check out these great links which can help you dive a little deeper into running the 5 Elements Canvas practice with your team, customers or stakeholders.

- [Starting with a well defined target outcome/ problem statement is essential to this practice.](/practice/target-outcomes/)
- [Empathy mapping can help with the initial collection of pain points](/practice/empathy-mapping/)
- [Get better input to your session](/practice/silent-brainstorming-brainwriting/)
