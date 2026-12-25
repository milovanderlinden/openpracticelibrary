---
title: Behavior-Driven Development
template: practice.html
lang: nl
date: '2023-02-09T16:56:48.187000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Een gedeeld begrip van eisen creëren in productteams
  authors:
  - rmarting
  - milovanderlinden
  contributors:
  - author: rmarting
    date: '2023-02-09'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/behavior-driven-development-illustration.webp
  jumbotronAlt: Iemand uit de business met een tas en een ontwikkelaar met een gedachte in het hoofd delen één tekstballon met de drie stappen van een scenario, en een groen vinkje
  difficulty: moderate
  participants:
  - Product_Owner
  - Development_Team
  - Test_Team
  - Business_Owner
---

## Introductie

Iemand uit de business en een ontwikkelaar lezen dezelfde eis, en zien twee verschillende dingen voor zich. Behavior-Driven Development (BDD) dicht die kloof. Het is een softwareontwikkelproces rond een agile testpraktijk waarin het testen voorop gaat: het team stelt tests op die het gedrag van het systeem vastleggen, en automatiseert ze eventueel. Kwaliteit is vanaf het begin ingebouwd.

BDD richt zich op zakelijke waarde. Het gedrag wordt vastgelegd in een gesprek tussen mensen uit de business en technische mensen, met een eenvoudig patroon: *Given* (gegeven) een context, *When* (wanneer) er een gebeurtenis plaatsvindt, *Then* (dan) is dit de uitkomst.

{% <example img="/images/bdd.webp" alt="Een tekening van een ontwikkelaar met een tandwiel als hoofd en een Product Owner met een hoge hoed. Hun gedeelde tekstballon zegt: given context, when event, then outcome. Labels: systems behaviors, en understanding requirements"> %}
#### Eén gesprek, één taal

De ontwikkelaar en de Product Owner beschrijven samen het gedrag van het systeem, in dezelfde woorden: de context, de gebeurtenis en de verwachte uitkomst.
{% </example> %}

## Waarom?

BDD is een manier van werken voor productteams die de kloof tussen mensen uit de business en technische mensen dicht. Het:

- **Creëert een gedeeld begrip** van eisen, in een ubiquitous language die iedereen begrijpt.
- **Stuurt de ontwikkeling,** wat minder herstelwerk en een betere doorstroom oplevert.
- **Beschrijft gedrag vanuit de gebruiker,** in scenario's in de taal van de business voor een story, een feature of een capability.

## In de praktijk

BDD legt de tests van alle software vast in termen van het gewenste gedrag. Dat gedrag komt uit de eisen die de business stelt, en die zakelijke waarde hebben voor de software die wordt gebouwd. Dit heet werken van "buiten naar binnen".

{% <stages count={3}> %}
{% <stage img="/images/behavior-driven-development-discover.webp" label="1 · Ontdekken"> %}
Mensen uit de business en technische mensen verkennen samen het gewenste gedrag, met concrete voorbeelden.
{% </stage> %}
{% <stage img="/images/behavior-driven-development-formulate.webp" label="2 · Formuleren"> %}
Schrijf de voorbeelden op als scenario's: Given, When, Then.
{% </stage> %}
{% <stage img="/images/behavior-driven-development-automate.webp" label="3 · Automatiseren"> %}
Gebruik de scenario's als acceptatiecriteria, of automatiseer ze als tests die de ontwikkeling sturen.
{% </stage> %}
{% </stages> %}

### Ontdek het gedrag met voorbeelden

Het proces draait om gesprekken tussen mensen uit de business en technische mensen, soms discovery workshops genoemd. Een daarvan is [Example Mapping](/nl/practice/example-mapping/), gebaseerd op het idee dat een aantal voorbeelden van specifieke gevallen informatie beter overbrengt dan één gebrekkige abstractie van een begrip.

{% <example img="/images/example-mapping.webp" alt="Een example map: bovenaan een gele storykaart, daaronder drie blauwe regelkaarten, groene kaarten met voorbeeldscenario's onder elke regel, en rode vraagkaarten aan de zijkant"> %}
#### Een example map

Een story (geel) wordt opgedeeld in de regels die ze moet volgen (blauw). Elke regel krijgt concrete voorbeelden (groen), die scenario's worden. Vragen die nog niemand kan beantwoorden, gaan op rode kaarten, zodat ze het gesprek niet blokkeren.
{% </example> %}

### Formuleer de scenario's

Elk voorbeeld wordt een scenario, geschreven in het patroon Given, When, Then. Bijvoorbeeld:

```text
Feature: Borrow a book

  Scenario: The book is available
    Given a member with no overdue books
    And the book "Thinking, Fast and Slow" is on the shelf
    When the member borrows the book
    Then the loan is registered
    And the return date is three weeks from today

  Scenario: The member has an overdue book
    Given a member with an overdue book
    When the member tries to borrow another book
    Then the loan is refused
    And the member is asked to return the overdue book first
```

Mensen uit de business kunnen deze scenario's lezen en controleren, en ontwikkelaars kunnen ermee bouwen.

### Automatiseer ze, of gebruik ze als acceptatiecriteria

Tot slot gebruiken de technische mensen de scenario's als deel van de acceptatiecriteria van hun werk, of automatiseren ze als tests die de ontwikkelcyclus sturen. Tools als Cucumber of Behave voeren scenario's in deze vorm direct uit.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Behavior-Driven Development met je team, klanten of belanghebbenden.

- [Behavior-Driven Development (Wikipedia)](https://en.wikipedia.org/wiki/Behavior-driven_development) {{ <en /> }}
- [Example Mapping - Open Practice Library](/nl/practice/example-mapping/)
