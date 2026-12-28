---
title: Architectural Decision Records (ADR)
template: practice.html
lang: en
date: '2021-04-06T18:59:59.091000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Open & Transparent Decision History
  authors:
  - infosec812
  - milovanderlinden
  contributors:
  - author: infosec812
    date: '2021-04-06'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - culture
  mobiusTag: foundation
  icon: /images/architectural-decision-records-illustration.webp
  jumbotronAlt: A board with a timeline of decision records, each with the colour of its status, such as accepted, superseded or proposed. The superseded record is struck through, with an arrow to the record that replaced it. Next to it a signpost, where the green sign with a tick is chosen over the grey one
  people: 2+
  difficulty: easy
  participants:
  - The Team
  - Stakeholders
  - Product Owners
---

## Introduction

Six months after a decision, someone asks: *why did we do it this way?* Often nobody remembers, or the people who decided have moved on. An Architectural Decision Record (ADR) answers that question. It is a short document that records one decision: the context, the options you considered, what you chose, and why.

An [architectural decision](https://en.wikipedia.org/wiki/Architectural_decision) is a software design choice that addresses an architecturally significant requirement, functional or non-functional. For instance:

- a technology choice, such as Java or JavaScript;
- a choice of tools, such as IntelliJ or Eclipse IDE;
- a choice between libraries, such as [SLF4J](https://www.slf4j.org/) or [java.util.logging](https://docs.oracle.com/javase/8/docs/api/java/util/logging/package-summary.html);
- a decision on features, such as infinite or limited undo.

Don't take the term "architecture" too seriously. As the examples show, any decision that somehow affects the architecture is an architectural decision.

## Why?

- **A quick reference.** Anyone can understand what was decided in the past, and why.
- **Shared thinking.** Your reasoning and methods are open to stakeholders, not only to the people in the room.
- **Open and transparent communication,** inside and outside the team.

It should be as easy as possible to write decisions down, and to keep them under version control.

## In practice

### What does an ADR look like?

There are several templates, but most ADRs answer the same questions: *what is the context and the problem? Which options did we consider? Which one did we choose, and why?* Here's an example in Markdown, recording the decision to use Markdown Architectural Decision Records:

```markdown
# Use Markdown Architectural Decision Records

## Context and Problem Statement

We want to record architectural decisions made in this project.
Which format and structure should these records follow?

## Considered Options

* [MADR](https://adr.github.io/madr/) 2.1.2 – The Markdown Architectural Decision Records
* [Michael Nygard's template](http://thinkrelevance.com/blog/2011/11/15/documenting-architecture-decisions) – The first incarnation of the term "ADR"
* [Sustainable Architectural Decisions](https://www.infoq.com/articles/sustainable-architectural-design-decisions) – The Y-Statements
* Other templates listed at <https://github.com/joelparkerhenderson/architecture_decision_record>
* Formless – No conventions for file format and structure

## Decision Outcome

Chosen option: "MADR 2.1.2", because

* Implicit assumptions should be made explicit.
  Design documentation is important to enable people understanding the decisions later on.
  See also [A rational design process: How and why to fake it](https://doi.org/10.1109/TSE.1986.6312940).
* The MADR format is lean and fits our development style.
* The MADR structure is comprehensible and facilitates usage & maintenance.
* The MADR project is vivid.
* Version 2.1.2 is the latest one available when starting to document ADRs.
```

### Choose a template

Look at the available templates, and choose one that fits your team. You can also adapt a template to a format that works for your team and organisation.

{% <options> %}
{% <option> %}
#### MADR

[Markdown Architectural Decision Records](https://adr.github.io/madr/): a lean template in Markdown, with sections for the context, considered options, the outcome, and the pros and cons of each option.
{% </option> %}
{% <option> %}
#### Michael Nygard's template

The first incarnation of the term "ADR": title, status, context, decision and consequences. Short and simple.
{% </option> %}
{% <option> %}
#### Y-statements

[Sustainable Architectural Decisions](https://www.infoq.com/articles/sustainable-architectural-design-decisions) captures a decision in one structured sentence: *in the context of …, facing …, we decided for … and neglected …, to achieve …, accepting that …*
{% </option> %}
{% <option> %}
#### More templates

The [architecture decision record collection](https://github.com/joelparkerhenderson/architecture_decision_record) lists many other templates and examples.
{% </option> %}
{% </options> %}

### Keep a decision log

{% <steps> %}
1. **Store the records with the code.** For example in a `docs/decisions` folder in the repository, so they are versioned and reviewed like everything else.
2. **One decision per file.** Number the files, so the order of decisions stays clear: `0001-use-markdown-adrs.md`, `0002-…`.
3. **Write it when you decide.** The context is fresh, and the people who know it are still around.
4. **Review it together.** Propose a new record in a pull request, and accept it once the team agrees.
5. **Don't rewrite history.** When a decision changes, write a new record that supersedes the old one, and link the two.
{% </steps> %}

{% <example img="/images/architectural-decision-records-lifecycle.webp" alt="The life of a decision record: proposed, written down and open for review; then accepted, agreed and in force, the text no longer changes; then either deprecated, no longer relevant, or superseded, replaced by a newer decision such as ADR-0007" wide={true}> %}
#### The life of a decision record

A record starts as *proposed*, and becomes *accepted* when the team agrees. After that, its text doesn't change. When the decision no longer applies, it is marked *deprecated*. When a new decision replaces it, it is marked *superseded*, with a link to the new record. Together, the records tell the full story of how the architecture evolved.
{% </example> %}

## Links we love

Check out these great links which can help you dive a little deeper into running the Architectural Decision Records (ADR) practice with your team, customers or stakeholders.

- [Markdown Architectural Decision Records](https://adr.github.io/madr/)
- [Sustainable Architectural Decisions](https://www.infoq.com/articles/sustainable-architectural-design-decisions)
- [Other templates](https://github.com/joelparkerhenderson/architecture_decision_record)
