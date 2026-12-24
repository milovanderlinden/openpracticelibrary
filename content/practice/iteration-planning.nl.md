---
title: Iteratieve (Sprint) planning
template: practice.html
lang: nl
date: '2018-08-29T19:32:32.594000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Een gezamenlijk overleg waarin de Product Owner en het team het werk en de inspanning bepalen die nodig zijn om het doel van de iteratie (sprint) te halen.
  authors:
  - sandraarps
  - tdbeattie
  - jonathanjohnston
  - ilaria66
  - noelo
  - mvmaestri
  - milovanderlinden
  contributors:
  - author: sandraarps
    date: '2018-08-29'
  - author: tdbeattie
    date: '2018-08-29'
  - author: jonathanjohnston
    date: '2018-08-29'
  - author: ilaria66
    date: '2018-08-29'
  - author: noelo
    date: '2018-08-29'
  - author: mvmaestri
    date: '2018-08-29'
  - author: milovanderlinden
    date: '2026-12-24'
  tags: []
  mobiusTag: delivery
  icon: /images/iteration-planning-illustration.webp
  jumbotronAlt: Een getekend planningsbord. Een lichtgroene kolom met een vlag voor het doel, en vier rijen met een donkerblauwe storykaart en gekleurde taakbriefjes ernaast
  participants:
  - Scrum Master
  - Ontwikkelteam
  - Product Owner
  area: delivery-deliver
  people: 3+
  time: 1 tot 2 uur
  perspectives:
  - product-ownership
  - facilitation-tips-for-remote-sessions
  difficulty: moderate
---

## Introductie

Iteratieve planning, in Scrum Sprint Planning, is een overleg aan het begin van elke iteratie. Het ontwikkelteam en de Product Owner spreken het doel en de uitkomst af waar het team zich in de volgende iteratie op richt.

- Het team bouwt een gedeeld begrip op van de acceptatiecriteria (of voorwaarden voor tevredenheid) van de Product Owner voor de features die het oppakt. De Product Owner vertegenwoordigt hier de belanghebbenden.
- Het team deelt de features op in taken, met alles wat nodig is om aan de voorwaarden van de Product Owner en de Definition of Done van het team te voldoen.

{% <example img="/images/iteration-planning-flow.webp" alt="Een stapel gekleurde backlog-items, een oranje pijl naar een kaart met een vlag en drie stories, elk gevolgd door grijze taken. Een andere pijl leidt naar een groene lus rond een kalender, en daarna naar een donkerblauw pakket. Onder de kaart vier mensen"> %}
#### Van backlog naar increment

Het team neemt de bovenste items van de geprioriteerde product backlog (de stapel), stelt een doel (de vlag) en deelt elke story op in taken. Dit is de iteratie-backlog. Tijdens de iteratie (de lus) levert het team een nieuw increment van het product op (het pakket).
{% </example> %}

## Waarom?

- **Klaar voor succes.** Een duidelijk doel en een einddatum helpen het team de hele iteratie gefocust te blijven en vooruitgang te boeken.
- **Gedeeld begrip.** Iedereen begrijpt de features waar het team aan gaat werken.
- **Samenwerking.** Alle teamleden werken samen om elke taak te vinden die nodig is om de features in het volgende increment op te leveren.
- **Vertrouwen.** Een korte periode van focus bouwt het vertrouwen van het team op dat het de volgende uitkomst kan halen.

## In de praktijk

Een iteratie duurt meestal 1 tot 4 weken. Aan het begin van elke iteratie houdt het team een planningsoverleg om de features te bespreken en op te delen in taken. Als vuistregel plan je ongeveer 1 uur voor een iteratie van 1 week en ongeveer 2 uur voor een iteratie van 2 weken.

De Product Owner komt naar het overleg met een geprioriteerde product backlog. Het team bespreekt elke feature met de Product Owner en schat samen de inspanning. Daarna voorspelt het team hoeveel van de product backlog het kan afronden. Die items worden de iteratie-backlog.

{% <example img="/images/iteration-planning-inputs.webp" alt="Vier kaarten: een stapel gekleurde backlog-items, een kalender met een paar rood gemarkeerde dagen, een groen staafdiagram, en een tekstballon met een groene ronde pijl"> %}
#### Input

- **Geprioriteerde, goed gedefinieerde user stories** van de Product Owner (de stapel).
- **Capaciteit** (de kalender): wie is er beschikbaar? Zijn er vakanties of grote overleggen in deze periode?
- **Velocity** (het staafdiagram): hoeveel heeft het team de laatste tijd geleverd?
- **Feedback, acties uit de retrospective en training** (de tekstballon): wat kan er verder waarde toevoegen?
{% </example> %}

{% <stages count={5}> %}
{% <stage img="/images/iteration-planning-review.webp" label="1. Bekijken"> %}
Lees de stories.
{% </stage> %}
{% <stage img="/images/iteration-planning-questions.webp" label="2. Vragen"> %}
Elk 5 minuten.
{% </stage> %}
{% <stage img="/images/iteration-planning-pick.webp" label="3. Kiezen"> %}
Kies een story om eigenaar van te zijn.
{% </stage> %}
{% <stage img="/images/iteration-planning-share.webp" label="4. Delen"> %}
Elk 5 minuten.
{% </stage> %}
{% <stage img="/images/iteration-planning-gaps.webp" label="5. Gaten benoemen"> %}
Zorgen en risico's.
{% </stage> %}
{% </stages> %}

### Agenda

{% <steps> %}
1. **Bekijk.** Iedereen bekijkt zelf de geprioriteerde user stories.
2. **Vraag.** Iedereen heeft 5 minuten voor vragen op het laatste moment.
3. **Kies.** Iedereen kiest een story om eigenaar van te zijn, en kan er met anderen aan werken.
4. **Deel.** Iedereen heeft 5 minuten om te delen welke stories die in de volgende iteratie gaat afronden, en hoe ze samenhangen met de prioriteiten.
5. **Benoem gaten.** De groep wijst gaten en zorgen aan.
{% </steps> %}

### Resultaat

De vorige iteratie is afgesloten. Het team heeft een afgesproken, realistische hoeveelheid stories opgepakt voor de volgende iteratie.

### Tips voor sessies op afstand

Iteratieve planning werkt goed op afstand, maar voorbereiding is essentieel.

- Zorg dat de backlog refinement heeft plaatsgevonden en de backlog op orde is: de items voldoen aan de Definition of Ready en zijn geprioriteerd.
- Bereid het online bord vooraf voor, met ruimte voor het iteratiedoel, de teamkalender, de velocity van het team en een [Parking Lot (Car Park)](/practice/parking-lot-car-park/) {{ <en /> }}.
- Gebruik een timer om gesprekken te begrenzen, en online tools voor schatten en inschalen.
- Een gesprek voeren is online lastiger, dus de facilitator speelt een sleutelrol om het op koers te houden en te zorgen dat iedereen bijdraagt. Spreek aan het begin af wie faciliteert en dat iedereen samen het bord bewerkt.
- Leg de uitkomst vast: een samenvatting van de afgesproken doelen en toezeggingen, en de stories met hun opdeling. Maak die voor iedereen beschikbaar.
- Houd camera's aan, en neem regelmatig pauze.

{{ <youtube id="6fnuuGQItCU" title="Agile Backlog and Sprint Planning" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Iteratieve (Sprint) planning met je team, klanten of belanghebbenden.

- [Sprint Planning in de Scrum Guide](https://www.scrumguides.org/scrum-guide.html#events-planning) {{ <en /> }}
- [Tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/)
