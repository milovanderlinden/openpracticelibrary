---
title: Event Storming
template: practice.html
lang: nl
date: '2017-04-20T05:00:00+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Een snelle, interactieve aanpak om bedrijfsprocessen te ontdekken en te ontwerpen, met modellen van hoge kwaliteit als resultaat
  authors:
  - mtakane
  - tdbeattie
  - sudhakarau1
  - sandraarps
  - adamclark
  - milovanderlinden
  contributors:
  - author: mtakane
    date: '2017-04-20'
  - author: tdbeattie
    date: '2017-04-20'
  - author: sudhakarau1
    date: '2017-04-20'
  - author: sandraarps
    date: '2017-04-20'
  - author: adamclark
    date: '2017-04-20'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - value
  mobiusTag: discovery
  icon: /images/event-storming-illustration.webp
  jumbotronAlt: Een getekende papieren wand met een rij oranje plakbriefjes langs een gestippelde tijdlijn. Daarboven blauwe, paarse, groene en kleine gele briefjes, en een roze ruit. Daaronder twee grote gele briefjes, elk binnen een gestippelde grens
  participants:
  - Facilitator
  - Product Owner
  - UX-ontwerp
  - Analisten
  - Ontwikkelaars
  - Testers
  - Security
  - Operations / infrastructuur
  area: discovery-loop-outcomes
  people: 5+
  time: ~6 uur, pauzes niet meegerekend
  perspectives:
  - domain-driven-design
  - facilitation-tips-for-remote-sessions
  difficulty: hard
---

## Introductie

Event Storming is een snelle, interactieve manier om samen bedrijfsprocessen te ontdekken en te ontwerpen. Alberto Brandolini [introduceerde het in 2013 in een blogpost](http://ziobrando.blogspot.com/2013/11/introducing-event-storming.html) {{ <en /> }}. Mensen uit de business en uit IT staan samen aan een lange wand en brengen met plakbriefjes alles in kaart wat er in een proces gebeurt, als events op een tijdlijn.

Aan het eind van een event storm heb je:

- Een gedeeld begrip van het bedrijfsproces dat je bouwt, met daarin:
  - welke stappen binnen de scope vallen en welke erbuiten;
  - de gebruikers die bij het proces betrokken zijn;
  - een eerste lijst van de schermen voor het proces;
  - een eerste lijst van [aggregates](https://martinfowler.com/bliki/DDD_Aggregate.html) {{ <en /> }}: groepen objecten die bij elkaar horen en samen veranderen.
- Een fysiek model aan de wand, dat je daarna naar een digitale vorm kunt overzetten.

{% <example img="/images/event-storming-key.webp" alt="Acht plakbriefjes, elk met een wit symbool: een oranje briefje met een bliksemschicht, een blauw briefje met een uitroepteken, een klein geel briefje met een persoon, een breed geel briefje met een doos, een paars briefje met een tandwiel, een groen briefje met een scherm, een breed roze briefje met een stekker, en een magenta briefje op zijn punt gedraaid met een vraagteken" wide={true}> %}
#### De kleuren

Elk soort plakbriefje heeft een eigen kleur:

- **Events** (oranje): iets dat gebeurd is en waar de business om geeft, in de verleden tijd geschreven, zoals "kaartje gekocht".
- **Commands** (blauw): een actie of beslissing die een event veroorzaakt, zoals "koop kaartje".
- **Actoren** (klein geel): de persoon die het command geeft.
- **Aggregates** (groot geel): het ding dat het command ontvangt en het event voortbrengt.
- **Policies** (paars): regels die op een event reageren met een nieuw command: "telkens als dit gebeurt, doe dat".
- **Read models** (groen): de informatie die iemand nodig heeft om een beslissing te nemen.
- **Externe systemen** (groot roze): diensten buiten je eigen systeem, zoals een betaalprovider.
- **Hot spots** (magenta, op de punt gedraaid): vragen, pijnpunten, aannames en onenigheid.
{% </example> %}

{% <example img="/images/eventstorm-key.webp" alt="Een foto van vier met de hand gemaakte posters aan een wand die de legenda van een event storm uitleggen: vragen, commands, actoren, events, externe systemen en read models, elk met plakbriefjes in de bijbehorende kleur"> %}
#### Hang de legenda aan de wand

Hang een legenda naast de wand, zoals deze met de hand gemaakte posters, zodat iedereen tijdens het werk kan zien wat elke kleur betekent.
{% </example> %}

## Waarom?

- **Het is snel, en leuk.** Het is veel sneller dan traditioneel procesmodelleren, en je zult verbaasd zijn hoeveel je in korte tijd voor elkaar krijgt.
- **Het bouwt een gedeelde taal.** Business en IT beschrijven het proces in dezelfde woorden.
- **Het bepaalt de scope.** Het laat duidelijk zien waar de grenzen van het proces en de oplossing liggen.
- **Het is iteratief.** Facilitators kunnen sessie na sessie detail toevoegen zonder mensen te overweldigen, per sessie kiezen wie er meedoet, en mensen pauzes geven. Een event storm is vermoeiend.
- **Het stelt de belangrijke vragen vroeg.** Vragen over de klantreis komen aan het begin van de ideeën naar boven, niet tijdens het bouwen.
- **Het laat het grote geheel zien.** Technische details krijgen een plek in de context van het bedrijfsproces.
- **Het geeft [Domain Driven Design](/nl/blog/domain-driven-design/) een vliegende start.** De aggregates en grenzen die je vindt zijn een goed vertrekpunt voor het ontwerp van het systeem.

## In de praktijk

{% <stages count={5}> %}
{% <stage img="/images/event-storming-explore.webp" label="Verkennen"> %}
Alle deelnemers schrijven de events die ze kennen op oranje briefjes en plakken ze op de wand.
{% </stage> %}
{% <stage img="/images/event-storming-timeline.webp" label="Tijdlijn"> %}
Zet de events op volgorde en haal dubbele weg. Begin met het happy path.
{% </stage> %}
{% <stage img="/images/event-storming-hotspots.webp" label="Hot spots"> %}
Markeer vragen, problemen en onenigheid met een hot spot.
{% </stage> %}
{% <stage img="/images/event-storming-commands.webp" label="Commands en actoren"> %}
Voeg toe wie wat doet om elk event te veroorzaken, en welke gegevens daarvoor nodig zijn.
{% </stage> %}
{% <stage img="/images/event-storming-aggregates.webp" label="Aggregates"> %}
Groepeer wat bij elkaar hoort, en teken de grenzen.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Breng het bedrijfsproces in kaart.** Het businessteam brengt het bedrijfsproces in kaart vanuit het oogpunt van de gebruiker. Begin met het "happy scenario", waarin de gebruiker het doel bereikt. Bijvoorbeeld: een student koopt online bioscoopkaartjes.
2. **Benoem de gegevens.** Het businessteam benoemt ook de gegevens die nodig zijn om het proces te laten slagen, zoals de naam van de film, de tijd van de voorstelling en de studentenkorting.
3. **Haal IT erbij.** Zodra het bedrijfsproces duidelijk is, sluit het IT-team aan en voegt events, gegevens en gebruikersinterfaces toe. Zo ontstaat een gedeeld begrip van wat er nodig is.
4. **Vind de services.** De architect groepeert objecten die bij elkaar horen, om de services te vinden die gebouwd moeten worden.
{% </steps> %}

{% <example img="/images/eventstorm.webp" alt="Een foto van een lange zwarte wand, van begin tot eind bedekt met honderden oranje, gele, blauwe, roze en witte plakbriefjes in rijen, met krijtlijnen tussen groepen. Aan het rechtereind van de wand staat een man" wide={true}> %}
#### Een echte event storm

Een afgeronde event storm kan een hele wand beslaan. De oranje events lopen in een lijn van links naar rechts, met commands, actoren, gegevens en hot spots eromheen, en krijtlijnen om de groepen die bij elkaar horen.
{% </example> %}

### Wat je nodig hebt

{% <example img="/images/event-storming-materials.webp" alt="Een rol papier die wordt afgerold, twee brede plakbriefjes in oranje en blauw, vier kleine vierkante plakbriefjes in geel, paars, groen en magenta, en drie stiften"> %}
#### Materiaal

- Een rol tekenpapier voor de wand. Anders vallen plakbriefjes vaak van de muur.
- Brede plakbriefjes (bijvoorbeeld 10 × 15 cm) in 2 kleuren.
- Kleine vierkante plakbriefjes (bijvoorbeeld 7,5 × 7,5 cm) in 4 kleuren.
- Permanente stiften voor de plakbriefjes.
- Whiteboardstiften voor een whiteboardrol, of houtskoolpotloden voor tekenpapier, om lijnen, pijlen en aantekeningen toe te voegen.
{% </example> %}

### Op afstand

{% <example img="/images/event-storming-remote.webp" alt="Een laptop met een online bord met oranje, blauwe, gele en groene plakbriefjes, en twee kleine videotegels van deelnemers"> %}
#### Tips voor sessies op afstand

- Je hebt nog steeds de juiste mensen uit verschillende gebieden nodig, maar houd de groep klein: met te veel mensen wordt het lastig voor iedereen om bij te dragen.
- Een event storm kost tijd. Plan meerdere sessies op afstand, met pauzes in elke sessie, en laat het de deelnemers van tevoren weten.
- Als mensen nieuw zijn met Event Storming, deel dan vooraf deze pagina en voorbeelden van afgeronde event storms, of houd eerst een korte introductiesessie.
- Bereid het online bord voor met de legenda, de ruimte voor de event storm en een afbeelding van een afgeronde event storm, zodat mensen zien waar ze naartoe werken.
- Als je genoeg weet over het scenario, bereid dan vooraf een ruggengraat van events voor. Leg uit dat het alleen een vertrekpunt is en dat alles kan veranderen.
- Vraag mensen waar mogelijk hun camera aan te zetten. Dat houdt ze betrokken en maakt het gesprek makkelijker.
- Stel open vragen, en laat stiltes vallen zodat mensen het woord nemen.
- Doe extra moeite om iedereen te betrekken: deelnemers op afstand gaan makkelijk alleen nog toekijken.
- Idealiter werkt iedereen op het bord. Als de techniek en de tool allebei nieuw zijn, laat de facilitators in het begin de briefjes verplaatsen.
- Loop de event storm vaker door, vooruit en achteruit, dan je in een ruimte zou doen.
- Splits een grote event storm op in groepen die elk aan een deel werken, en kom regelmatig samen om de voortgang te delen en van gebied te wisselen.
{% </example> %}

Wil je het op afstand doen? Hier is een [Mural-template](https://app.mural.co/template/5cf73c69-1709-4c8f-b2d4-d9dcc7142694/f1708695-c17b-4f38-a301-fcb25da81afa) om je sessie een vliegende start te geven. Zie voor meer hulp de [tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/).

## Media

Luister naar de [aflevering van de Open Practice Podcast over Event Storming met Patrick Carney](https://open.spotify.com/episode/4inkxmYnAYMOmzt0Vs9ydn) {{ <en /> }}.

{{ <youtube id="N8fxzeZh4Kc" title="Product development with enterprise DevOps teams" /> }}

{{ <youtube id="m6h_ppEDPrU" title="Accelerate application development with Event Storming and Open Innovation Labs" /> }}

{{ <youtube id="1i6QYvYhlYQ" title="Alberto Brandolini - 50,000 Orange Stickies Later" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Event Storming met je team, klanten of belanghebbenden.

- [Alberto Brandolini: Introducing Event Storming](http://ziobrando.blogspot.com/2013/11/introducing-event-storming.html) {{ <en /> }}
- [EventStorming.com: training en diepere kennis](https://www.eventstorming.com/) {{ <en /> }}
- [Martin Fowler: DDD Aggregate](https://martinfowler.com/bliki/DDD_Aggregate.html) {{ <en /> }}
- [Vaughn Vernon: Domain-Driven Design Distilled (hoofdstuk 7)](https://www.amazon.com/Domain-Driven-Design-Distilled-Vaughn-Vernon/dp/0134434420) {{ <en /> }}
- [Open Practice Podcast: Event Storming with Patrick Carney](https://open.spotify.com/episode/4inkxmYnAYMOmzt0Vs9ydn) {{ <en /> }}
- [Sandra Arps: Using the Event Storming practice at Heritage Bank](https://www.linkedin.com/pulse/using-event-storming-practice-heritage-bank-sandra-arps/) {{ <en /> }}
- [A Facilitator's Recipe for Event Storming](https://medium.com/@springdo/a-facilitators-recipe-for-event-storming-941dcb38db0d) {{ <en /> }}
- [Design Kit: Journey Map](https://www.designkit.org/methods/journey-map.html) {{ <en /> }}
- [18F: Site mapping (gearchiveerd)](https://web.archive.org/web/20231029110251/https://methods.18f.gov/decide/site-mapping/) {{ <en /> }}
- [18F: Wireframing (gearchiveerd)](https://web.archive.org/web/20231029120621/https://methods.18f.gov/make/wireframing/) {{ <en /> }}
- [Event Modeling](/nl/practice/event-modeling/)
- [Domain Storytelling](/nl/practice/domain-storytelling/)
- [Tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/)
