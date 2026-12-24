---
title: Design of Experiments
template: practice.html
lang: nl
date: '2018-11-08T15:37:34.730000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Leer snel, beweeg nog sneller
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-11-08'
  - author: milovanderlinden
    date: '2026-12-24'
  tags: []
  mobiusTag: options
  icon: /images/design-of-experiments-illustration.webp
  participants:
  - Productmanager/Product Owner
  - UX-ontwerp
  - teamleden
  - mensen uit de business
  area: options
  people: 2+
  time: 60+ min
  perspectives:
  - product-ownership
  difficulty: hard
  jumbotronAlt: Een kaart met een hypothese leidt naar drie reageerbuisjes en een kolf, en verder naar een gele cirkel met een vinkje, wat er geleerd is
---

## Introductie

Elk idee voor een nieuw product, een nieuwe dienst of feature begint als een aanname: we geloven dat deze verandering dingen beter maakt, voor groei, omzet of de ervaring van de gebruiker. Traditionele aanpakken zetten in op een analyse van het rendement op de investering, wat nog meer aannames toevoegt.

Design of Experiments kiest een andere route. Het zet ideeën, hypotheses en aannames om in een duidelijke reeks experimenten die het team kan uitvoeren om zo vroeg mogelijk te ontdekken of ze kloppen. Elk experiment is zo ontworpen dat het team er iets van leert.

{% <example img="/images/design-of-experiments-loop.webp" alt="Een lus van drie cirkels rond een gele gloeilamp, het idee: een blauw tandwiel voor bouwen, een oranje stijgende lijn voor meten, en een groene ronde pijl voor leren, met pijlen van bouwen naar meten naar leren en terug naar bouwen" wide={true}> %}
#### Bouwen, meten, leren

Met Design of Experiments doorloopt een team de Build-Measure-Learn-lus uit [Lean Startup](https://en.wikipedia.org/wiki/Lean_startup) {{ <en /> }}. Elke ronde van de lus beantwoordt één vraag. Sommige experimenten blijven open tot het team bewijs uit de echte wereld heeft, bijvoorbeeld uit een [split test](/practice/split-testing-a-b-testing/) {{ <en /> }}.
{% </example> %}

## Waarom?

- **Snel leren, met weinig risico.** Kleine, veilige experimenten brengen een oplossing verder zonder alles op één idee in te zetten.
- **Het product snel laten groeien.** De resultaten laten zien welke richting je daarna kiest, of wanneer je moet bijsturen.
- **Innovatie stimuleren,** in bestaande producten en in nieuwe.
- **Autonomie met afstemming.** Teams maken de intentie van het leiderschap waar door kleine weddenschappen te plaatsen, in plaats van op een groot besluit te wachten.

## In de praktijk

{% <stages> %}
{% <stage img="/images/design-of-experiments-hypothesis.webp" label="1 · Hypothese"> %}
Schrijf op wat je gelooft.
{% </stage> %}
{% <stage img="/images/design-of-experiments-design.webp" label="2 · Ontwerp"> %}
Bepaal de toestanden, de slaaggrens en de metingen.
{% </stage> %}
{% <stage img="/images/design-of-experiments-run.webp" label="3 · Uitvoeren"> %}
Breng de verandering aan en verzamel gegevens.
{% </stage> %}
{% <stage img="/images/design-of-experiments-learn.webp" label="4 · Leren"> %}
Analyseer, besluit, ontwerp het volgende.
{% </stage> %}
{% </stages> %}

Een experiment verandert meestal maar een klein deel van het product of de dienst, om te zien hoe die verandering je doelen beïnvloedt, je [target outcomes](/nl/practice/target-outcomes/). Eén idee kan meer dan één experiment nodig hebben: het aantal hangt af van wat je wilt leren en hoeveel afzonderlijke veranderingen je aanbrengt.

{% <example img="/images/design-of-experiments-card.webp" alt="Een experimentkaart met zeven rijen, elk met een eigen kleur en pictogram: een gloeilamp voor de hypothese, een klok voor de huidige toestand, een roos voor de doeltoestand, een waarschuwingsbord voor de obstakels, een groen vinkje voor geslaagd, een stijgende lijn voor de metingen, en een ronde pijl voor wat je leert" wide={true}> %}
#### Ontwerp het experiment

De vorm maakt niet veel uit; er zijn veel canvassen, zoals het [Experiment Canvas](/practice/experiment-canvas/) {{ <en /> }}. Waar het om gaat, is de inhoud. Een goed experiment heeft minstens:

- **Hypothese:** één zin, vaak met een aanname.
- **Huidige toestand:** de situatie nu, zo meetbaar mogelijk.
- **Doeltoestand:** wat je probeert te bereiken, zo meetbaar mogelijk.
- **Obstakels:** wat je kan tegenhouden om het doel te bereiken, of storing en ruis toevoegt.
- **Geslaagd:** wat telt als een positief resultaat. Misschien haal je het doel niet; welke verandering is groot genoeg om de hypothese te bevestigen?
- **Metingen:** hoe je de voortgang meet.
- **Lessen:** leg altijd de uitkomst vast en wat je hebt geleerd. Idealiter leidt dat tot nieuwe, betere experimenten.

Een voorbeeld voor een webwinkel: *we geloven dat het tonen van de leverdatum op de productpagina meer bezoekers laat kopen.* Nu plaatst 2,0% van de bezoekers van een productpagina een bestelling; het doel is 2,5%. Verkeer rond de feestdagen en een lopende marketingcampagne kunnen ruis toevoegen. Het experiment slaagt bij 2,3% of meer, als het verschil na twee weken statistisch significant is. De meting is het aantal bestellingen per bezoek aan een productpagina, in een A/B-test waarin de helft van de bezoekers de datum ziet.
{% </example> %}

{% <steps> %}
1. **Verzamel de ideeën, hypotheses en aannames** die het meest tellen, bijvoorbeeld uit [Event Storming](/nl/practice/event-storming/), [empathy maps](/practice/empathy-mapping/) {{ <en /> }} of gebruikersonderzoek, geformuleerd als [How Might We](/nl/practice/hmw/)-vragen.
2. **Prioriteer** ze, bijvoorbeeld met een [Impact-Effort](/practice/impact-effort-prioritization-matrix/) {{ <en /> }}- of [How-Now-Wow](/nl/practice/how-now-wow-prioritization-matrix/)-matrix. Je kunt maar zoveel experimenten doen in de tijd die je hebt.
3. **Ontwerp een experiment** voor elk ervan, met de details hierboven. Bepaal vooraf hoe je de uitkomst meet en de gegevens verzamelt: de kwaliteit van de conclusies hangt ervan af.
4. **Voer het uit.** Bouw de verandering, volg haar en meet haar.
5. **Analyseer de resultaten.** Soms is er een duidelijk geslaagd of mislukt; vaker heb je statistiek nodig om te zien of de verandering een [significant](https://en.wikipedia.org/wiki/Statistical_significance) {{ <en /> }} verschil in de uitkomst veroorzaakte.
6. **Besluit wat de volgende stap is:** doorzetten, bijsturen of een vervolgexperiment ontwerpen.
{% </steps> %}

{% <example img="/images/design-of-experiments-results.webp" alt="Drie resultaatkaarten. Een stijgende lijn met een groen vinkje; een vlakke lijn met een rood kruis; en een zigzaglijn met een grijs vraagteken" wide={true}> %}
#### Wat een experiment geslaagd maakt

In de tekening: een bevestigde hypothese (de stijgende lijn), een verworpen hypothese (de vlakke lijn), en een onduidelijk resultaat uit gegevens met veel ruis (de zigzag). Een geslaagd experiment is niet een experiment dat je gelijk geeft. Het is een experiment dat geldige, betrouwbare gegevens oplevert en een duidelijke, statistisch significante conclusie. Van een verworpen hypothese leer je evenveel als van een bevestigde; van gegevens met veel ruis leer je weinig, dus ontwerp het experiment zo dat je uitkomsten vermijdt die te dubbelzinnig zijn om te beoordelen.
{% </example> %}

### Combineer het met andere praktijken

Design of Experiments is niets zonder uitvoering, dus het werkt het best samen met andere praktijken.

{% <example img="/images/design-of-eperiments.webp" alt="Foto: een met de hand getekende stroom op papier. Event Storming, empathy maps, gebruikersonderzoek en andere praktijken leiden naar How Might We-vragen, en verder naar Design of Experiments. Eén pad gaat via lightning talks, prototypen en gebruikerstests naar de beste een tot drie ideeën, en een beslissing: ja gaat naar de kolom to do van de backlog, nee gaat terug. Het andere pad bouwt de beste een of twee ideeën, die verdergaan naar A/B-tests en gebruikerstests"> %}
#### Van idee naar productie

- **Eerst een prototype.** Experimenten worden vaak eerst als prototype uitgevoerd en met gebruikers getest via [usability testing](/nl/practice/usability-testing/). Zo leer je voordat er één regel code is geschreven.
- **Dan testen in productie.** Experimenten in productie zijn de ultieme toets, omdat ze rusten op echte gegevens en echte handelingen van klanten. [A/B testing](/practice/split-testing-a-b-testing/) {{ <en /> }} en [multivariate testing](/practice/split-testing-multivari-testing/) {{ <en /> }} zijn goede partners.
- **Trechter ze.** Vaak gaat een reeks experimenten eerst door prototypen en gebruikersonderzoek, en gaan alleen de geslaagde door naar productie voor split testing.
{% </example> %}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Design of Experiments met je team, klanten of belanghebbenden.

- [Experiment Canvas](/practice/experiment-canvas/) {{ <en /> }} en het [Miro-template voor het Experiment Canvas](https://miro.com/miroverse/the-experiment-canvas/) {{ <en /> }}
- [Experiment tracker](https://leanchange.org/wp-content/uploads/2015/09/Lean-Change-Management-Experiment-Tracker-1.0.pdf) {{ <en /> }} van Lean Change Management (pdf)
- [Split Testing: A/B Testing](/practice/split-testing-a-b-testing/) {{ <en /> }}
- [Split Testing: Multivariate Testing](/practice/split-testing-multivari-testing/) {{ <en /> }}
- [Design of Experiments from a Lean Six Sigma perspective](https://www.moresteam.com/toolbox/design-of-experiments.cfm) {{ <en /> }}
- [Design of experiments op Wikipedia](https://en.wikipedia.org/wiki/Design_of_experiments) {{ <en /> }}
- [How to Measure Anything: Finding the Value of "Intangibles" in Business](https://www.howtomeasureanything.com/) {{ <en /> }}, van Douglas Hubbard
