---
title: Service Level Indicators
template: practice.html
lang: en
date: '2021-04-14T21:07:30.597000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Quantify the quality of your service
  authors:
  - ckavili
  - milovanderlinden
  contributors:
  - author: ckavili
    date: '2021-04-14'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  - measure
  mobiusTag: foundation
  icon: /images/service-level-indicators-illustration.webp
  jumbotronAlt: A drawn dashboard chart with a green line that stays above a dashed red threshold except for one dip, next to a gauge that is mostly green; below, a person sends a request to a service, measured at a green point close to the user
  people: 3+
  time: 1 to 2 hours for a first session, then 1 to 2 weeks of observing
  difficulty: moderate
  participants:
  - Product owner
  - Business owner
  - Development or platform team
---

## Introduction

Service Level Indicators (SLIs) are meaningful measurements of your service, from your users' point of view. They measure what users care about, such as availability, latency or response time.

## Why?

- **Better decisions:** Site Reliability Engineering (SRE) uses three related practices: SLIs, service level objectives (SLOs) and error budgets. Together, they help teams make informed decisions and prioritize work based on data. SLOs and error budgets give an objective way to balance reliability against new features.
- **The foundation:** SLIs are the most important part, because good decisions need meaningful measurements.
- **Focus:** platforms keep getting more complex, with more components and more data. A few well-chosen SLIs keep everyone focused on what matters to users.

## In practice

Run a session with the product owner, the business owner and the team to decide which measurements to use as SLIs.

<div class="practice-stages practice-stages--three">
<div class="practice-stage">
<img src="/images/service-level-indicators-journey.webp" alt="" loading="lazy">
<p class="practice-stage__label">User journeys</p>

What does "good" mean to users?

</div>
<div class="practice-stage">
<img src="/images/service-level-indicators-components.webp" alt="" loading="lazy">
<p class="practice-stage__label">Components</p>

Which parts does each journey use?

</div>
<div class="practice-stage">
<img src="/images/service-level-indicators-define.webp" alt="" loading="lazy">
<p class="practice-stage__label">Define SLIs</p>

Measured over time.

</div>
<div class="practice-stage">
<img src="/images/service-level-indicators-data.webp" alt="" loading="lazy">
<p class="practice-stage__label">Data points</p>

As close to the user as possible.

</div>
<div class="practice-stage">
<img src="/images/service-level-indicators-baseline.webp" alt="" loading="lazy">
<p class="practice-stage__label">Baseline</p>

Start measuring early.

</div>
<div class="practice-stage">
<img src="/images/service-level-indicators-iterate.webp" alt="" loading="lazy">
<p class="practice-stage__label">Observe and iterate</p>

Compare with user happiness.

</div>
</div>

<div class="practice-steps">

1. **Define what "good" means to your users.** Start with the critical user journeys. Ask: "How do users interact with the service?" and "What do they hope to achieve with it?"
2. **Map the system components.** For each journey, define the system boundaries and the interactions between systems. Which parts of your infrastructure does the journey touch? These are the components that offer capabilities to users.
3. **Define SLIs for each component.** Choose one or more SLIs per component, and find where you can measure them. They must reflect what users see as "good". Measure over a period, such as an hourly window, rather than at one moment, so you can compare past, current and future performance: for example, "errors per day" or "average latency per hour".
4. **Choose the data points.** Decide how, where and with which telemetry or metrics you will measure, and plan the implementation. Measure as close to the user as you can, so the data reflects their experience.
5. **Create a baseline.** Start measuring as soon as possible, even if it's tempting to fix a few things first so the numbers look "better". A baseline lets you make informed decisions and see progress.
6. **Observe and iterate.** Watch your SLIs for a while, for example one or two weeks. Check how they relate to how happy users are, and refine them.

</div>

<div class="practice-example practice-example--wide">
<img src="/images/service-level-indicators-example.webp" alt="A drawn user journey: a person, then three screens joined by arrows: a login screen with a lock, a page with a form, and a page with a green button; below, two charts: one with a green line above a dashed threshold for successful requests, and one with a blue line below a threshold with one spike, next to a stopwatch, for response time" loading="lazy">
<div class="practice-example__body">

### An example: a platform team

A platform team chose their first SLIs. They listed the most important things their users want to do:

- create sandbox environments on the platform;
- easily onboard new applications;
- know how their applications are doing;
- be notified when an issue affects their applications or users;
- debug live issues, and access logs and metrics when there's a problem;
- scale applications automatically under load.

They picked one journey: **easily onboard new applications**, using the self-service portal. The user logs in with their company account, goes to the onboarding page, and fills in a form with the application details.

For users, "good" in this journey means that the portal is always available, logs them in when they give the right credentials, and responds fast enough. The components involved are the browser that shows the portal, the portal running on the platform, the authentication service that checks the user's credentials, and the platform services that start the onboarding.

The team defined two SLIs:

- the percentage of successful requests (requests that don't return a server error, a 5xx status code);
- the share of requests that the portal answers within 5 seconds.

They measured as close to the user as possible, and built a dashboard that shows the quality of their service.

</div>
</div>

## Links we love

Check out these great links which can help you dive a little deeper into running the Service Level Indicators practice with your team, customers or stakeholders.

- [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/), with a section on indicators, in Google's Site Reliability Engineering book
- [Best practices for setting SLOs and SLIs for modern, complex systems](https://newrelic.com/blog/observability/best-practices-for-setting-slos-and-slis-for-modern-complex-systems) on the New Relic blog
- [Picking good SLIs](https://github.com/operate-first/sre/blob/main/picking_good_slis.md) by Operate First
- [Observability](/practice/observability/)
