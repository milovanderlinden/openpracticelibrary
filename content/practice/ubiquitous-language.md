---
title: Ubiquitous Language
template: practice.html
lang: en
date: '2023-01-10T09:22:39.364000+00:00'
extra:
  subtitle: Unambigulously define the term and concepts of a business domain.
  authors:
  - jtudelag
  tags:
  - culture
  - learn
  mobiusTag: foundation
  icon: /images/ubiquitous_language_galaxy_stable_difussion.webp
  difficulty: easy
  participants:
  - Team
  - ProductOwner
  - Stakeholders
  - Users
---

## What Is

U﻿biquitous Language is a practice of building up a canonical, rigorous and unambigous language between everyone involved in the software development process. Usually a common shared language between the development team and the users, but not limited to that. The product owner and other stakeholders should adopt it as well.

I﻿t comes from the Domain Driven Design world. I﻿t was first introduced by Eric Evans in his own book ["Domain-Driven Design: Tackling Complexity in the Heart of Software"](https://www.amazon.com/exec/obidos/ASIN/0321125215/domainlanguag-20) in 2003.

## Why Do

W﻿hen the business domain is very complex, it is common to find situations where t﻿eam members or users have a different understanding of the same concept.

The lack of a shared understanding has a deep impact in the velocity and quality of what the development team delivers and can also lead to frustration in the users because what they have in mind is not what is finally implemented.

Some examples of complex domain concepts:

* ﻿*"Time travelling"* in AI model development domain
* *"Merge vs Join"* in the data engineering domain.

﻿Developing Ubiquitous Language has many benefits. It helps to 

* better understand the business domain and the users.
* remove ambiguity from the development process.
* establish a common language between everyone involved in the development process, especially between developers and users.

## How To

The output of the Ubiquitous Language practice should be a glossary of terms & concepts and their definitions. Ideally this glossary should be available for reading & reviewing by everyone involved in the development process, not only the developers. A git repository where changes can be tracked and suggested could be an ideal place for it.

D﻿on't be afraid of drawing rather than writting. There might be concepts that are better explained in a diagram than in plain words.

I﻿n order to start developing an Ubiquitous Language:

<ol>
<li>S﻿tart collecting domain concepts from other practices. <a href="/practice/event-storming/">Event Storming</a> is the perfect candidate practice to start capturing concepts that are relevant for the business domain but n﻿ot equally understood by all the participants of the Event Storming. D﻿on't limit yourself to the Event Storming, other discovery practices like <a href="/practice/impact-mapping/">Impact Mapping</a> or <a href="/practice/empathy-mapping/">Empathy Mapping</a> are good candidates as well.</li>
<li>D﻿evelop definitions for those concepts. </li>
<li>Validate those with the development team, the users, the PO, etc. Ask for feedback.</li>
<li>I﻿terate ;)</li>
</ol>

## Media
{{ <youtube id="pMuiVlnGqjk" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Ubiquitous Language practice with your team, customers or stakeholders.

- [Martin Fowler article on Ubiquitous Language](https://martinfowler.com/bliki/UbiquitousLanguage.html)
- [Eric Evans book: "Domain-Driven Design: Tackling Complexity in the Heart of Software"](https://www.amazon.com/exec/obidos/ASIN/0321125215/domainlanguag-20)
- [How to develop an Ubiquitous Language](https://thedomaindrivendesign.io/developing-the-ubiquitous-language/)
  {{ <youtube id="pMuiVlnGqjk" title="What is DDD - Eric Evans - DDD Europe 2019" /> }}