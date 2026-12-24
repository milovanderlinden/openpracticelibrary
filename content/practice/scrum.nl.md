---
title: Scrum
template: practice.html
lang: nl
date: '2023-02-20T10:14:45.426000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Een delivery-framework om vroeg en vaak waarde te leveren
  authors:
  - rmarting
  - milovanderlinden
  contributors:
  - author: rmarting
    date: '2023-02-20'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - delivery
  - methods
  mobiusTag: delivery
  icon: /images/scrum-illustration.webp
  jumbotronAlt: Een getekende stapel plakbriefjes met een pijl naar een grote groene lus rond een team, met daarop een kleine oranje lus voor het dagelijkse ritme; een pijl leidt uit de lus naar een oranje productdoos
  people: 3 tot 10 per team
  time: Doorlopend, in sprints van één tot vier weken
  difficulty: moderate
  participants:
  - Product Owner
  - Scrum Master
  - Developers
  - Belanghebbenden
---

## Introductie

Scrum is een framework dat de Agile-waarden en -principes in de praktijk brengt, met een kleine set rollen, events en artefacten. Het is verreweg het populairste Agile-framework. Het helpt teams effectiever samen te werken, in kleine stappen te leveren, en steeds beter te worden.

Het werk gebeurt in **sprints**: korte, vaste periodes, meestal één tot vier weken. In elke sprint maakt het team van de waardevolste items uit de backlog een werkend productincrement, laat het zien, en kijkt terug op hoe het beter kan.

## Waarom?

- **Kleinere stukken:** door werk op te delen in kleine, behapbare stukken wordt het team productiever en effectiever.
- **Samenwerking:** het verbetert de communicatie binnen het team, en met belanghebbenden.
- **Het juiste eerst:** prioriteiten zijn gebaseerd op waarde voor de klant, dus je bouwt wat er het meest toe doet.
- **Vroeg en vaak:** werkende software komt vroeg en regelmatig, wat het risico verlaagt en feedback oplevert om te verbeteren.
- **Ruimte voor verandering:** het team past zich aan veranderende behoeften en prioriteiten aan, in plaats van vast te houden aan een star plan.

## In de praktijk

Scrum wordt vaak samengevat als **3-5-3**, een beetje zoals een opstelling voor een rugbyteam: drie rollen, vijf events en drie artefacten.

### Drie rollen

{% <stages count={3}> %}
{% <stage img="/images/scrum-product-owner.webp" label="Product Owner"> %}
Deelt de visie op het product, en bepaalt de prioriteiten.
{% </stage> %}
{% <stage img="/images/scrum-scrum-master.webp" label="Scrum Master"> %}
Coacht het team in Scrum, en helpt een productieve omgeving te creëren.
{% </stage> %}
{% <stage img="/images/scrum-developers.webp" label="Developers"> %}
Organiseren zichzelf om van backlog-items een releasebaar increment te maken.
{% </stage> %}
{% </stages> %}

{% <example img="/images/scrum-events.webp" alt="Een getekende cyclus: een gestippelde groene cirkel rond een team, met vier events erop: bovenaan een korte stapel briefjes voor de planning, rechts een kleine oranje lus met een stopwatch voor het dagelijkse overleg, onderaan een productdoos met twee mensen voor de review, en links een vergrootglas voor de retrospective"> %}
### Vijf events

- **Sprint:** een timebox die het team naar het doel van die sprint brengt. Alle andere events vallen erbinnen.
- **[Sprint Planning](/practice/iteration-planning/) {{ <en /> }}:** het team spreekt het werk voor de komende sprint af. Het resultaat is de sprint backlog.
- **[Daily Scrum](/practice/daily-standup/) {{ <en /> }}** (of daily stand-up): een korte dagelijkse afstemming om de voortgang naar het doel te delen, te coördineren, en problemen aan te kaarten.
- **Sprint Review:** het team laat aan de belanghebbenden zien wat het heeft afgerond, en verzamelt feedback. Zie [Showcase](/nl/practice/showcase/).
- **[Sprint Retrospective](/nl/practice/retrospectives/):** het team denkt na over hoe het werkt, om steeds beter te worden.
{% </example> %}

{% <example img="/images/scrum-artifacts.webp" alt="Een getekende hoge stapel gele plakbriefjes, een pijl naar een korte stapel blauwe briefjes, en nog een pijl naar een oranje productdoos"> %}
### Drie artefacten

- **Product backlog:** alles wat het product misschien nodig heeft, op volgorde van prioriteit.
- **Sprint backlog:** het deel van de product backlog dat het team in de sprint trekt.
- **Increment:** het belangrijkste artefact: een werkende, bruikbare stap vooruit in het product, gemaakt tijdens de sprint. De [Definition of Done](/nl/practice/definition-of-done/) zegt wanneer het af is.
{% </example> %}

### Een sprint, stap voor stap

{% <steps> %}
1. **Plan.** In de Sprint Planning lopen de Product Owner en de developers de geordende product backlog door, en maken ze de sprint backlog voor de komende sprint.
2. **Werk en stem dagelijks af.** De developers komen elke dag samen om de voortgang te bekijken en obstakels te zien. De Scrum Master helpt ze weg te nemen.
3. **Review.** Aan het eind van de sprint laten de developers het increment zien aan de belanghebbenden in de Sprint Review, en verzamelen ze feedback voor de backlog.
4. **Reflecteer.** In de Sprint Retrospective kijkt het team naar hoe het werkte, en spreekt het verbeteringen af.
5. **Begin aan de volgende sprint.**
{% </steps> %}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Scrum met je team, klanten of belanghebbenden.

- [The Scrum Guide](https://scrumguides.org/) {{ <en /> }}, de officiële definitie van Scrum
- [Scrum.org](https://www.scrum.org/) {{ <en /> }}
- [Sprint Planning](/practice/iteration-planning/) {{ <en /> }}
- [Daily Standup](/practice/daily-standup/) {{ <en /> }}
- [Showcase](/nl/practice/showcase/)
- [Retrospectives](/nl/practice/retrospectives/)
- [Backlog Refinement](/nl/practice/backlog-refinement/)
