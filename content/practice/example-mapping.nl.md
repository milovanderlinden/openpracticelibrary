---
title: Example Mapping
template: practice.html
lang: nl
date: '2019-09-23T00:25:52.711000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Belanghebbenden betrekken bij het opstellen van acceptatiecriteria
  authors:
  - jacobsee
  - milovanderlinden
  contributors:
  - author: jacobsee
    date: '2019-09-23'
  - author: milovanderlinden
    date: '2026-12-24'
  area: options
  tags: []
  perspectives: []
  icon: /images/example-mapping-illustration.webp
  jumbotronAlt: Een getekende example map. Bovenaan een geel plakbriefje, daaronder een rij van vier blauwe plakbriefjes, en kolommen groene plakbriefjes onder de blauwe. Rechts drie rode plakbriefjes
  people: 2+
  time: tot 30 minuten per story
  difficulty: easy
  participants:
  - Het team
  - Product Owner
  - Belanghebbenden
  mobiusTag: options
---

## Introductie

Example Mapping is een kort gesprek dat de acceptatiecriteria van één story verheldert, voordat het team eraan begint. Matt Wynne van Cucumber [introduceerde het in 2015](https://cucumber.io/blog/bdd/example-mapping-introduction/) {{ <en /> }}. Het is gebaseerd op het idee dat een aantal concrete voorbeelden een regel beter uitlegt dan één abstracte beschrijving.

{% <example img="/images/example-mapping-map.webp" alt="Een example map. Bovenaan een geel plakbriefje, daaronder vier blauwe plakbriefjes op een rij, en groene plakbriefjes in kolommen onder de blauwe: twee onder de eerste, één onder de tweede, twee onder de derde en één onder de vierde. Rechts drie rode plakbriefjes" wide={true}> %}
#### Vier kleuren

Je gebruikt kaarten of plakbriefjes in vier kleuren:

- **Geel:** de story zelf, bovenaan de map.
- **Blauw:** de regels, of acceptatiecriteria, voor de story, in een rij onder de story.
- **Groen:** voorbeelden die een regel illustreren, in een kolom onder die regel.
- **Rood:** vragen die nog niemand in de ruimte kan beantwoorden, opzij gelegd.
{% </example> %}

## Waarom?

- **Gedeeld begrip.** Het team controleert of het echt begrijpt wat de story vraagt, voordat er werk begint.
- **Belanghebbenden doen mee.** De mensen die de business kennen, helpen de acceptatiecriteria te schrijven, in plaats van ze alleen goed te keuren.
- **Misverstanden komen vroeg boven.** Concrete voorbeelden doorspreken laat snel zien waar mensen iets anders bedoelen.
- **Het laat zien hoe ready een story is.** De map geeft meteen feedback op de story, terwijl je nog aan het praten bent.
- **Het voedt de tests.** De voorbeelden worden geautomatiseerde tests en acceptatiecriteria.

Gebruik Example Mapping als je de juiste mensen bij elkaar hebt: mensen die de bedrijfsregels kunnen uitleggen en voorbeelden kunnen geven, en een technisch team dat de juiste vragen over die regels kan stellen.

{% <example img="/images/example-mapping-feedback.webp" alt="Drie kleine example maps op kaarten. De eerste heeft een story met twee regels en een grote stapel rode plakbriefjes. De tweede heeft een heel brede rij van zes regels, met een stippellijn en een schaar door het midden. De derde heeft drie regels, waarvan één een lange kolom van zes groene voorbeelden heeft" wide={true}> %}
#### De map lezen

- **Veel rood** betekent dat er nog veel te leren valt over deze story.
- **Veel blauw** betekent dat de story groot en ingewikkeld is. Kun je hem opsplitsen? Schrijf het deel dat je afknipt op een nieuwe gele kaart en zet het op de backlog.
- **Een regel met veel voorbeelden** is misschien te complex. Zijn er meerdere regels door elkaar gehaald?
- **Een regel zonder voorbeelden** is prima, als iedereen hem begrijpt. Je hoeft niet voor de vorm voorbeelden te verzinnen.
{% </example> %}

## In de praktijk

{% <stages count={5}> %}
{% <stage img="/images/example-mapping-story.webp" label="1. Story"> %}
Schrijf de story op een gele kaart en leg die bovenaan.
{% </stage> %}
{% <stage img="/images/example-mapping-rules.webp" label="2. Regels"> %}
Schrijf elke bekende regel op een blauwe kaart, in een rij onder de story.
{% </stage> %}
{% <stage img="/images/example-mapping-examples.webp" label="3. Voorbeelden"> %}
Leg groene voorbeelden onder elke regel die ze illustreren.
{% </stage> %}
{% <stage img="/images/example-mapping-questions.webp" label="4. Vragen"> %}
Schrijf open vragen op rode kaarten, leg ze opzij en ga verder.
{% </stage> %}
{% <stage img="/images/example-mapping-vote.webp" label="5. Besluiten"> %}
Stop als de scope duidelijk is of de tijd om is, en besluit of de story ready is.
{% </stage> %}
{% </stages> %}

Kies één story en schrijf die op een gele kaart. Schrijf in een rij daaronder de bedrijfsregels die je al kent op blauwe kaarten. Voeg onder elke regel groene kaarten toe met voorbeelden van die regel. Een voorbeeld kan een informele "die waarin…" zijn, zoals de titels van afleveringen van Friends, of een volledig scenario in [Gherkin](https://cucumber.io/docs/gherkin/reference/) {{ <en /> }} (given, when, then).

Komt er een vraag op die niemand in de ruimte kan beantwoorden, schrijf die dan op een rode kaart en ga door. De rode kaarten zijn het huiswerk: wie zoekt het antwoord uit voordat de story begint? Nieuwe regels of nieuwe stories ontdekken is ook prima: een nieuwe regel krijgt een blauwe kaart, een story die buiten de scope valt krijgt een nieuwe gele kaart.

{% <example img="/images/example-mapping-amigos.webp" alt="Drie mensen staan rond een tafel met een example map erop, met een timer van 25 minuten ernaast"> %}
#### Houd het kort

Een kleine groep, vaak een Product Owner, een ontwikkelaar en een tester (de "three amigos"), moet een goed begrepen story van de juiste omvang in ongeveer 25 minuten in kaart kunnen brengen. Lukt dat niet, dan is de story waarschijnlijk te groot of nog te onzeker. Ook dat is nuttig om te weten.
{% </example> %}

Als er genoeg voorbeelden zijn en iedereen zich zeker voelt over wat de story vraagt, herschrijf ze dan als acceptatiecriteria en als geautomatiseerde tests. Daarmee is Example Mapping een natuurlijke eerste stap in [Behaviour Driven Development](/nl/practice/behavior-driven-development/).

## Media

{{ <youtube id="VwvrGfWmG_U" title="Introducing Example Mapping" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Example Mapping met je team, klanten of belanghebbenden.

- [Matt Wynne: Introducing Example Mapping (Cucumber)](https://cucumber.io/blog/bdd/example-mapping-introduction/) {{ <en /> }}
- [Steering the Conversation with Example Mapping (Xebia)](https://xebia.com/blog/example-mapping-steering-the-conversation/) {{ <en /> }}
- [Gherkin reference](https://cucumber.io/docs/gherkin/reference/) {{ <en /> }}
- [Behaviour Driven Development](/nl/practice/behavior-driven-development/)
- [User Story Mapping](/nl/practice/user-story-mapping/)
