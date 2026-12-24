---
title: North Star Framework
template: practice.html
lang: nl
date: '2022-12-31T13:51:19.781000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Helpt om het eens te worden over het 'waarom' en het overkoepelende doel.
  authors:
  - tdbeattie
  - valyonchev
  - milovanderlinden
  contributors:
  - author: tdbeattie
    date: '2022-12-31'
  - author: valyonchev
    date: '2022-12-31'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - validate
  - measure
  - value
  mobiusTag: discovery
  icon: /images/north-star-framework-illustration.webp
  jumbotronAlt: Links getekende mensen die elk een andere kant op lopen; een pijl leidt naar een groep rechts die samen langs een stippellijn naar een grote gele ster loopt
  people: 5+
  time: 2 uur, of meerdere workshops
  difficulty: hard
  participants:
  - Chief of head of product
  - Productmanagers
  - De productteams
  - Hoofd verkoop
  - Productmarketing
  - Customer success
  - Support
---
## Introductie

Het North Star Framework geeft een product een gedeeld doel. Het team kiest één cruciale metric, de **North Star Metric**: het getal dat de kernwaarde die het product aan zijn klanten levert het best vangt. Sean Ellis bedacht de term.

Rond die metric bepaalt het team een handvol **inputs**: factoren die het kan beïnvloeden en die op hun beurt de North Star aandrijven. Productteams werken aan de inputs. Elke beslissing, over het product of over de delen van de organisatie eromheen zoals support, customer success en marketing, wordt beoordeeld op het waarschijnlijke effect op de metric.

## Waarom?

- **Van strategie naar beslissingen:** het raamwerk vertaalt strategie naar concrete beslissingen over product en organisatie, met een duidelijke, meetbare manier om te zien of ze werken.
- **Op één lijn:** vroeg in discovery zet het teams in de goede richting, en brengt het het team op één lijn met zijn belanghebbenden.
- **Bijsturen:** een team dat zonder North Star werkte, kan haar gebruiken om weer op één lijn te komen.
- **Focus:** met de North Star zichtbaar aan de wand, voor het team en zijn belanghebbenden, is het makkelijker om erop te blijven sturen.

### Een goede North Star Metric

Het North Star-playbook van Amplitude, een analysebedrijf, noemt zeven dingen die een North Star Metric moet zijn:

1. **Ze drukt waarde uit.** Je ziet erin waarom het product belangrijk is voor klanten.
2. **Ze vertegenwoordigt visie en strategie.** De product- en bedrijfsstrategie zijn erin terug te zien.
3. **Ze is een voorlopende indicator van succes.** Ze voorspelt toekomstige resultaten, in plaats van eerdere te rapporteren.
4. **Je kunt erop handelen.** Het team kan iets doen om haar te beïnvloeden.
5. **Ze is begrijpelijk.** Ze is in gewone taal gesteld, die niet-technische partners begrijpen.
6. **Ze is meetbaar.** Je kunt het product zo inrichten dat je haar bijhoudt.
7. **Ze is geen ijdelheidsmetric.** Als ze verandert, kun je erop vertrouwen dat de verandering betekenis heeft. Een ijdelheidsmetric geeft het team een goed gevoel, zonder succes op lange termijn te voorspellen.

Als je metric niet aan alle zeven voldoet, loop je het risico tijd, moeite en geld te steken in werk met weinig impact.

## In de praktijk

{% <example img="/images/north-star-framework-canvas.webp" alt="Een getekend canvas dat je van links naar rechts leest: een accolade met plakbriefjes voor het werk, een kolom van vier kleine staafdiagrammen voor de inputs, een grote gele ster voor de North Star Metric, en een kaart met een stijgende lijn en een hart voor bedrijfsresultaten en klantwaarde. Onderaan loopt een pijl van groen naar blauw" wide={true}> %}
#### Het canvas

Lees het van links naar rechts:

- **Het werk** (de plakbriefjes): de initiatieven en features waar de teams aan werken.
- **Inputs** (de staafdiagrammen): de paar factoren die het werk beïnvloedt, en die de North Star aandrijven.
- **De North Star Metric** (de ster).
- **Bedrijfsresultaten en klantwaarde** (de stijgende lijn en het hart): waar de North Star op middellange tot lange termijn toe leidt.

De pijl onderaan loopt van **voorlopende** naar **achterlopende** indicatoren: hoe verder naar rechts, hoe later je het effect ziet.
{% </example> %}

Voor teams die nieuw zijn met het raamwerk is het vinden van een North Star vaak een tocht langs vier onderwerpen:

{% <stages> %}
{% <stage img="/images/north-star-framework-strategy.webp" label="Strategie"> %}
En de belangrijkste succesmetrics.
{% </stage> %}
{% <stage img="/images/north-star-framework-journey.webp" label="Klantreis"> %}
Momenten van waarde.
{% </stage> %}
{% <stage img="/images/north-star-framework-metrics.webp" label="Metrics"> %}
Vind de voorlopende.
{% </stage> %}
{% <stage img="/images/north-star-framework-link.webp" label="Koppelen"> %}
Werk aan de North Star.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Begrijp de strategie.** Word het eens over de strategie en de belangrijkste succesmetrics.
2. **Begrijp de klantreis.** Vind de belangrijkste momenten waarop waarde voor de klant ontstaat, en waarop de klant die waarde ervaart.
3. **Analyseer de metrics.** Kijk naar de data, ook naar conversiemetrics, om de voorlopende indicatoren voor die belangrijke momenten te vinden. Een ervan wordt je North Star Metric; andere worden inputs.
4. **Bouw het raamwerk.** Koppel de metric en haar inputs aan alle initiatieven, grote features in de backlog, [OKR's](/nl/practice/objectives-key-results-okrs/), enzovoort.
5. **Blijf evalueren.** Controleer regelmatig of de North Star nog aan de zeven punten voldoet. Blijf naar het hele sociotechnische systeem kijken, niet alleen naar het getal.
{% </steps> %}

### Wie je nodig hebt

Het raamwerk brengt de hele organisatie op één lijn met de strategie, dus je hebt veel perspectieven in de ruimte nodig. In elk geval: de chief of head of product, productmanagers, de productteams, het hoofd verkoop, productmarketing, customer success en support.

### Tijd en materialen

- **Tijd:** begrens de tijd. Ervaren teams en facilitators kunnen het in ongeveer twee uur doen. Anderen hebben misschien een paar workshops nodig om het eerst over belangrijke onderwerpen eens te worden.
- **Materialen:** een whiteboard en veel plakbriefjes, of een digitaal whiteboard voor teams op afstand.
- **Data:** heel veel, in de context van de klantreis.

### Verwante praktijken

De North Star werkt goed samen met andere discoverypraktijken, zoals [Impact Mapping](/nl/practice/impact-mapping/), [Service Blueprint](/nl/practice/service-blueprint/), [Emotional Journey](/nl/practice/emotional-journey/) en [OKR's](/nl/practice/objectives-key-results-okrs/).

Als manier om beslissingen te beoordelen helpt ze ook bij het kiezen tussen opties, bijvoorbeeld in een [Design Sprint](/nl/practice/design-sprint/), met een [Impact & Effort Prioritization Matrix](/nl/practice/impact-effort-prioritization-matrix/), of bij [Backlog Refinement](/nl/practice/backlog-refinement/).

## Links die we aanraden

Met deze links duik je dieper in het toepassen van het North Star Framework met je team, klanten of belanghebbenden.

- [The North Star Playbook](https://amplitude.com/books/north-star) {{ <en /> }} van Amplitude, met het oorspronkelijke canvas
- [Amplitude's North Star templates](https://miro.com/app/board/uXjVPf0HwEA=/) {{ <en /> }} op een openbaar Miro-bord
- [North Star Framework articles](https://productfolio.com/northstar-framework/) {{ <en /> }} op ProductFolio
