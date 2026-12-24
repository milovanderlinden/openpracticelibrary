---
title: Rapid Value Stream Mapping
template: practice.html
lang: nl
date: '2026-02-05T17:38:10.468000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Maak de doorstroming van begin tot eind snel zichtbaar en meetbaar, om het belangrijkste aangrijpingspunt voor verbetering te vinden
  authors:
  - stevepereira
  - milovanderlinden
  contributors:
  - author: stevepereira
    date: '2026-02-05'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - methods
  - measure
  - insight
  mobiusTag: foundation
  icon: /images/rapid-value-stream-mapping-illustration.webp
  jumbotronAlt: Een getekende rij van zes blauwe plakbriefjes onder een gestippelde pijl die de richting van de doorstroming toont; een donkere balk boven elk briefje toont de werktijd en grijze balken ertussen de wachttijd; één lange rode wachtbalk is omcirkeld, met een pijl omlaag naar een vergrootglas, en een groep mensen staat ernaast
  people: Tot 12
  time: 2 uur de eerste keer; latere mappings 90 minuten of minder
  difficulty: moderate
  participants:
  - Belangrijke belanghebbenden en bijdragers aan de value stream
  - Facilitator
---

## Introductie

Rapid Value Stream Mapping is een snelle variant van [Value Stream Mapping](/practice/vsm-and-mbpm/) {{ <en /> }}. Ze komt uit Flow Engineering, en combineert de sterke kanten van [Event Storming](/nl/practice/event-storming/) en [Metrics-Based Process Mapping](/practice/metrics-based-process-mapping/) {{ <en /> }}. De kaart is eenvoudiger, en het doel is een "goed genoeg" beeld van hoe werk en gegevens stromen, in twee uur of minder.

Ze is gemaakt voor digitale productontwikkeling en IT, en ontworpen voor teams op afstand die werken met videogesprekken en online whiteboards. Waar de traditionele Value Stream Mapping uit fabrieken, vrachtwagens en magazijnen kwam, maakt deze variant het onzichtbare werk van kenniswerkers zichtbaar, wat wat duidelijkheid brengt in onzekere, snel veranderende omgevingen.

Je kunt haar gebruiken voor elke stroom van activiteiten, zoals:

- klanten of nieuwe medewerkers inwerken
- productontwikkeling
- integraties met partners
- overnames van bedrijven
- incidentafhandeling
- verkoop
- marketingcampagnes
- evenementen plannen

## Waarom?

- **Het past in de tijd die je hebt:** het is vaak lastig draagvlak of tijd te krijgen voor uitgebreid in kaart brengen. Deze variant past in tijdvakken die teams nu al aan minder nuttige overleggen besteden.
- **De voordelen van Value Stream Mapping:** gedeeld zicht op het werk, gegevens om besluiten te onderbouwen, en focus op één belangrijke beperking.
- **Snelle resultaten:** alleen al de stroom zichtbaar maken en je richten op verspilling die makkelijk weg te nemen is, verkort de doorlooptijd vaak met zo'n 20%. Met verbeterwerk en automatisering zijn verkortingen van 60 tot 80% in de totale doorlooptijd gebruikelijk voor grote value streams, zoals projecten, productontwikkeling en incidentafhandeling.
- **Deel van een groter geheel:** samen met de andere maps van Flow Engineering, zoals [Outcome Mapping](/nl/practice/outcome-mapping/), brengt het je van een eerste behoefte of doel naar concrete, belegde en gemeten volgende stappen.

## In de praktijk

Het in kaart brengen heeft vijf fases.

{% <stages count={5}> %}
{% <stage img="/images/rapid-value-stream-mapping-select.webp" label="Kies de stroom"> %}
De stroom die er voor je uitkomst het meest toe doet.
{% </stage> %}
{% <stage img="/images/rapid-value-stream-mapping-activities.webp" label="Zet de activiteiten neer"> %}
Werk terug vanaf het eind.
{% </stage> %}
{% <stage img="/images/rapid-value-stream-mapping-timing.webp" label="Voeg tijden toe"> %}
Cyclustijd en wachttijd.
{% </stage> %}
{% <stage img="/images/rapid-value-stream-mapping-data.webp" label="Voeg andere gegevens toe"> %}
Informatie, kwaliteit, tools, frustratie.
{% </stage> %}
{% <stage img="/images/rapid-value-stream-mapping-constraint.webp" label="Markeer de beperking"> %}
Het ene ding dat de stroom het meest beperkt.
{% </stage> %}
{% </stages> %}

### 1. Kies de stroom

Je kunt niet alles in kaart brengen. Kies de reeks werk die er het meest toe doet voor je beoogde uitkomst: wat je wilt bereiken.

- **Veranker het bij de klant.** Vraag: "Wie ontvangt de waarde van deze stroom werk, ten dienste van onze beoogde uitkomst?" Wil je bijvoorbeeld sneller op incidenten reageren, breng dan je stroom voor incidentafhandeling in kaart.
- **Bepaal de grenzen.** Spreek expliciet af waar de stroom begint en eindigt.
- **Beperk de omvang.** Is de stroom te groot, zoals "van idee tot geld", snijd hem dan op. Richt je op het deel waar het knelpunt het meest waarschijnlijk zit.
- **Toets de 5 R's** (van Paula Thrasher). De stroom moet **Recent** zijn (hij gebeurde onlangs), **Real** (hij levert echte bedrijfswaarde), **Reach** hebben (hij loopt helemaal door tot klanten), **Road-tested** zijn (hij is ingeburgerd en draait), en **Representative** (hij is typerend voor de groep).

{% <example img="/images/rapid-value-stream-mapping-work-backward.webp" alt="Een getekende rij van zes blauwe plakbriefjes met een groene vlag onder het laatste, aan het eind van de stroom; een lange pijl erboven wijst van het laatste briefje terug naar het eerste, en onder elk van de andere briefjes een grijs vraagteken"> %}
### 2. Zet de activiteiten neer

Leg vast wat er echt gebeurt, niet wat er *zou moeten* gebeuren. Schrijf voor elke activiteit een korte titel op een eigen plakbriefje, en zet ze neer zodat de hele stroom van begin tot eind zichtbaar is.

- **Werk terug.** Begin aan het eind, waar de klant de waarde krijgt, en blijf vragen: "Wat gebeurt er net hiervoor?" Zo mis je geen vertakkingen en breng je niet alleen het ideale pad in kaart.
- **Gebruik werkwoorden.** Elk briefje beschrijft een handeling, zoals "Code reviewen" of "Artefact uitrollen".
- **Houd het ruw.** Als mensen discussiëren over de volgorde van stappen, noteer het dan als variant en ga verder.
{% </example> %}

{% <example img="/images/rapid-value-stream-mapping-timing-map.webp" alt="Een getekende rij van zes blauwe plakbriefjes met boven elk een donkere balk voor de werktijd en tussen elk paar een balk voor de wachttijd; één lange rode wachtbalk is omcirkeld; rechtsboven staat een stopwatch en een lange lijn eronder overspant de hele stroom"> %}
### 3. Voeg tijden toe

Tijden laten de *stroom* zien: waar de tijd wordt besteed, vergeleken met waar waarde ontstaat. Leg voor elke activiteit twee belangrijke getallen vast: **cyclustijd**, van begin tot eind van de activiteit, en **wachttijd**, de tijd die ze in een wachtrij staat.

- **Gebruik bandbreedtes als mensen vastlopen.** Teams bevriezen vaak als je om exacte getallen vraagt. Vraag naar het beste en het slechtste geval, en dring dan aan op wat het vaakst gebeurt.
- **Bereken de doorlooptijd.** Tel alles op om de totale tijd te laten zien, en het verschil tussen procestijd en totale doorlooptijd.
{% </example> %}

### 4. Voeg andere relevante gegevens toe

Tijd is niet de enige kostenpost. Voeg de context toe die je nodig hebt om de wrijving te begrijpen. Heb je weinig tijd, dan kun je dit later doen.

- **Informatiestroom:** de gegevens en informatie die tussen rollen, teams, tools en systemen bewegen, waaronder goedkeuringen, reviews, overleg en feedbacklussen.
- **Kwaliteit:** het **percentage compleet en accuraat (%C/A)**. Vraag: "Hoe vaak krijgt deze stap werk binnen dat die zonder verduidelijking of reparaties kan gebruiken?"
- **Tools en artefacten:** *waar* het werk gebeurt, zoals een issuetracker, een chattool of spreadsheets. Dat laat het wisselen tussen taken en het overdragen van gegevens zien.
- **Frustratie:** markeer de stappen die het team uitputten, ook als ze snel zijn, bijvoorbeeld met rode stippen.

### 5. Markeer de beperking

Het doel van de kaart is het *belangrijkste* knelpunt te vinden. Door je erop te richten, voorkom je dat je het erger maakt door een stap die al beperkt is te overbelasten, en vermijd je afleiding en te veel onderhanden werk.

- **Focus.** Dring erop aan dat het team het eens wordt over de *ene* grootste factor die de stroom op dit moment beperkt.
- **Mik smal.** Markeer één vertraging of fase. Je kunt later altijd inzoomen of verbreden; te veel tegelijk oppakken brengt de voortgang in gevaar.
- **Schep verwachtingen.** Zonder focus bereik je waarschijnlijk niets. Maak duidelijk dat je andere kansen bewust opzij zet, voor snelle vooruitgang. Als de eerste resultaten binnen zijn, kun je meer oppakken.

Om te handelen naar wat je vindt, ga je dieper in op de oorzaken van de beperking met Dependency Mapping, ontwerp je de stroom opnieuw met Future State Value Stream Mapping, of ga je direct naar een Flow Roadmap. Dat zijn andere maps van Flow Engineering.

{{ <youtube id="j6BszAWckFw" title="How to do Value Stream Mapping - Steve Pereira" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Rapid Value Stream Mapping met je team, klanten of belanghebbenden.

- [The five maps of Flow Engineering](https://itrevolution.com/articles/the-five-maps-of-flow-engineering/) {{ <en /> }} op IT Revolution
- [Value stream management](https://www.infoq.com/articles/value-stream-management/) {{ <en /> }} op InfoQ, met een beschrijving van Rapid Value Stream Mapping
- [Value Stream Mapping](/practice/vsm-and-mbpm/) {{ <en /> }}
- [The Flow Engineering Game](/practice/the-flow-engineering-game/) {{ <en /> }}
