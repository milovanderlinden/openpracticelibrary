---
title: Docs As Code
template: practice.html
lang: en
date: '2021-07-22T02:07:51.398000+00:00'
extra:
  subtitle: Have the whole team deliver current, useful, documentation using the minimum of effort.
  authors:
  - alecthegeek
  tags:
  - methods
  mobiusTag: delivery
  icon: /images/treat-docs-like-code.webp
  people: 1+
  difficulty: easy
  participants: []
---

## What Is

Docs As Code (also known as “Docs Like Code”) is a popular approach to delivering documentation for software projects.

There are three common themes that you can expect to see.

<ol>
<li>Adopt an “<a href="https://en.wikipedia.org/wiki/Agile_software_development">agile</a>” approach to content creation</li>
<li>The whole team is responsible for content, not just the technical writers</li>
<li>A culture of adaptation and improvement to both content, and  processes, over time.</li>
</ol>

Docs As Code image copyright Anne Gentle. Released under an MIT license.

## Why Do

* Deliver valuable documentation faster with higher quality, because there are multiple voices working collaboratively
* Avoid documentation being a bottleneck in the release cycle
* Release technical writers to deliver higher value content (information architecture, customer experience, ....)
* Remove need for proprietary technical writing and publication tools.

## How To

Use developer tools, and process, to create and deliver content. Specifically:

<ol>
<li>Text based file content with embedded, lightweight, markup tags. Examples include <a href="https://en.wikipedia.org/wiki/Markdown">Markdown</a>, <a href="https://en.wikipedia.org/wiki/ReStructuredText">reStructuredText</a>, <a href="https://en.wikipedia.org/wiki/AsciiDoc">AsciiDoc</a></li>
</ol>

<ol>
<li>Developer based workflows. For example:</li>
</ol>

   1. Version Control using tools, such as [Git](https://en.wikipedia.org/wiki/Git)
   2. Change control driven though bugs and feature requests tickets
   3. Content reviews and merges

<ol>
<li>Machine generated content. For example:</li>
</ol>

   1. Create diagrams from text using tools like [Mermaid.js](https://mermaid.js.org)
      or [PlantUML](https://plantuml.com)
   3. Add machine generated text by running CLI programs when a document is published
      (e.g. to insert current software version identifiers or other content)
   4. Use text processing tools to extract and use text from other files
      (e.g. fragments of released source code)

<ol>
<li>Automated testing and verification. For example use:</li>
</ol>

   1. [Vale](https://vale.sh) to validate
      your written text against machine readable style guides
   2. [Spectral](https://stoplight.io/open-source/spectral) or
      [Redocly](https://redocly.com/docs/cli/commands/lint/) to
      validate your Open API Specifition files

<ol>
<li><a href="https://en.wikipedia.org/wiki/Continuous_delivery">Continuous delivery</a>, using static site generators (for example <a href="https://www.sphinx-doc.org/">Sphinx</a> or <a href="https://gohugo.io/">Hugo</a>). Note: This process is optional</li>
</ol>

## Media

![](/images/docs-as-code-flow.webp)

## Links we love

Check out these great links which can help you dive a little deeper into running the Docs As Code practice with your team, customers or stakeholders.

- [Website related to the book Docs Like Code](https://www.docslikecode.com/)
- [Docs as Code section on Write the Docs](https://www.writethedocs.org/guide/docs-as-code/)