---
title: Kanban Picture
template: practice.html
lang: nl
date: '2019-10-15T18:32:07.285000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-24'
  participants:
  - Deliveryteam
  - Service Delivery Manager
  - Belanghebbenden
  people: 3+
  difficulty: easy
  time: 15 minuten
  subtitle: De Kanban Picture stelt een "werkdynamiek" voor aan teams die beginnen met de Kanban-methode.
  authors:
  - andresuman
  - milovanderlinden
  contributors:
  - author: andresuman
    date: '2019-10-15'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - delivery
  jumbotronAlt: Een wit Kanbanbord met vijf kolommen gekleurde beschreven plakbriefjes, twee slagbomen boven de middelste kolommen, en een oranje pijl langs de onderkant die eindigt in een groen vinkje
  area: delivery-deliver
  icon: /images/kanban-picture-illustration.webp
  mobiusTag: delivery
---
## Introductie

De Kanban Picture is één afbeelding die uitlegt hoe je begint met werken volgens de Kanban-methode. Ze toont een eenvoudige "werkdynamiek" op één bord: de kolommen van een workflow, de limieten voor onderhanden werk, de overleggen, en de metrics. Teams die nieuw zijn met Kanban kunnen haar gebruiken om de methode uit te leggen, en als startpunt voor hun eigen bord.

{% <example img="/images/kanban-picture-english.webp" alt="De Kanban Picture 2.1 van Andre Suman, in het Engels: een donker bord met de kolommen Backlog, To Dev, Dev, To Test, Test, Done en Demo, en WIP-limieten van 4, 4, 2 en 2. Emoji markeren de onderdelen: een rat, hond, olifant en kameel voor het functionele item, een bruid en een ring voor de toezegging, een brandende luipaard voor de class of service, een microfoon voor het dagelijkse Kanbanoverleg, een pakketje voor de throughput, een televisie voor de demo, wekkers voor start en stop van de doorlooptijd, en een pijl in één richting. Onder het bord: retrospectives elke 2 tot 3 weken, expliciete procesafspraken, CFD en SDM" wide={true}> %}
#### De Kanban Picture

De Kanban Picture (versie 2.1, in het Engels) van Andre Suman. Elk onderdeel op het bord wordt hieronder uitgelegd. Meer achtergrond staat op de [Kanban Picture-pagina](https://andresuman.com/kanban-picture/) {{ <en /> }} van de auteur, en de afbeelding is ook beschikbaar in het Portugees, Spaans, Duits en Frans.

*Kanban Picture © Andre Suman. Vrij te gebruiken met bronvermelding, de afbeelding mag niet aangepast worden.*
{% </example> %}

## Waarom?

- **Eenvoudig.** Eén afbeelding legt de belangrijkste ideeën van de Kanban-methode uit, zonder lange training.
- **Goed te onthouden.** De afbeelding gebruikt grappige metaforen, zoals dieren van verschillende groottes en een bruiloft, die mensen onthouden.
- **Een startpunt.** Het bord, de limieten en de overleggen geven een nieuw team een concrete manier van werken om mee te beginnen en te verbeteren.

## In de praktijk

De afbeelding combineert deze onderdelen. Leg ze uit aan het team, en spreek samen af met welke je begint.

{% <stages count={3}> %}
{% <stage img="/images/kanban-picture-functional-item.webp" label="Functioneel item"> %}
Elke kaart levert waarde. Vermijd items die veel te klein of veel te groot zijn.
{% </stage> %}
{% <stage img="/images/kanban-picture-replenishment.webp" label="Aanvullen"> %}
Begrijp de vraag, en trek nieuw werk naar binnen.
{% </stage> %}
{% <stage img="/images/kanban-picture-commitment.webp" label="Toezegging"> %}
Het punt waarop een optie werk wordt dat het team heeft toegezegd te leveren.
{% </stage> %}
{% <stage img="/images/kanban-picture-class-of-service.webp" label="Class of service"> %}
Hoe een item behandeld wordt, op basis van de kosten van vertraging.
{% </stage> %}
{% <stage img="/images/kanban-picture-kanban-meeting.webp" label="Kanbanoverleg"> %}
Elke dag langs het bord, van rechts naar links.
{% </stage> %}
{% <stage img="/images/kanban-picture-wip-limit.webp" label="WIP-limiet"> %}
Een maximumaantal items per kolom.
{% </stage> %}
{% <stage img="/images/kanban-picture-one-way.webp" label="Eén richting"> %}
Kaarten gaan alleen vooruit.
{% </stage> %}
{% <stage img="/images/kanban-picture-lead-time.webp" label="Doorlooptijd"> %}
De klok start bij de toezegging en stopt bij de levering.
{% </stage> %}
{% <stage img="/images/kanban-picture-throughput.webp" label="Throughput"> %}
Het aantal geleverde items in een periode.
{% </stage> %}
{% <stage img="/images/kanban-picture-demo.webp" label="Demo"> %}
Laat het afgeronde werk aan de belanghebbenden zien.
{% </stage> %}
{% <stage img="/images/kanban-picture-retrospective.webp" label="Retrospective"> %}
Kijk regelmatig terug, en verbeter.
{% </stage> %}
{% <stage img="/images/kanban-picture-explicit-policies.webp" label="Expliciete afspraken"> %}
De regels voor hoe je werkt, zichtbaar voor iedereen.
{% </stage> %}
{% </stages> %}

De tekeningen gebruiken dezelfde emoji als de Kanban Picture, uit [Noto Emoji](https://github.com/googlefonts/noto-emoji) {{ <en /> }} van Google (Apache License 2.0).

### Het werk

- **Functioneel item.** "Tussen honden en kamelen zijn het allemaal dieren. Ratten en olifanten moet je vermijden." Items verschillen in grootte, maar vermijd de uitersten. Een functioneel item levert waarde op: elke kaart op het bord is een levering van waarde die de business merkt. Als je een hond wilt, levert alleen een poot, een staart of een kop geen waarde op.
- **Aanvullen** (replenishment) is de vraag begrijpen en kiezen wat je als volgende naar binnen trekt. Kanban is een pullsysteem. Vaak aanvullen is wendbaarder; aanvullen op verzoek is het wendbaarst.
- **Toezegging** (commitment) is de grens tussen opties (stroomopwaarts) en werk dat het team heeft toegezegd te leveren (stroomafwaarts). Het is als een bruiloft: na het punt van toezegging wil je het item niet meer opgeven, al kan het gebeuren. Hier start de klok van de doorlooptijd.
- **Class of service.** Een class of service is gebaseerd op de kosten van vertraging, en bepaalt hoe een item van die soort behandeld wordt. Een "brandende tijger" (spoed) gaat voor de andere dieren (standaard). De meest voorkomende classes of service zijn standaard, spoed, vaste datum en ontastbaar.

### De flow

- **Kanbanoverleg.** "Stop met beginnen, begin met afmaken!" Het dagelijkse overleg loopt de kaarten door van rechts (het dichtst bij af) naar links (het laatst begonnen). "Vraag het de kaarten, niet de mensen": wat kunnen we doen om dit item af te maken?
- **WIP-limiet.** Beperk het onderhanden werk. De getallen boven de kolommen zijn het maximumaantal items in die stap van de workflow. Limieten helpen het team werk af te maken, en leiden tot belangrijke gesprekken.
- **Eén richting.** Schuif kaarten niet terug. Een item stroomt door als het werk in elke stap af is. Moet er iets gecorrigeerd worden, houd het item dan in dezelfde kolom en markeer het als geblokkeerd. Richt je op afmaken.
- **Blokkades.** Voeg geen kolom toe voor geblokkeerde items. Geblokkeerd zijn is een toestand van een item in een kolom, geen stap in de workflow.
- **Af en demo.** Als het werk af is, laat het team het resultaat zien aan de belanghebbenden, in kleine porties over één onderwerp of op verzoek.

### Verbeteren

- **Retrospectives.** Evalueer het werk regelmatig (de afbeelding stelt elke twee tot drie weken voor), analyseer de metrics en zoek naar manieren om te verbeteren.
- **Expliciete afspraken.** Afspraken zijn de regels voor hoe je werkt. Stel ze samen op, en hang ze op waar iedereen ze kan zien. Voorbeelden zijn criteria om werk op te pakken, WIP-limieten en de dag van de week waarop je uitrolt.
- **Service Delivery Manager (SDM).** Een voorgestelde rol om de flow te sturen. De SDM pakt blokkades aan, verzamelt de metrics en helpt het team de flow te verbeteren.

{% <example img="/images/kanban-picture-metrics.webp" alt="Een cumulatief stroomdiagram op een licht raster met groene, blauwe en gele banden die van links naar rechts stijgen, een oranje lijn met een stip aan elk eind dwars over de blauwe band, een oranje kalender met een klok en een oranje pakketje"> %}
#### Metrics

- **Throughput** (het pakketje): het aantal geleverde items in een periode, meestal een week.
- **Doorlooptijd** (de kalender met een klok): de klok start bij het punt van toezegging en stopt als het item geleverd is. Het aantal kalenderdagen daartussen is de doorlooptijd.
- **Cumulatief stroomdiagram (CFD)**: laat de vraag zien, het onderhanden werk, de geschatte gemiddelde doorlooptijd (de oranje lijn) en het leveringstempo.

Om deze metrics te verzamelen, heb je alleen de begin- en einddatum van elk item nodig. Tel daarna hoeveel items er elke dag in elke kolom staan.
{% </example> %}

## Links die we aanraden

- [Kanban Picture](https://andresuman.com/kanban-picture/) {{ <en /> }} van Andre Suman
- [Kanban](/nl/practice/kanban/) en [Kanban Priorities](/nl/practice/kanban-priorities/) in de Open Practice Library
- [Retrospectives](/nl/practice/retrospectives/)
