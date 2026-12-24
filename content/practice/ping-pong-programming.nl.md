---
title: Ping-Pong Programming
template: practice.html
lang: nl
date: '2020-03-30T21:31:10.661000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Waar Pair Programming en TDD elkaar ontmoeten
  authors:
  - mabulgu
  - milovanderlinden
  contributors:
  - author: mabulgu
    date: '2020-03-30'
  - author: milovanderlinden
    date: '2026-12-24'
  area: foundation-culture-and-collaboration
  perspectives: []
  icon: /images/ping-pong-programming-illustration.webp
  jumbotronAlt: Twee ontwikkelaars aan weerszijden van één scherm, met een gestippelde boog ertussen als de baan van een bal; een rood kruis markeert de falende test aan de ene kant van de boog en een groen vinkje de slagende test aan de andere kant; een tweede boog eronder laat zien dat de beurt teruggaat
  people: 2+
  time: De duur van een programmeersessie
  difficulty: medium
  participants:
  - Ontwikkelaars
  tags:
  - culture
  - delivery
  mobiusTag: foundation
---
## Introductie

Ping-Pong Programming, ook wel Ping-Pong Pair Programming, combineert [Pair Programming](/nl/practice/pair-programming/) met [Test-Driven Development](/practice/test-driven-development/) {{ <en /> }} (TDD). Twee ontwikkelaars delen één stuk werk en zijn om beurten aan zet: de een schrijft een falende test, de ander schrijft net genoeg code om die te laten slagen en schrijft dan de volgende falende test. Het werk stuitert heen en weer als een bal over een pingpongnet.

## Waarom?

Bovenop de voordelen van [Pair Programming](/nl/practice/pair-programming/) zelf, zorgt Ping-Pong Programming voor:

- **Ingebouwde TDD:** je kunt de tests niet overslaan, omdat elke beurt met een test begint. Zie de [drie regels van TDD](http://butunclebob.com/ArticleS.UncleBob.TheThreeRulesOfTdd) {{ <en /> }}.
- **Een ritme:** de duidelijke overdracht maakt het makkelijk om een tempo te vinden, ook vlak na het wisselen van pairs.
- **Een klein probleem:** elke beurt gaat over één test, zodat beide ontwikkelaars gelijk oplopen en snel in de flow komen.
- **Een evenwichtig pair:** als de ene ontwikkelaar meer weet dan de andere, houdt het om beurten tests schrijven en laten slagen beiden aan het toetsenbord en beiden aan het leren.
- **Een spel:** de bal heen en weer spelen voegt wat plezier en motivatie toe.

## In de praktijk

Stel dat er twee ontwikkelaars zijn, A en B.

{% <stages> %}
{% <stage img="/images/ping-pong-programming-red.webp" label="Rood"> %}
A schrijft een falende test.
{% </stage> %}
{% <stage img="/images/ping-pong-programming-green.webp" label="Groen"> %}
B laat hem slagen.
{% </stage> %}
{% <stage img="/images/ping-pong-programming-next.webp" label="Terugslaan"> %}
B schrijft de volgende falende test.
{% </stage> %}
{% <stage img="/images/ping-pong-programming-refactor.webp" label="Refactoren"> %}
Een van beiden ruimt op, tests groen.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **A schrijft een falende test.**
2. **B laat hem slagen,** met alleen genoeg code om dat te doen.
3. **B schrijft de volgende falende test.**
4. **A laat die slagen,** weer met alleen genoeg code.
5. **Refactor als het helpt.** Elk van beide ontwikkelaars mag refactoren, maar alleen zolang alle tests slagen.
6. **Ga door** tot beiden het erover eens zijn dat er geen tests meer te schrijven zijn voor de unit waar je aan werkt.
{% </steps> %}

De beste opstelling is twee ontwikkelaars naast elkaar aan één computer, met twee monitoren, twee toetsenborden en twee muizen. Pairs op afstand kunnen hetzelfde doen met een tool voor gedeeld bewerken, zoals [Live Share](https://marketplace.visualstudio.com/items?itemName=MS-vsliveshare.vsliveshare) {{ <en /> }}.

{% <example img="/images/ping-pong-programming-mob.webp" alt="Vijf getekende ontwikkelaars in een kring rond één scherm, met een stippellijn die van elk naar de volgende gaat; rode kruisen en een groen vinkje bij sommigen laten falende en slagende tests zien die rondgaan"> %}
### Ping-Pong Mob Programming

Je kunt Ping-Pong ook met een hele groep spelen, als vorm van [Mob Programming](/nl/practice/mob-programming/):

- Eén ontwikkelaar schrijft een falende unittest.
- De volgende ontwikkelaar, bijvoorbeeld wie ernaast zit, schrijft zo weinig mogelijk code om hem te laten slagen.
- De ontwikkelaar daarna schrijft de volgende falende test, en zo gaat het rond.
- Iedereen mag alle code refactoren als dat nodig is, maar alleen zolang de tests slagen.
- Als de persoon aan het toetsenbord om hulp vraagt, helpt de rest van de groep, zonder andere onderbrekingen.
{% </example> %}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Ping-Pong Programming met je team, klanten of belanghebbenden.

- [Pair Programming Ping Pong Pattern](http://wiki.c2.com/?PairProgrammingPingPongPattern) {{ <en /> }} op de C2-wiki
- [Ping-Pong Pair Programming](http://web.archive.org/web/20211023085328/https://dzone.com/articles/ping-pong-pair-programming) {{ <en /> }} op DZone (gearchiveerde kopie)
- [Ping-Pong Programming: Enhance Your TDD and Pair Programming Practices](http://web.archive.org/web/20250327164324/https://www.agileconnection.com/article/ping-pong-programming-enhance-your-tdd-and-pair-programming-practices) {{ <en /> }} op AgileConnection (gearchiveerde kopie)
- [Ping-Pong Pair Programming](https://anthonysciamanna.com/2015/04/18/ping-pong-pair-programming) {{ <en /> }} van Anthony Sciamanna
- [The Three Rules of TDD](http://butunclebob.com/ArticleS.UncleBob.TheThreeRulesOfTdd) {{ <en /> }} van Robert C. Martin
- [Pair Programming](/nl/practice/pair-programming/)
- [Mob Programming](/nl/practice/mob-programming/)
- [Test-Driven Development](/practice/test-driven-development/) {{ <en /> }}
