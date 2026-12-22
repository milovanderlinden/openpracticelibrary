---
title: Defence in Depth
template: practice.html
lang: en
date: '2022-02-07T02:11:01.053000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Layering security controls through your application
  authors:
  - attacus
  - milovanderlinden
  contributors:
  - author: attacus
    date: '2022-02-07'
  - author: milovanderlinden
    date: '2026-12-21'
  mobiusTag: foundation
  icon: /images/defence-in-depth-illustration.webp
  jumbotronAlt: Five concentric rings around a padlock in the middle. A red arrow, an attack, gets through the outermost ring, but is stopped at the second, marked with a red cross
  participants: []
---

## Introduction

Defence in depth, sometimes called *layered security*, is an approach to securing a system, service or piece of software. Instead of putting all the effort into the outward-facing or user-facing parts, the team builds strong security controls into every layer of the stack and the design.

The aim is to build redundancy into the security controls, so that if one control fails, temporarily or for good, the others still protect the application.

"Defense" is the US English spelling; "defence" is the UK and Australian spelling.

<div class="practice-example practice-example--wide">
<img src="/images/defence-in-depth-layers.webp" alt="Six concentric layers around a padlock. Next to them, an icon for each layer, from outside to inside: a policy document, a building, a network, a server, an application window and a database" loading="lazy">
<div>

#### Layers of controls

Each layer has its own controls, from the policies and awareness of the people around the system, through the building, the network and the servers, to the application and the data at the centre. An attacker who gets through one layer still meets the next.

- **Policies, procedures and awareness:** security training, incident response plans, supplier rules.
- **Physical:** who can enter the building and touch the hardware.
- **Network:** firewalls, security groups, ingress and egress rules.
- **Host:** patching, hardening, least privilege for accounts.
- **Application:** input validation, secure session cookies, a strict CSP.
- **Data:** encryption at rest and in transit, and backups.

</div>
</div>

## Why?

A team practises defence in depth so that the system can still defend itself when the outer layers of control fail.

The team doesn't assume that the outer defences will hold against every kind of attack, or that there is no way past them that it hasn't thought of. As a result, an attacker is much less likely to get far into the system, or to exploit it thoroughly.

<div class="practice-example practice-example--wide">
<img src="/images/defence-in-depth-swiss-cheese.webp" alt="Four slices of Swiss cheese in a row, each with holes in different places. A red attack arrow passes through a hole in the first slice, but is stopped by the second, marked with a red cross" loading="lazy">
<div>

#### Every layer has holes

No control is perfect: each one has weak spots, like the holes in a slice of Swiss cheese. Stack several slices, and the holes rarely line up. An attack that slips through one control is stopped by the next. This picture comes from the [Swiss cheese model](https://en.wikipedia.org/wiki/Swiss_cheese_model) of James Reason, which is used widely in safety and risk management. In the drawing, the slices could be a firewall, authentication, input validation and encryption.

</div>
</div>

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/defence-in-depth-model.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Model the threats</p>

At kickoff, or the start of an iteration.

</div>
<div class="practice-stage">
<img src="/images/defence-in-depth-layer.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Layer the controls</p>

Strong controls on every element of the design.

</div>
<div class="practice-stage">
<img src="/images/defence-in-depth-assume.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Assume breach</p>

What stops someone who is already inside?

</div>
<div class="practice-stage">
<img src="/images/defence-in-depth-test.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Check and test</p>

Make sure the controls work, together.

</div>
</div>

Defence in depth can be practised at any stage of the software development lifecycle. It is most effective when it is first considered during a [threat modelling](/practice/threat-modeling/) exercise at the start of an iteration, or at the project kickoff. The team assesses each element of the design and implements strong security controls for it.

Things to consider include, but are in no way limited to:

- **The [principle of least privilege](https://en.wikipedia.org/wiki/Principle_of_least_privilege).** Every user and account has only the permissions it needs to do its job, and no more.
- **Authentication controls,** such as password policies and multi-factor authentication.
- **Network security controls,** such as firewalls, security groups, and ingress and egress rules.
- **Physical controls:** who can get to critical infrastructure.
- **Insider threats.** Don't assume that the only threats come from attackers outside your organisation.
- **Assume breach.** Assume you have already been breached, and think about which internal controls are in place.

### An example

<div class="practice-example practice-example--wide">
<img src="/images/defence-in-depth-web-app.webp" alt="An attacker on the left. Arrows lead through four cards, each with a green shield: a brick wall for the web application firewall, code brackets for the application, a cookie for the session cookies, and a browser window" loading="lazy">
<div>

#### A web application, layer by layer

A web application built with defence in depth in mind may have a Web Application Firewall (WAF) as the first line of defence against malicious data that users submit. But it doesn't stop there. The session cookies have strong security flags, the application sets a strict [Content Security Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) (CSP), and the application logic never passes strings that users submit directly into program variables. If one control fails, for example when a request slips past the WAF, the next one still protects the application.

</div>
</div>

This takes the whole team that builds the application: together they make sure that every control is implemented correctly, and that the controls work together to stop attempts to break into the application or manipulate it.

### Related practices

[Threat Modeling](/practice/threat-modeling/) helps you find where the layers are needed, and a [Security Checklist](/practice/security-checklist/) helps you check that they are in place.

## Media

{{ <youtube id="1vcCisj6XXw" title="Secure Design Concepts talk by Tanya Janca, which covers defence in depth as well as many other foundational software security concepts" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Defence in Depth practice with your team, customers or stakeholders.

- [The Wikipedia article on Defence in Depth](https://en.wikipedia.org/wiki/Defense_in_depth_(computing))
- [Cloudflare's overview of Defence in Depth](https://www.cloudflare.com/en-au/learning/security/glossary/what-is-defense-in-depth/)
- [Defense in depth](https://csrc.nist.gov/glossary/term/defense_in_depth), in the NIST glossary
- [Threat Modeling](https://owasp.org/www-community/Threat_Modeling), on OWASP
- [OWASP Top Ten](https://owasp.org/www-project-top-ten/)
