---
title: Definition of Ready
template: practice.html
lang: nl
date: '2018-08-16T03:38:19+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Gedeelde kennis over wat het betekent dat een werkitem klaar is om aan te beginnen
  authors:
  - mtakane
  - ilaria66
  - milovanderlinden
  contributors:
  - author: mtakane
    date: '2018-08-16'
  - author: ilaria66
    date: '2018-08-16'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - culture
  mobiusTag: foundation
  icon: /images/definition-of-ready-illustration.webp
  jumbotronAlt: Een geel plakbriefje, een backlogitem, gaat door een klembord met vijf afgevinkte punten naar twee mensen van het team, die eraan beginnen
  participants:
  - Product Owner
  - Het team
  area: foundation-culture-and-collaboration
  people: 2+
  time: 15 minuten
  perspectives:
  - facilitation-tips-for-remote-sessions
  difficulty: easy
---

## Introductie

Een Definition of Ready is een korte lijst criteria waaraan een werkitem moet voldoen voordat het team het oppakt en eraan begint. Het team stelt die samen met de Product Owner op, houdt hem bij en houdt zich er zelf aan.

Hij beantwoordt één vraag: weten we genoeg over dit item om te beginnen? Een item dat aan de definitie voldoet, heeft een duidelijk doel en acceptatiecriteria, en is klein genoeg om af te maken. Een item dat er niet aan voldoet, gaat eerst terug voor [refinement](/nl/practice/backlog-refinement/).

{% <example img="/images/definition-of-ready-flow.webp" alt="Een bord met drie kolommen plakbriefjes: backlog, bezig en klaar. Tussen de eerste twee kolommen staat een klembord met een blauwe pijl eronder, de Definition of Ready; tussen de laatste twee een klembord met een oranje pijl, de Definition of Done" wide={true}> %}
#### Ready aan het begin, done aan het eind

De Definition of Ready bewaakt het begin van het werk: wat een item nodig heeft voordat het team het oppakt. Zijn tegenhanger, de [Definition of Done](/nl/practice/definition-of-done/), bewaakt het eind: wat een item nodig heeft voordat het team het af noemt. In de tekening staat de blauwe pijl voor de Definition of Ready en de oranje pijl voor de Definition of Done.
{% </example> %}

## Waarom?

- **Minder verrassingen.** Het team begrijpt het item als het dat oppakt, in plaats van halverwege te ontdekken dat het doel onduidelijk is.
- **Minder scope creep.** Items die aan het begin duidelijk zijn, veranderen minder terwijl het team eraan werkt.
- **Betere gesprekken.** De criteria geven het team en de Product Owner een gedeelde checklist voor [backlog refinement](/nl/practice/backlog-refinement/).
- **Een soepelere doorstroom.** Items blijven niet hangen in bezig, wachtend op antwoorden die eerder gevonden hadden kunnen worden.

## In de praktijk

{% <example img="/images/definition-of-ready-invest.webp" alt="Zes kaarten, één voor elke letter van INVEST: een schakel van een ketting voor independent, een tekstballon voor negotiable, een edelsteen voor valuable, een rekenmachine voor estimable, een klein vierkant naast een groot gestippeld vierkant voor small, en een kolf voor testable" wide={true}> %}
#### Een voorbeeld: INVEST

Elk team schrijft zijn eigen Definition of Ready, maar het helpt om te zien wat andere teams gebruiken. Een team bij AXA PPP Healthcare gebruikte deze:

> User stories voldoen aan de [INVEST](https://en.wikipedia.org/wiki/INVEST_(mnemonic))-criteria {{ <en /> }}:
>
> - **Independent**, onafhankelijk (van alle andere)
> - **Negotiable**, onderhandelbaar (geen vastomlijnd contract voor features)
> - **Valuable**, waardevol
> - **Estimable**, schatbaar (redelijk nauwkeurig)
> - **Small**, klein (zodat het in een iteratie past)
> - **Testable**, testbaar (in principe, ook als er nog geen test voor is)
>
> En ze *moeten acceptatiecriteria hebben*.

Bill Wake introduceerde de INVEST-criteria in [INVEST in Good Stories, and SMART Tasks](https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/) {{ <en /> }}.

<p class="practice-credit">INVEST door Bill Wake; tekening naar een sketchnote van Jordann Gross</p>
{% </example> %}

{% <stages> %}
{% <stage img="/images/definition-of-ready-brainstorm.webp" label="1 · Brainstormen"> %}
Wat moeten we weten voordat we beginnen?
{% </stage> %}
{% <stage img="/images/definition-of-ready-agree.webp" label="2 · Afspreken"> %}
Controleer of iedereen zich eraan kan verbinden.
{% </stage> %}
{% <stage img="/images/definition-of-ready-refine.webp" label="3 · Gebruiken"> %}
Toets items eraan tijdens refinement.
{% </stage> %}
{% <stage img="/images/definition-of-ready-revisit.webp" label="4 · Herzien"> %}
Verbeter hem naarmate het team leert.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Breng het team en de Product Owner bij elkaar,** voor ongeveer een kwartier.
2. **Vraag: wat moeten we over een item weten voordat we eraan beginnen?** Iedereen schrijft ideeën op plakbriefjes: een duidelijk doel, acceptatiecriteria, bekende afhankelijkheden, een ruwe schatting, ontwerpen of gegevens die beschikbaar zijn.
3. **Groepeer en bespreek** de briefjes, en haal dubbele weg. INVEST is een goed vertrekpunt.
4. **Spreek** een korte lijst af waar iedereen zich aan kan verbinden. Controleer dat met Romeins stemmen (iedereen steekt tegelijk een duim omhoog, opzij of omlaag), [Confidence Voting](/nl/practice/confidence-voting/), of een plakbriefje met ieders naam.
5. **Gebruik hem** bij [backlog refinement](/nl/practice/backlog-refinement/) en planning: een item dat niet aan de definitie voldoet, wordt nog niet opgepakt.
6. **Herzie hem** regelmatig, bijvoorbeeld in een [retrospective](/nl/practice/retrospectives/).
{% </steps> %}

### Tips

- **Houd het licht.** De Definition of Ready is een hulpmiddel voor het gesprek, geen poort. Als hij uitgroeit tot een lange lijst van handtekeningen, wacht het team in plaats van te leren door te doen.
- **Laat het hoe open.** Een item is ready als het wat en het waarom duidelijk zijn. Hoe je het bouwt, zoekt het team zelf uit.
- **Streef ernaar hem niet nodig te hebben.** Bill Wake raadt aan te investeren in stories die zo goed zijn dat een formele Definition of Ready overbodig wordt.

### Tips voor werken op afstand

- Het is vrij makkelijk om op afstand een Definition of Ready en een Definition of Done af te spreken.
- Eén persoon kan faciliteren en opschrijven wat iedereen inbrengt, of iedereen kan er samen aan schrijven.
- Gebruik een virtueel whiteboard, en technieken als Romeins stemmen of een plakbriefje met je naam toevoegen, om consensus te bereiken. Zie ook de [tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/).

## Links die we aanraden

Met deze links duik je dieper in het toepassen van de Definition of Ready met je team, klanten of belanghebbenden.

- [INVEST in Good Stories, and SMART Tasks](https://xp123.com/articles/invest-in-good-stories-and-smart-tasks/) {{ <en /> }}, van Bill Wake
- [INVEST op Wikipedia](https://en.wikipedia.org/wiki/INVEST_(mnemonic)) {{ <en /> }}
- [Definition of Done](/nl/practice/definition-of-done/)
- [Backlog Refinement](/nl/practice/backlog-refinement/)
- [Tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/)
