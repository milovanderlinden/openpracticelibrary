---
title: Domain Storytelling
template: practice.html
lang: nl
date: '2018-11-07T20:41:32.665000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Leer de taal van het domein. Praat over eisen. Vertel domeinverhalen.
  authors:
  - hofstef
  - sherl0cks
  - milovanderlinden
  contributors:
  - author: hofstef
    date: '2018-11-07'
  - author: sherl0cks
    date: '2018-11-07'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - validate
  - ideate
  mobiusTag: discovery
  icon: /images/domain-storytelling-illustration.webp
  jumbotronAlt: Een domeinexpert met een tekstballon vertelt een verhaal. Een moderator in het rood tekent het op een bord als pictogrammen, mensen, een tekstballon, een document en een laptop, verbonden door pijlen met oranje volgnummers
  participants:
  - moderator
  - domeinexperts
  - ontwikkelaars
  - Product Owner
  - business analisten
  area: discovery-loop-outcomes
  people: 2-20
  time: 10-30 min per domeinverhaal
  perspectives:
  - domain-driven-design
  difficulty: moderate
---

## Introductie

Domain Storytelling is een workshopvorm die mensen helpt te begrijpen hoe andere mensen en softwaresystemen samenwerken. Je kunt het gebruiken om te analyseren hoe een bedrijfsproces vandaag werkt, of hoe het in de toekomst zou moeten werken. Stefan Hofer en Henning Schwentner ontwikkelden de methode, en beschrijven haar in hun boek *[Domain Storytelling](https://domainstorytelling.org/book)* {{ <en /> }}.

De workshop wordt gedragen door domeinexperts. Zij vertellen typische voorbeelden van hoe ze werken: dat zijn de *domeinverhalen*. Terwijl ze praten, legt een moderator elk verhaal vast in een eenvoudige beeldtaal van pictogrammen, zodat de experts meteen zien of de moderator hen goed begrepen heeft. De moderator leidt de experts met vragen: *wie* doet *wat*, *waarmee*, en *waarom*?

{% <example img="/images/domain-storytelling-story.webp" alt="Een domeinverhaal getekend in pictogrammen. Links een klant, in het midden een kassamedewerker, rechts een laptop voor het kaartsysteem. Tekstballonnen, twee documenten voor de zaalplattegrond en een informatiebord voor het reserveringsnummer liggen ertussen, verbonden door pijlen. Oranje markeringen op de pijlen geven de volgorde van de zinnen aan" wide={true}> %}
#### Een domeinverhaal: bioscoopkaartjes reserveren

1. De klant vraagt de kassamedewerker om een reservering: film, tijd en aantal stoelen.
2. De kassamedewerker zoekt vrije stoelen in de zaalplattegrond van het kaartsysteem.
3. De kassamedewerker raadt de klant vrije stoelen aan.
4. De klant bevestigt de aangeboden stoelen aan de kassamedewerker.
5. De kassamedewerker markeert de stoelen als gereserveerd in de zaalplattegrond.
6. Het kaartsysteem maakt een reserveringsnummer aan.
7. De kassamedewerker geeft de klant het reserveringsnummer.

Mensen en systemen zijn *actoren*. De tekstballonnen, documenten en het informatiebord zijn *werkobjecten*. Elke pijl is een *activiteit*, en de oranje markeringen geven de volgorde van de zinnen.
{% </example> %}

Een domeinverhaal beschrijft *één concreet voorbeeld*. Het laat zien wat er *werkelijk* gebeurt, in plaats van alles wat er *mogelijk* zou kunnen gebeuren. Na een paar verhalen kunnen de deelnemers praten over de mensen, activiteiten, hulpmiddelen, werkobjecten en gebeurtenissen in het domein. Het gesprek dat met Domain Storytelling begint, gaat vaak verder met [User Story Mapping](/nl/practice/user-story-mapping/), [Example Mapping](/nl/practice/example-mapping/) of [Event Storming](/nl/practice/event-storming/).

## Waarom?

- **Leer een nieuw domein kennen** en pik de taal ervan op, het begin van [begrijpelijke taal](/nl/practice/ubiquitous-language/).
- **Haal eisen op** bij de mensen die het werk doen.
- **Overbrug kloven** tussen afdelingen die alleen hun eigen deel van een proces kennen.
- **Vind grenzen** voor (micro)services of bounded contexts, zoals in [Domain Driven Design](/nl/blog/domain-driven-design/).
- **Laat de verandering zien.** Maak zichtbaar hoe nieuwe software de huidige bedrijfsprocessen zal veranderen.

## In de praktijk

{% <stages count={5}> %}
{% <stage img="/images/domain-storytelling-example.webp" label="1 · Kies een voorbeeld"> %}
Eén concreet, typisch geval.
{% </stage> %}
{% <stage img="/images/domain-storytelling-questions.webp" label="2 · Vraag"> %}
Wie doet wat, waarmee, waarom?
{% </stage> %}
{% <stage img="/images/domain-storytelling-draw.webp" label="3 · Teken terwijl je luistert"> %}
Eén zin tegelijk.
{% </stage> %}
{% <stage img="/images/domain-storytelling-check.webp" label="4 · Controleer"> %}
De experts bevestigen het verhaal.
{% </stage> %}
{% <stage img="/images/domain-storytelling-next.webp" label="5 · Ga verder"> %}
Gebruik het in de volgende praktijk.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Kies een concreet voorbeeld.** Vraag de domeinexperts om een typisch geval uit hun werk, niet om elke variant. Elk verhaal duurt 10 tot 30 minuten.
2. **Vraag wie wat doet, waarmee, en waarom.** De moderator leidt de experts stap voor stap door het verhaal.
3. **Teken terwijl je luistert.** Leg elke zin vast als actor, activiteit en werkobject, en nummer de zinnen op volgorde.
4. **Controleer bij de experts.** Omdat ze het beeld zien groeien, verbeteren de experts misverstanden meteen. Vertel het afgeronde verhaal na aan de hand van het beeld om het te bevestigen.
5. **Vertel het volgende verhaal, en ga verder.** Gebruik na een paar verhalen wat je hebt geleerd in eisen, user stories, of het ontwerp van services en bounded contexts.
{% </steps> %}

### Pas het aan je doel aan

Domain Storytelling is veelzijdig. Pas het faciliteren aan op wat je wilt leren:

- **Het detailniveau.** Een *big picture* van een heel proces, of een gedetailleerde workflow.
- **De tijd.** Het proces zoals het vandaag werkt, of hoe het met nieuwe software zou moeten werken.
- **Het aantal deelnemers.** Van een tweetal tot een groep van ongeveer 20.
- **De hulpmiddelen.** Pen en papier, plakbriefjes op een wand, of een digitale modelleertool zoals [Egon.io](https://egon.io/) {{ <en /> }}, een gratis tool van de bedenkers van de methode.

## Media

{{ <youtube id="63ck9AjH9O8" title="Domain Storytelling Overview with Red Hat Open Innovation Labs" lang="nl" /> }}

<p class="practice-credit">Het bioscoopvoorbeeld is opnieuw getekend naar het voorbeeld op domainstorytelling.org van Stefan Hofer en Henning Schwentner.</p>

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Domain Storytelling met je team, klanten of belanghebbenden.

- [Domain Storytelling](https://domainstorytelling.org/) {{ <en /> }}, de website over de methode, met trainingen en artikelen
- [Quick start guide](https://domainstorytelling.org/quick-start-guide) {{ <en /> }}
- [Domain Storytelling: A Collaborative, Visual, and Agile Way to Build Domain-Driven Software](https://domainstorytelling.org/book) {{ <en /> }} van Stefan Hofer en Henning Schwentner, Addison-Wesley, 2022
- [Egon.io](https://egon.io/) {{ <en /> }}, een gratis modelleertool voor domeinverhalen
- [Awesome Domain Storytelling](https://github.com/hofstef/awesome-domain-storytelling) {{ <en /> }}, een samengestelde lijst met bronnen
- [User Story Mapping](/nl/practice/user-story-mapping/), [Event Storming](/nl/practice/event-storming/) en [Domain Driven Design](/nl/blog/domain-driven-design/)
