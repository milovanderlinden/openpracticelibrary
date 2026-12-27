---
title: Domain Driven Design
template: blog.html
lang: nl
date: '2018-11-06T19:14:43.638000+00:00'
extra:
  # the date of the English post this translation follows (scripts/check-translations.py)
  translated_from: '2018-11-06'
  subtitle: Complexiteit aanpakken in het hart van software
  authors:
  - sherl0cks
  - rdebeasi
  jumbotron: /images/blog-domain-driven-design-illustration.webp
  jumbotronAlt: "Drie gestippelde cirkels, elk met een paar verbonden pictogrammen: een persoon, een winkelwagen en een prijskaartje; een pakket en een bestelwagen; een bon en een betaalkaart. Lijnen verbinden pictogrammen in verschillende cirkels"
---

## Wat is het?

Een verzameling leidende principes die samen een denkwijze vormen over het bouwen van software, vaak afgekort tot DDD. Eric Evans introduceerde het concept, en het [oorspronkelijke handboek](https://domainlanguage.com/ddd/) {{ <en /> }} verscheen in 2003. Het perspectief van Domain Driven Design is niet reductionistisch, maar omarmt juist het idee dat softwareontwikkeling deel uitmaakt van een veel groter en complex sociotechnisch systeem. Daardoor hebben veel practices om de complexiteit van softwareontwikkeling te beheersen, zoals [Event Storming](/nl/practice/event-storming), [Behavior Driven Development](https://github.com/openpracticelibrary/openpracticelibrary/issues/464) {{ <en /> }} en [Domain Story Telling](https://github.com/openpracticelibrary/openpracticelibrary/issues/465) {{ <en /> }}, hun wortels in de DDD-community. De principes van Domain Driven Design zijn:

* Richt de inspanning op de kern van de complexiteit en de kansen in een **_domein_**.
* Verken **_modellen_** in samenwerking tussen domeinexperts en software-experts.
* Schrijf software die die **_modellen_** expliciet uitdrukt.
* Spreek een **_ubiquitous language_** (alomtegenwoordige taal) binnen een **_bounded context_** (afgebakende context).

De vetgedrukte, cursieve woorden hierboven horen bij de terminologie van [DDD](https://medium.com/@jholmes_37566/microservices-and-the-bounded-context-part-1-5a3337b6b9de) {{ <en /> }}. Die is essentieel om de denkwijze te begrijpen, maar is vaak ook een achilleshiel.

## Waarom gebruik je het?

Domain Driven Design:

* Helpt ons te begrijpen hoe de [wet van Conway](http://www.melconway.com/Home/Conways_Law.html) {{ <en /> }} zich voordoet in het softwareontwikkelproces.
* Biedt strategieën om de wet van Conway te benutten voor betere uitkomsten.
* Introduceert beproefde en herhaalbare patronen om complexe bedrijfslogica in software te modelleren.

Het gevolg van het bovenstaande is dat Domain Driven Design overkill is bij eenvoudige domeinen of eenvoudige stukken software. Gebruik het alleen als je complexiteit te beheersen hebt.

## Meer informatie

- Dit artikel is grotendeels een samenvatting van [de keynote van Eric Evans op Explore DDD 2017](https://www.youtube.com/watch?v=kIKwPNKXaLU) {{ <en /> }}, een uitstekende talk
