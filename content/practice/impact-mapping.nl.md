---
title: Impact Mapping
template: practice.html
lang: nl
date: '2017-09-06T05:00:00+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Een boeiende, grafische techniek voor strategische planning
  authors:
  - sherl0cks
  - mtakane
  - rdebeasi
  - valyonchev
  - milovanderlinden
  contributors:
  - author: sherl0cks
    date: '2017-09-06'
  - author: mtakane
    date: '2017-09-06'
  - author: rdebeasi
    date: '2017-09-06'
  - author: valyonchev
    date: '2017-09-06'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - value
  mobiusTag: discovery
  icon: /images/impact-mapping-illustration.webp
  jumbotronAlt: Een getekende impact map op een bord. Een rode roos aan de linkerkant vertakt naar drie mensen, elke persoon vertakt naar groene pijlen voor impacts, en elke pijl vertakt naar oranje pakketjes voor deliverables
  participants:
  - Facilitator
  - Product Owner
  - Projectsponsors, technisch en zakelijk
  - Architecten
  area: discovery-loop-why
  people: 2+
  time: Ongeveer 4 uur, in sessies van 60 tot 90 minuten, plus voorbereiding
  perspectives:
  - domain-driven-design
  - facilitation-tips-for-remote-sessions
  difficulty: moderate
---

## Introductie

Impact Mapping is een boeiende, grafische techniek voor strategische planning. Gojko Adzic introduceerde haar in 2012. Je bouwt een mindmap die vier vragen beantwoordt: waarom, wie, hoe en wat.

{% <example img="/images/impact-mapping-map.webp" alt="Een getekende impact map. Een rode roos aan de linkerkant vertakt naar drie mensen. Elke persoon vertakt naar een of twee groene pijlen, en elke pijl vertakt naar een of meer oranje pakketjes"> %}
#### Vier niveaus

- **Doel: waarom?** Waarom doen we dit? (de roos)
- **Actoren: wie?** Wie kan ons helpen het doel te bereiken, of staat ons in de weg? (de mensen)
- **Impacts: hoe?** Hoe moet het gedrag van de actoren veranderen? (de pijlen)
- **Deliverables: wat?** Wat kunnen we bouwen of doen om die impacts te ondersteunen? (de pakketjes)
{% </example> %}

Aan het eind van een Impact Mapping-sessie heb je:

- een gedeeld begrip van het doel of de probleemstelling;
- een lijst van veranderingen in het gedrag van mensen die moeten gebeuren (of juist niet mogen gebeuren) om de inspanning te laten slagen: dit zijn de *impacts* waaraan de techniek haar naam dankt;
- eventueel een lijst van deliverables die die impacts kunnen bereiken;
- een vorm van prioritering van de deliverables en impacts;
- een fysieke of digitale map met dit alles.

## Waarom?

- **Waarde, geen features.** De meeste planning jongleert met een "boodschappenlijst van features", zoals Gojko het noemt. De features worden opgeleverd, maar het zakelijke doel wordt vaak niet bereikt. Impact Mapping verlegt de aandacht naar het opleveren van waarde.
- **Mensgericht ontwerpen, eenvoudig gemaakt.** Het is een lichte manier om design thinking in de praktijk te brengen.
- **Makkelijk om mee te doen.** Het is een grafische mindmap, dus deelnemers en facilitators kunnen er makkelijk mee beginnen.
- **Aanpasbaar.** De kern is zo eenvoudig dat de techniek eindeloos veel varianten kent. Het boek van Gojko beschrijft een workshop voor strategische planning op directieniveau van ongeveer vier weken. Je kunt haar ook in een sessie van 4 tot 6 uur doen met projectsponsors, vroeg in de productontwikkeling.
- **Een gesprek over strategie.** Leiders en autonome teams kunnen strategische prioriteiten bespreken en hoe die zich vertalen naar het werk van het team. De aandacht voor impacts bij belangrijke actoren vertaalt zich goed naar uitkomsten.
- **Leiden vanuit intentie.** Leiders geven de intentie aan, en teams vinden de weg (zie [David Marquet](https://www.davidmarquet.com/)).

## In de praktijk

{% <stages count={5}> %}
{% <stage img="/images/impact-mapping-goal.webp" label="1. Doel"> %}
Waarom doen we dit?
{% </stage> %}
{% <stage img="/images/impact-mapping-actors.webp" label="2. Actoren"> %}
Wie kan ons helpen of tegenwerken?
{% </stage> %}
{% <stage img="/images/impact-mapping-impacts.webp" label="3. Impacts"> %}
Hoe moet hun gedrag veranderen?
{% </stage> %}
{% <stage img="/images/impact-mapping-deliverables.webp" label="4. Deliverables"> %}
Wat kunnen we doen om dat te ondersteunen?
{% </stage> %}
{% <stage img="/images/impact-mapping-prioritise.webp" label="5. Prioriteren"> %}
Vind de kortste weg.
{% </stage> %}
{% </stages> %}

### Voorbereiden

Besteed 2 tot 4 uur *voor* de sessie aan het vaststellen van het doel of de probleemstelling. Dit is belangrijk, anders loopt je sessie uit de hand! Besteed eventueel nog 2 uur aan een eerste opzet van de map op basis van wat je weet, om het onderwerp bij de deelnemers te introduceren.

Nodig een facilitator, de Product Owner, de projectsponsors (technisch en zakelijk) en architecten uit. Faciliteren is matig moeilijk; meedoen is makkelijk.

### De sessie

De korte variant duurt ongeveer 4 uur, pauzes niet meegerekend. Verdeel het over sessies van 60 tot 90 minuten; die mogen op verschillende dagen zijn. Voor de vorm op directieniveau, zie het boek over Impact Mapping onder Links die we aanraden.

Werk van links naar rechts: spreek het doel af, en maak daarna een lijst van de actoren, de impacts voor elke actor en de deliverables voor elke impact.

{% <example img="/images/impact-mapping-shortest-path.webp" alt="Dezelfde impact map, met één pad groen gemarkeerd: van de roos naar de eerste persoon, naar één impact en naar één pakketje. Alle andere takken zijn vervaagd"> %}
#### Vind de kortste weg

Voer niet de hele map uit. Prioriteer de impacts en deliverables, en zoek de kortste weg naar je doel (het groene pad). De rest van de map laat de opties zien waar je later op terug kunt komen.
{% </example> %}

{% <example img="/images/impact-mapping-questions.webp" alt="Een foto van een met de hand getekende flip-over met de titel Impact Mapping, toegeschreven aan Adzic. Er staat een map op van waarom naar wie naar hoe naar wat, met de vragen: waarom doen we dit, wie kan ons helpen of tegenwerken, hoe verandert hun gedrag, en wat doet het product om de gewenste impacts te ondersteunen. Een tekstballon zegt: voer niet de hele map uit, vind de kortste weg naar je doel"> %}
#### De vragen op een flip-over

Een flip-over met de vier vragen helpt deelnemers tijdens de sessie.
{% </example> %}

### Wat je nodig hebt

- **Op afstand:** een tool voor mindmap-achtige beelden, zoals [Miro](https://www.miro.com), [Mural](https://www.mural.co) of [Coggle](https://coggle.it).
- **In de ruimte:** een groot whiteboard, whiteboardstiften, plakbriefjes en stiften voor de plakbriefjes.

Impact Mapping past meestal in het gebied Waarom van de Discovery-loop.

### Tips voor sessies op afstand

Op afstand faciliteren verschilt niet veel van faciliteren in de ruimte, maar de Product Owner moet het voorlopige doel nog duidelijker voorbereiden.

- Met belanghebbenden en een multidisciplinair team kan het lastig zijn alles in één sessie te verzamelen. Overweeg de praktijk 2 of 3 keer te doen, met tijd ertussen waarin mensen de map bekijken en de gaten vullen.
- Als de facilitator de enige is die de map bijwerkt, wordt die een single point of failure.
- Je hebt waarschijnlijk meer tijd nodig dan in de ruimte.
- Zorg dat iedereen weet hoe je meerdere plakbriefjes tegelijk verplaatst in een grote map.

Zie ook [Tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/).

### Verwante praktijken

[Start At The End](/nl/practice/start-at-the-end/) leidt tot vergelijkbare resultaten. Vergeleken met Start At The End geeft Impact Mapping een dieper begrip van het domein, maar het is lastiger te faciliteren. In het algemeen past Impact Mapping beter als je producten of diensten bouwt, en past Start At The End beter bij organisatieverandering of andere vage inspanningen. Gebruik [How Might We](/nl/practice/hmw/)-vragen om deliverables te zoeken.

{{ <youtube id="pmSS69Dh71Q" title="Impact Mapping for Graphical Strategic Mapping" lang="nl" /> }}

{{ <youtube id="N8fxzeZh4Kc" title="Product development with enterprise DevOps teams" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Impact Mapping met je team, klanten of belanghebbenden.

- [Impact Mapping](https://www.impactmapping.org/) {{ <en /> }}, de website
- [Impact Mapping](https://www.impactmapping.org/book.html) {{ <en /> }}, het boek van Gojko Adzic
- [Facilitation games](https://github.com/impactmapping/open-impact-mapping-workshop/tree/master/facilitation-games) {{ <en /> }} uit de open Impact Mapping-workshop
- [Using Impact Mapping to foster innovation](https://opensource.com/open-organization/17/6/experiment-impact-mapping) {{ <en /> }} op Opensource.com
- [How to apply a design thinking, HCD, UX or any creative process from scratch](https://medium.com/digital-experience-design/how-to-apply-a-design-thinking-hcd-ux-or-any-creative-process-from-scratch-b8786efbf812) {{ <en /> }}, over het Double Diamond-ontwerpmodel
- [Tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/)
