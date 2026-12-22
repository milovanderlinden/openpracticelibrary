---
title: Dark Launches
template: practice.html
lang: en
date: '2018-12-18T18:54:44.225000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Letting a small group of interested users test features before others
  authors:
  - valyonchev
  - trncb
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: trncb
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - insight
  mobiusTag: options
  icon: /images/dark-launches-illustration.webp
  jumbotronAlt: A lamp shines a beam of light on three people in colour, who look at an app window with a star, a new feature. Around them, in the shadow, stand grey people
  participants:
  - Product Owner
  - DevOps Team
  area: delivery-measure-and-learn
  people: 2+
  time: 2-10 weeks
  perspectives:
  - product-ownership
  difficulty: moderate
---

## Introduction

A Dark Launch is a [continuous delivery](/practice/continuous-delivery/) practice in which you release a new feature to a small group of your users first, and watch how they use it and what they think of it. Everyone else carries on with the product as it was, unaware of the change.

It helps the team understand the real-life impact of a new feature, including features nobody asked for, which may surprise users. It is one of the last steps in validating whether a new feature fits the product and the market. Rather than launching a feature to all your users at once, you test the waters, and make sure it works as planned before it goes live for everyone.

<div class="practice-example practice-example--wide">
<img src="/images/dark-launches-feature-flag.webp" alt="A new feature, an app window with a star, leads to three switches. The first is on, and leads to a green group of users. The other two are off, and their groups are grey" loading="lazy">
<div>

#### A switch per group

The new feature is in production, but behind a [feature toggle](/practice/feature-toggles/), also called a feature flag. The toggle is on for a small group of users, and off for everyone else. Turning it on for more people, or off again, doesn't need a new release.

<p class="practice-credit">Based on a slide by Justin Baker, 2016</p>

</div>
</div>

## Why?

Dark launches are a feedback loop: the team gets quick feedback from the real-life use of its changes.

- **Safety.** Only a small part of your users is affected, so a mistake does little harm.
- **Real understanding.** The team learns what impact the feature has, and how people actually use it.
- **Surprises.** People often use a feature in ways the team never imagined. That can be good or bad, and either way it's better to find out with a few users than with all of them.
- **A clear decision.** Based on real use, the team decides whether to make the feature widely available, develop it further, or drop it.

<div class="practice-example practice-example--wide">
<img src="/images/dark-launches-decide.webp" alt="An app window with a star leads to a card with a rising line and feedback notes, the watching and listening. Three arrows lead from it to three outcomes: a green tick, a yellow loop and a red cross" loading="lazy">
<div>

#### Launch, learn, decide

After the dark launch, the team watches how people behave and listens to what they say. Then it decides: roll the feature out to everyone (the green tick), develop it further and try again (the yellow loop), or stop it (the red cross). Stopping is a good outcome too: it saves the effort of building and maintaining a feature nobody needs.

</div>
</div>

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/dark-launches-toggle.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Toggle</p>

Ship the feature behind a feature toggle.

</div>
<div class="practice-stage">
<img src="/images/dark-launches-group.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Pick a group</p>

Turn it on for a few interested users.

</div>
<div class="practice-stage">
<img src="/images/dark-launches-watch.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Watch</p>

Measure use, and collect feedback.

</div>
<div class="practice-stage">
<img src="/images/dark-launches-decide-stage.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Decide</p>

Roll out, develop further, or stop.

</div>
</div>

The biggest risk before going live is how your users will react to your application and find their way through it. Before you launch, ask yourself three questions:

1. Can your users find the new feature?
2. Are they aware of the change?
3. Do they even need to know about it?

<div class="practice-steps">

1. **Build the feature behind a toggle.** Deploy it to production switched off.
2. **Choose the group.** Pick a small group of users who are interested, such as beta testers, colleagues or one region, and turn the feature on for them.
3. **Decide what you'll measure.** Agree beforehand which behaviour and feedback will tell you whether the feature works, so you know what to look for.
4. **Watch and listen.** Measure how the group uses the feature, and ask them what they think.
5. **Go live.** When you've answered the questions above and the results are positive, going live should be easy: turn the feature on for everyone, and switch off or remove the old functionality, in the code or in the configuration.
6. **Keep watching.** Monitor how your application and your users behave after going live. You're never 100 percent sure everything works, so keep the old code available, or running, for a few days or weeks in case bugs pop up.
7. **Clean up.** Once the feature is stable, remove the toggle and the old code, so they don't pile up.

</div>

### Related practices

<div class="practice-example practice-example--wide">
<img src="/images/dark-launches-compare.webp" alt="Three cards. Green: an app window with a star, seen by two of four people. Blue: two versions of an app window, each seen by half of the people. Yellow: a canary next to a server, with a thin yellow slice of the server marked" loading="lazy">
<div>

#### Dark launch, A/B test or canary?

All three expose only part of your users to something new, but they answer different questions. In the drawing: green for a dark launch, a new feature for a small group; blue for an A/B test, two versions for two halves; yellow for a canary release, a new version for a thin slice of the traffic.

- [Feature toggles](/practice/feature-toggles/) are the enabling practice that makes Dark Launches possible in existing products.
- [A/B Testing](/practice/split-testing-a-b-testing/) compares two versions of an existing feature, to see which gets the better business outcome. A dark launch is usually a completely new feature, and explores whether it can extend the market.
- A [Canary Release](/practice/canary-release/) focuses on the technical performance of a new version of the product, or of a single feature if it can be isolated in the architecture. A dark launch focuses on how users react to the feature and use it.

</div>
</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Dark Launches practice with your team, customers or stakeholders.

- [Dark Launching: A Way to Test New Features Before Going Live](https://blog.leaseweb.com/2017/11/17/dark-launching/)
- [Dark Launching](https://martinfowler.com/bliki/DarkLaunching.html), by Martin Fowler
- [Feature Toggles](https://martinfowler.com/articles/feature-toggles.html), by Pete Hodgson on martinfowler.com
- [Feature Toggles](/practice/feature-toggles/)
- [Split Testing A B Testing](/practice/split-testing-a-b-testing/)
- [Canary Release](/practice/canary-release/)
- [Blue Green Deployments](/practice/blue-green-deployments/)
- [Continuous Delivery](/practice/continuous-delivery/)
