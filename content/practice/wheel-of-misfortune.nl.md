---
title: Wheel-of-Misfortune
template: practice.html
lang: nl
date: '2021-08-03T10:33:49.317000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Een spel dat het vertrouwen van engineers met piketdienst opbouwt met gesimuleerde storingen.
  authors:
  - msanecki
  - milovanderlinden
  contributors:
  - author: msanecki
    date: '2021-08-03'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - learn
  - culture
  - methods
  mobiusTag: foundation
  icon: /images/wheel-of-misfortune-illustration.webp
  jumbotronAlt: Een getekend rad van fortuin met gekleurde vakken en een gele wijzer, een gebogen pijl die laat zien dat het draait, een rode alarmbel en een persoon ernaast
  people: 3 tot 12
  time: 1 tot 2 uur
  difficulty: easy
  participants:
  - Het team
  - Een spelleider
  - Een vrijwillige engineer met piketdienst
---

## Introductie

Het Wheel of Misfortune is een informele oefening, of spel, dat het vertrouwen van engineers met piketdienst opbouwt met scenario's van gesimuleerde storingen. Een vrijwilliger draait aan een rad, krijgt een incident, en neemt de groep mee in hoe die het zou oplossen.

Met het spel:

- oefen je met debuggen en problemen oplossen onder druk
- zorg je dat iedereen het protocol voor incidentafhandeling begrijpt
- stimuleer je effectieve communicatie in je team en organisatie
- bevorder je een blameless cultuur
- deel je de ervaring van eerdere incidenten

Veel dank aan Pavlos Ratis ([dastergon](https://github.com/dastergon) {{ <en /> }}) voor het maken en publiceren van tooling voor het spel, en aan Jakub Filipczak ([jfilipcz](https://github.com/jfilipcz) {{ <en /> }}) en Pavlos Ratis voor het bespreken van het idee en hoe het voor andere doelen uit te breiden is.

## Waarom?

Het spel is een prima manier om nieuwe medewerkers, stagiairs en ervaren engineers op te leiden tot veelzijdige engineers met piketdienst.

Je kunt ook verder gaan dan het oorspronkelijke idee en het gebruiken om te toetsen hoe goed je team of organisatie is voorbereid op onverwachte gebeurtenissen van elke soort.

Afhankelijk van hoe je de oefening uitvoert, is het ook een kans om te controleren of je monitoring en alerting werken zoals je denkt.

## In de praktijk

In het spel worden drie termen gebruikt:

- **Scenario:** een eerder of verzonnen incident.
- **Spelleider:** de persoon die de sessie host en coördineert.
- **Vrijwilliger:** de engineer met piketdienst in opleiding.

{% <stages> %}
{% <stage img="/images/wheel-of-misfortune-spin.webp" label="Draaien"> %}
Kies willekeurig een scenario
{% </stage> %}
{% <stage img="/images/wheel-of-misfortune-investigate.webp" label="Onderzoeken"> %}
Leg elke stap uit die je zou nemen
{% </stage> %}
{% <stage img="/images/wheel-of-misfortune-communicate.webp" label="Communiceren"> %}
Houd de groep op de hoogte
{% </stage> %}
{% <stage img="/images/wheel-of-misfortune-debrief.webp" label="Nabespreken"> %}
Deel wat iedereen leerde
{% </stage> %}
{% </stages> %}

{% <example img="/images/wheel-of-misfortune-session.webp" alt="Een getekende sessie: een groot scherm met een staafdiagram waarin één staaf rood is, een vrijwilliger achter een laptop ervoor, een spelleider met een tekstballon links, en drie teamleden rechts"> %}
### De sessie

De vrijwilliger zit voor de groep en werkt aan het incident. De spelleider beantwoordt de vragen van de vrijwilliger, bijvoorbeeld over wat een dashboard laat zien. De rest van het team kijkt mee, stelt andere manieren voor om het probleem te debuggen, en kan erbij gehaald worden om met de eigen expertise te helpen.

Je kunt de [Wheel of Misfortune-tool](https://dastergon.github.io/wheel-of-misfortune/) {{ <en /> }} van Pavlos Ratis gebruiken, met de [instructies](https://dastergon.github.io/wheel-of-misfortune/instructions.html) {{ <en /> }}. Die heeft een rad om aan te draaien, een lijst met acties bij een incident (bevestigen, beperken, triëren, oplossen) en een timer.
{% </example> %}

### De spelleider

{% <steps> %}
1. **Kies een vrijwilliger.** Kies een vrijwilliger als eerste engineer met piketdienst, voor de groep.
2. **Stem de moeilijkheid af.** Breng de ervaring van de vrijwilliger in balans met de moeilijkheid van het incident.
3. **Help.** Beantwoord de vragen die opkomen bij elke actie of elk dashboard waar de vrijwilliger naar kijkt. Betrek de rest van het team en vraag ze naar andere manieren om het probleem te debuggen. Na verloop van tijd kunnen teamleden beschikbaar worden gesteld om te helpen bij bepaalde onderwerpen.
4. **Bespreek na.** Praat aan het eind over wat iedereen leerde.
{% </steps> %}

### De vrijwilliger

{% <steps> %}
1. **Draai aan het rad.** Probeer de gesimuleerde storing die je krijgt op te lossen.
2. **Leg je acties uit.** Vertel de spelleider en de groep wat je zou doen om de grondoorzaak te vinden en het incident op te lossen, zoals queries om te draaien of dashboards om te bekijken.
3. **Let op de tijd.** Dit is een gesimuleerde incidentafhandeling, geen routinematig probleemoplossen. Bij een echt incident zou je een service level agreement of objective kunnen overschrijden, dus tijd doet ertoe.
4. **Betrek de groep.** Houd iedereen op de hoogte, en stel vragen aan mensen met de juiste expertise.
{% </steps> %}

Het belangrijkste: heb plezier!

Om je systemen echt te testen, zie [Chaos Engineering](/practice/chaos-engineering/) {{ <en /> }}. Om te leren van echte incidenten, zie [Blameless Postmortem](/nl/practice/blameless-postmortem/).

## Links die we aanraden

- [Wheel of Misfortune](https://dastergon.github.io/wheel-of-misfortune/) {{ <en /> }}, een tool van Pavlos Ratis
- [Accelerating SREs to on-call and beyond](https://sre.google/sre-book/accelerating-sre-on-call/) {{ <en /> }}, met een voorbeeld van de oefening, in het boek Site Reliability Engineering van Google
