---
title: Threat Modeling
template: practice.html
lang: en
date: '2021-05-07T16:24:03.235000+00:00'
updated: '2026-12-22'
extra:
  subtitle: A practice to learn What Could Go Wrong and What Are We Going To Do About It
  authors:
  - dawud
  - judyobrienie
  - milovanderlinden
  contributors:
  - author: dawud
    date: '2021-05-07'
  - author: judyobrienie
    date: '2021-05-07'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - value
  - discovery
  - validate
  mobiusTag: discovery
  icon: /images/threat-modeling-illustration.webp
  jumbotronAlt: A data flow diagram with a person in a box, two circles with gears and two data stores, connected by arrows, with dashed red trust boundaries and yellow warning triangles where the data crosses them
  people: 3+
  time: 1 to 3 hours per feature or component
  difficulty: moderate
  participants:
  - Developers
  - Architects
  - Security specialists
  - Product Owner
---

## Introduction

Formally, threat modeling is a process to identify potential threats, rate how severe they are, and discuss possible mitigations. Less formally, you are threat modeling whenever you think about how the system you are building could be broken, and what your team can do to prevent it.

Threat modeling is a process, not a tool. Tools can make it more efficient, for example by visualising the system or tracking changes over time, but they cannot replace people reasoning about how other people would attack a system.

It works best when several perspectives come together: developers, architects, operations engineers, designers and users, along with security specialists. The conversation can be as simple as walking through how the system is used, how it is supposed to work, and how it really works. The security specialists ask questions about the security controls, and very often everyone leaves with a better understanding of the risks.

## Why?

- **More secure systems.** Threat modeling done early lays the foundation for a secure design, so fewer vulnerabilities are found later, and the team can focus on delivering features with confidence.
- **Lower cost.** Design flaws found during design are far cheaper to fix than flaws found near release, and much cheaper than flaws found by attackers after release.
- **Finds what other methods miss.** Code reviews and tests may not reveal design issues, such as missing input validation or encryption. Threat modeling looks at how components relate and how data flows between them, and exposes weak points.
- **Better decisions.** The team documents the known threats, and makes rational choices about how to deal with them.
- **Focus.** It helps to target testing and code review, to find gaps in compliance and security standards, and to see which components attackers are most likely to target.

## In practice

<div class="practice-example">
<img src="/images/threat-modeling-data-flow.webp" alt="A data flow diagram: a person in a box, two circles with gears for processes, and two data stores drawn as a database between two lines, connected by arrows, with dashed red trust boundaries around the person and the data stores" loading="lazy">
<div class="practice-example__body">

### Draw the data flow

A common, design-centred approach starts with a data flow diagram of the system. It focuses on the places where data crosses a trust boundary, between trusted and untrusted parts of the system. That is where threats are most likely.

</div>
</div>

<div class="practice-example">
<img src="/images/threat-modeling-elements.webp" alt="Four circles, each holding one element of a data flow diagram: a box with a person, a circle with a gear, two lines around a database, and a dashed red rectangle" loading="lazy">
<div class="practice-example__body">

### The elements

- **External entity:** a person or system outside the application that interacts with it, such as a user's browser.
- **Process:** a part of the system that handles data, or acts on it.
- **Data store:** a place where data is stored, such as a database or a message queue.
- **Data flow:** an arrow that shows data moving between the elements.
- **Trust boundary:** a dashed line where the privilege level changes as data flows through the system.

</div>
</div>

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/threat-modeling-working.webp" alt="" loading="lazy">
<p class="practice-stage__label">What are we working on?</p>

Model the system

</div>
<div class="practice-stage">
<img src="/images/threat-modeling-wrong.webp" alt="" loading="lazy">
<p class="practice-stage__label">What can go wrong?</p>

Find the threats

</div>
<div class="practice-stage">
<img src="/images/threat-modeling-do.webp" alt="" loading="lazy">
<p class="practice-stage__label">What will we do about it?</p>

Mitigate

</div>
<div class="practice-stage">
<img src="/images/threat-modeling-review.webp" alt="" loading="lazy">
<p class="practice-stage__label">Did we do a good job?</p>

Review

</div>
</div>

<div class="practice-steps">

1. **What are we working on?** Understand the system architecture, down to the level of single components. Draw a data flow diagram with the external entities, processes, data stores, data flows and trust boundaries.
2. **What can go wrong?** Brainstorm threats as a group, especially where data crosses a trust boundary. Think about threats that are unique to this service, compare the design and configuration with industry standards, and think like an attacker trying to reach a goal. Card games such as the Security Cards or Elevation of Privilege help.
3. **What are we going to do about it?** Rate the threats, and propose realistic mitigations before release. Add them to the backlog.
4. **Did we do a good job?** Review the model and the mitigations, and feed the results into the rest of the security work, such as penetration testing and code review.

</div>

### One threat model or many?

For a small service, one threat model may be enough. For bigger systems, split the work by feature, component or team. Smaller threat models:

- fit agile delivery better, and make progress easier to track
- tend to be more detailed, and find more issues
- can be reused by other features that use the same components
- lead to mitigations at several levels, which makes the whole system more resilient
- stop one unmitigated critical threat from blocking the launch of the whole system, only of one feature
- make the team treat components built by other teams as external systems, which also brings communication gaps between teams to light

## Links we love

Check out these great links which can help you dive a little deeper into running the Threat Modeling practice with your team, customers or stakeholders.

- [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/)
- [Threat Modeling: Designing for Security](https://www.goodreads.com/book/show/18379732-threat-modeling) by Adam Shostack
- [Application Threat Modeling](https://owasp.org/www-community/Application_Threat_Modeling) by OWASP
- [Threat Model Cookbook](https://github.com/OWASP/threat-model-cookbook) by OWASP
- [The Security Cards](http://securitycards.cs.washington.edu/), a security threat brainstorming toolkit
- [Elevation of Privilege](https://agilestationery.com/pages/elevation-of-privilege-eop-threat-modeling-card-game), a threat modeling card game
- [Security checklist](/practice/security-checklist/)
