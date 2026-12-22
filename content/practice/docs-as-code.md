---
title: Docs As Code
template: practice.html
lang: en
date: '2021-07-22T02:07:51.398000+00:00'
updated: '2026-12-22'
extra:
  subtitle: Have the whole team deliver current, useful, documentation using the minimum of effort.
  authors:
  - alecthegeek
  - milovanderlinden
  contributors:
  - author: alecthegeek
    date: '2021-07-22'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  mobiusTag: delivery
  icon: /images/docs-as-code-illustration.webp
  jumbotronAlt: A text document and a code file side by side, both on the same line of commits. The commits go through a build gear and come out as a published web page with a green tick
  people: 1+
  difficulty: easy
  participants: []
---

## Introduction

Docs As Code, also known as Docs Like Code, is a popular approach to delivering documentation for software projects. You write and deliver documentation with the same tools and process the team already uses for code. Three themes come back again and again:

1. An [agile](https://en.wikipedia.org/wiki/Agile_software_development) approach to creating content.
2. The whole team is responsible for the content, not only the technical writers.
3. A culture of adapting and improving both the content and the process over time.

<div class="practice-example practice-example--wide">
<img src="/images/docs-as-code-flow.webp" alt="On the left, a text document on a line of commits in source control. An arrow leads to a terminal and a build gear, with a person and a magnifying glass below it for review. A second arrow leads to a published web page, read by two people" loading="lazy">
<div>

#### From source to site

The documentation is plain text, stored in source control next to the source code. Changes are checked as part of the regular code review. A CI/CD pipeline rebuilds the documentation and publishes it as HTML, so it's hosted and accessible in a browser, for example on GitHub Pages or Netlify.

</div>
</div>

## Why?

- **Faster, better documentation.** More voices work together on it, so valuable documentation arrives sooner and in better shape.
- **No bottleneck.** Documentation doesn't hold up the release; it moves along with the change it describes.
- **Writers do more valuable work.** Technical writers can spend their time on information architecture and the customer experience, rather than on chasing changes.
- **No special tools.** There's no need for proprietary technical writing and publishing tools.

<div class="practice-example practice-example--wide">
<img src="/images/docs-as-code-team.webp" alt="Three people: one with a laptop, one in red with a document, one with a magnifying glass. Arrows from all three lead to one shared document with a green tick" loading="lazy">
<div>

#### The whole team writes

Developers, testers and technical writers all contribute to the same documents, in the same repository, through the same reviews. Whoever changes the software updates the documentation in the same change.

</div>
</div>

## In practice

Use developer tools and developer processes to create and deliver the content.

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/docs-as-code-markup.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Plain text</p>

Lightweight markup next to the code.

</div>
<div class="practice-stage">
<img src="/images/docs-as-code-version.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Version control</p>

Tickets, reviews and merges.

</div>
<div class="practice-stage">
<img src="/images/docs-as-code-generate.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Generate</p>

Diagrams and text from tools.

</div>
<div class="practice-stage">
<img src="/images/docs-as-code-test.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Test</p>

Check text and specs automatically.

</div>
<div class="practice-stage">
<img src="/images/docs-as-code-publish.webp" alt="" loading="lazy">
<p class="practice-stage__label">5 · Publish</p>

Build and deliver the site.

</div>
</div>

<div class="practice-steps">

1. **Write in plain text.** Use text files with embedded, lightweight markup, such as [Markdown](https://en.wikipedia.org/wiki/Markdown), [reStructuredText](https://en.wikipedia.org/wiki/ReStructuredText) or [AsciiDoc](https://en.wikipedia.org/wiki/AsciiDoc).
2. **Use developer workflows.**
   - Version control, with tools such as [Git](https://en.wikipedia.org/wiki/Git).
   - Change control driven by bug and feature request tickets.
   - Content reviews and merges, just like a [code review](/practice/code-review/).
3. **Generate content by machine.**
   - Create diagrams from text with tools like [Mermaid](https://mermaid.js.org) or [PlantUML](https://plantuml.com).
   - Add generated text by running command-line programs when a document is published, for example to insert the current software version.
   - Use text processing tools to extract text from other files, for example fragments of released source code.
4. **Test and verify automatically.**
   - Use [Vale](https://vale.sh) to check your writing against machine-readable style guides.
   - Use [Spectral](https://stoplight.io/open-source/spectral) or [Redocly](https://redocly.com/docs/cli/commands/lint/) to validate your OpenAPI specification files.
5. **Deliver continuously.** This step is optional. Build the documentation with a static site generator, such as [Sphinx](https://www.sphinx-doc.org/) or [Hugo](https://gohugo.io/), and publish it with [continuous delivery](/practice/continuous-delivery/).

</div>

Docs As Code fits well with [Architectural Decision Records](/practice/architectural-decision-records-adr/), which are often kept as Markdown files in the same repository, and with a [Definition of Done](/practice/definition-of-done/) that includes "documentation updated".

<p class="practice-credit">The drawings on this page are new. The original page used the Docs Like Code logo by Anne Gentle (MIT license) and a diagram by Doctave.</p>

## Links we love

Check out these great links which can help you dive a little deeper into running the Docs As Code practice with your team, customers or stakeholders.

- [Docs Like Code](https://www.docslikecode.com/), the website for the book by Anne Gentle
- [Docs as Code](https://www.writethedocs.org/guide/docs-as-code/) on Write the Docs
- [Continuous Integration](/practice/continuous-integration/) and [Continuous Delivery](/practice/continuous-delivery/)
- [Code Review](/practice/code-review/)
