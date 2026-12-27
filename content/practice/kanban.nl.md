---
title: Kanban
template: practice.html
lang: nl
date: '2020-09-15T12:02:15.251000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Een visuele methode om de stroom van werk te sturen, efficiënter te werken en wendbaarder te worden.
  authors:
  - rmarting
  - milovanderlinden
  contributors:
  - author: rmarting
    date: '2020-09-15'
  - author: milovanderlinden
    date: '2026-12-24'
  mobiusTag: delivery
  icon: /images/kanban-illustration.webp
  jumbotronAlt: Een Kanbanbord met drie kolommen gekleurde beschreven plakbriefjes, drie stippen boven de middelste kolom als limiet, een oranje pijl die een briefje naar de middelste kolom verplaatst en een groen vinkje in de laatste kolom
  people: 4+
  difficulty: moderate
  participants:
  - Deliveryteam
  - Product Owner
  - Belanghebbenden
  - Facilitator
---
## Introductie

Kanban is een methode om de stroom van werk te sturen en te verbeteren. Het wordt veel gebruikt in agile softwareontwikkeling, en rust op vijf praktijken:

- Maak de workflow zichtbaar.
- Beperk het onderhanden werk (WIP).
- Stuur de flow.
- Maak de procesafspraken expliciet.
- Gebruik feedbacklussen.

{% <panel page> %}
#### Het Kanbanbord

Het **Kanbanbord** toont het proces als een reeks kolommen, één voor elke stap of fase van de flow. Elke **Kanbankaart** is een werkitem, aangevraagd of al in uitvoering. Iedereen kan op elk moment de status van elk item zien.

Het **onderhanden werk (WIP)** is het aantal items waar het team in een fase aan werkt. Een WIP-limiet (de stippen) begrenst dat. Dat bakent de capaciteit van de workflow af, laat knelpunten zien, en leidt tot een stabiele workflow en voorspelbare levering.
{% </panel> %}

## Waarom?

Kanban past bij situaties waarin werk onvoorspelbaar binnenkomt, of waarin elk werkitem uitgerold moet worden zodra het klaar is, zonder op andere items te wachten. Het helpt je om:

- **Het onderhanden werk te zien.** Iedereen ziet hetzelfde beeld van het werk.
- **Knelpunten weg te nemen.** Je kunt knelpunten of belemmeringen zien, en stappen zetten om ze weg te nemen.
- **Samen te werken.** Een gedeeld bord verbetert de samenwerking in het team.
- **Sneller te leveren.** Efficiëntie en productiviteit gaan omhoog, en het kost minder tijd om een project of user story van begin tot eind te brengen.
- **Verspilling te verminderen.**

## In de praktijk

{% <stages count={5}> %}
{% <stage img="/images/kanban-visualize.webp" label="Zichtbaar maken"> %}
Zet al het werk op het bord.
{% </stage> %}
{% <stage img="/images/kanban-limit-wip.webp" label="WIP beperken"> %}
Begrens het werk in elke fase.
{% </stage> %}
{% <stage img="/images/kanban-manage-flow.webp" label="Flow sturen"> %}
Houd het werk in beweging.
{% </stage> %}
{% <stage img="/images/kanban-policies.webp" label="Expliciete afspraken"> %}
Spreek af hoe je werkt.
{% </stage> %}
{% <stage img="/images/kanban-feedback.webp" label="Feedbacklussen"> %}
Bekijk en verbeter.
{% </stage> %}
{% </stages> %}

### Wie heb je nodig?

Het hele team dat aan ontwikkeling, levering en uitrol werkt, de Product Owner, en andere belanghebbenden die het proces kennen. Een facilitator helpt als het team nieuw is met Kanban.

### Wat heb je nodig?

- **Een workflow.** Het proces als een reeks stappen of fasen die een werkitem doorloopt om klaar te zijn (ontwikkeld, uitgerold, geleverd).
- **Expliciete procesafspraken.** De regels voor hoe het team werkt, samen opgesteld. Ze beschrijven bijvoorbeeld wanneer een werkitem van de ene kolom naar de volgende mag.
- **Een Kanbanbord,** fysiek of virtueel, met een kolom voor elke stap van het proces. Iedereen in het team weet wat elke kolom betekent.
- **Een sjabloon voor Kanbankaarten.** De eigenschappen die een werkitem tijdens het proces beschrijven. Het team gebruikt het om de kaarten te maken.

{% <example img="/images/kanban-card.webp" alt="Een grote gele kaart met een donkere titelbalk, drie grijze tekstregels, een persoonsicoon en een oranje kalender met een klok voor de deadline"> %}
#### Een Kanbankaart

Een kaart bevat de nuttige informatie over een werkitem en de status ervan: bijvoorbeeld een samenvatting, de verantwoordelijke persoon en een deadline. Gebruik voor elke kaart hetzelfde sjabloon, zodat iedereen het bord in één oogopslag kan lezen.
{% </example> %}

### Wat levert het op?

Kanban geeft je metrics om je proces te meten. Ze helpen je de flow te verbeteren, en te vinden waar het misgaat.

{% <example img="/images/kanban-metrics.webp" alt="Een bord met vier kolommen met een geel, een blauw en een groen plakbriefje en een oranje pakketje. Daaronder een lange oranje balk van de eerste kolom tot de laatste en een kortere blauwe balk van de tweede kolom tot de laatste"> %}
#### Doorlooptijd, cyclustijd en throughput

- **Doorlooptijd** (lead time, de lange oranje balk): hoe lang een taak op het bord staat, vanaf het moment dat ze binnenkomt tot ze vertrekt. Dit is wat je klanten merken.
- **Cyclustijd** (cycle time, de kortere blauwe balk): hoe lang een taak erover doet om door het proces te gaan, vanaf het moment dat het werk eraan begint.
- **Throughput** (het pakketje): het aantal werkitems dat in een periode af is.

De wet van Little verbindt deze metrics: **cyclustijd = WIP / throughput**. Met minder onderhanden werk is elk item eerder af.
{% </example> %}

### Kanban met een team op afstand

{% <example img="/images/kanban-remote.webp" alt="Een monitor met een gedeeld Kanbanbord en een oranje muisaanwijzer, met vier mensen in videotegels eromheen"> %}
#### Eén gedeeld bord

Kanban werkt ook voor teams op afstand.

- Het is het makkelijkst als het hele team dezelfde tools gebruikt voor documenten en het whiteboard.
- Eén facilitator deelt het scherm met het bord, zodat iedereen weet waar de focus ligt.
- Als de tool laat zien waar iedereen op het bord is, gebruik dat dan om iedereen bij hetzelfde onderwerp te houden.
{% </example> %}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Kanban met je team, klanten of belanghebbenden.

- [Kanban Picture](/nl/practice/kanban-picture/) en [Kanban Priorities](/nl/practice/kanban-priorities/)
- [The Official Guide to The Kanban Method](https://kanban.university/kanban-guide/) {{ <en /> }} van Kanban University
- [What is Kanban?](https://www.atlassian.com/agile/kanban) {{ <en /> }} van Atlassian
