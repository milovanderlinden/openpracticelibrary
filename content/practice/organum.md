---
title: The Organum
template: practice.html
lang: en
date: '2023-08-10T06:21:03.759000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Structuring project knowledge to save time and reduce cognitive overload.
  authors:
  - berhauz
  - milovanderlinden
  contributors:
  - author: berhauz
    date: '2023-08-10'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  - foundation
  mobiusTag: foundation
  icon: /images/organum-illustration.webp
  jumbotronAlt: A mind map with a house in a yellow circle at the centre, branching to four circles with books, a box, a gear and a group of people, each with small green leaves
  people: 1+
  time: Ongoing
  difficulty: easy
  participants:
  - Team
---

## Introduction

To share knowledge efficiently, you need to structure it. Well-documented code is only one part. Tasks, plans, reports and presentations are familiar too, but a project holds much more: early sketches, specifications, deployment tips, training materials, test samples, operating procedures, the project organisation, meeting notes, models, development techniques, and so on.

How do you organise all that knowledge, for example in a wiki, so that it helps developers without frustrating managers who cannot find what they need, or the other way round? How can so many people with such different needs all be served at the same time?

Hyperlinked wiki pages help, because they offer several paths to the same information, and tags and keywords speed up searching. But a wiki is still a hierarchy of pages, and that hierarchy is often used to navigate. So which structure works best? The Organum is an answer: a simple, repeatable structure for all the knowledge about a project.

## Why?

- **Save time.** Spend less time organising and structuring the information about a project.
- **A sustainable structure.** Start with a structure that lasts, and that can hold new kinds of information as the project grows.
- **Find things.** Stop wondering where a team or a colleague stored the information you are looking for.
- **A common template.** Use the same clean, repeatable structure for every project.
- **Less overload.** Find information faster when you join a project, or when a rich and complex project causes [cognitive overload](/practice/cognitive-loadometer/) and you keep having to refresh your knowledge.

## In practice

The Organum comes from the [Praxeme](https://en.wikipedia.org/wiki/Praxeme) method, whose Enterprise System Topology organises all information about a project, from design to delivery. The simplified [Organum](https://www.praxeme.org/thesaurus/organum/?lang=en) on this page is enough for most IT projects. Use it as inspiration when you add pages to your project's wiki.

<div class="practice-example">
<img src="/images/organum-categories.webp" alt="A mind map with a house at the centre and four branches: books, a box, a gear and a group of people" loading="lazy">
<div class="practice-example__body">

### The home page and four sections

At the root, the project's home page gives a short summary, a who's who contact list, milestones and progress, a sketch or architecture diagram, and quick links: recent activity, frequently asked questions, route maps for different roles, and abbreviations.

Below it, the knowledge is organised in four sections: the repository, the products, operations and the organisation.

</div>
</div>

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/organum-repository.webp" alt="" loading="lazy">
<p class="practice-stage__label">Repository</p>

What you bring along

</div>
<div class="practice-stage">
<img src="/images/organum-products.webp" alt="" loading="lazy">
<p class="practice-stage__label">Products</p>

The what

</div>
<div class="practice-stage">
<img src="/images/organum-operations.webp" alt="" loading="lazy">
<p class="practice-stage__label">Operations</p>

The how

</div>
<div class="practice-stage">
<img src="/images/organum-organisation.webp" alt="" loading="lazy">
<p class="practice-stage__label">Organisation</p>

Who, why and when

</div>
</div>

- **Repository.** All external source material, mostly as annotated links: the client's specifications, initial statement or contract, third-party products and libraries used, documents, test data samples, standards, regulations, methods, tips, market data, technologies and patterns. This is the knowledge you bring along before you start, from inside or outside the organisation.
- **Products.** Everything the project produces, from the vision and strategy to links to the code: sketches, models, API design notes and links to the API specifications, coding practices, naming rules and available tools. This is the current "what": up-to-date descriptions and specifications.
- **Operations.** Everything needed to configure, build, test, deploy and run the applications: the environments, and manuals and tutorials for administrators, developers, testers, operators and end users. This is the current "how": up-to-date procedures and processes.
- **Organisation.** Who does what, and why and when: the project organisation and management, decisions, meeting notes, the quality plan, risks and mitigations, plans and timeline, resources and budget, and all presentations to the team, stakeholders and clients.

There will be many links between the sections, and to external platforms and sources.

<div class="practice-example">
<img src="/images/organum-mind-map.webp" alt="A detailed mind map of the simplified Organum, with the project home page at the centre and four branches, Repository, Products, Operations and Organisation, each with many green leaf nodes for the kinds of information they hold, and notes explaining each branch" loading="lazy">
<div class="practice-example__body">

### The full mind map

The complete simplified Organum, with all the kinds of information each section holds. Use it as a checklist when you set up your project's wiki.

</div>
</div>

### Tips

- **Save time.** The first purpose of a knowledge base is to find the right information as fast as possible.
- **No empty pages.** Avoid pages that only group child pages. There is always something useful to say at every level, with guidance and links.
- **Tag everything.** Tag wiki pages with keywords, and offer a tag cloud.
- **Trust the history.** A wiki keeps the full history of every page and attachment. Do not maintain lists of versions and changes, except for truly chronological content such as meeting notes, major releases and key decisions.
- **Link, link, link.** The page hierarchy is only how the information is stored. Links let people navigate in every direction, not just from the top down.
- **Link instead of copying.** A link to information is as useful as the information itself, so avoid duplicates.
- **Make the wiki the entry point.** Some project information lives better in specialised tools, for source control and code documentation, project management, bug tracking, modelling and API management. Do not duplicate it there, but link to it generously, so that the wiki becomes the entry point to everything about the project.

## Links we love

- [Organum](https://www.praxeme.org/thesaurus/organum/?lang=en) in the Praxeme thesaurus
- [Praxeme](https://en.wikipedia.org/wiki/Praxeme) on Wikipedia
- [Cognitive Loadometer](/practice/cognitive-loadometer/)
- [Docs As Code](/practice/docs-as-code/)
