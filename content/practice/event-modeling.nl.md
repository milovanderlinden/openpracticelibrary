---
title: Event Modeling
template: practice.html
lang: nl
date: '2019-09-30T16:02:56.547000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Om event-driven softwaresystemen te modelleren
  authors:
  - pcarney8
  - milovanderlinden
  contributors:
  - author: pcarney8
    date: '2019-09-30'
  - author: milovanderlinden
    date: '2026-12-24'
  area: discovery-loop-outcomes
  tags:
  - value
  perspectives: []
  icon: /images/event-modeling-illustration.webp
  jumbotronAlt: Een getekend event model. Langs de bovenkant wireframes van schermen en een tandwiel. Daaronder een tijdlijnpijl, met blauwe en groene plakbriefjes eronder en onderaan een rij oranje plakbriefjes, verbonden door lijnen
  people: 1+
  time: 1 middag
  difficulty: easy
  participants:
  - Programmeurs
  - Product Owners
  - Testers
  - Klantenservice
  - Sales
  - Directeuren en eigenaren
  mobiusTag: discovery
---

## Introductie

Event Modeling is een manier om een blauwdruk te tekenen van een informatiesysteem van elke omvang. Adam Dymitruk [introduceerde het in 2019](https://eventmodeling.org/posts/what-is-event-modeling/) {{ <en /> }}. De blauwdruk vertelt het verhaal van het systeem langs een tijdlijn, van links naar rechts en zonder vertakkingen, op een manier die mensen in elke rol kunnen volgen: ontwikkelaars, testers, ontwerpers, Product Owners, support en management.

Je bouwt hem met plakbriefjes op een wand of een online whiteboard. Hij gebruikt maar drie soorten plakbriefjes, plus wireframes van de schermen.

{% <example img="/images/event-modeling-blocks.webp" alt="Een wireframe van een scherm bovenaan, met een pijl omlaag naar een blauw plakbriefje, dan een oranje plakbriefje, dan een groen plakbriefje. Een gebogen pijl leidt van het groene briefje terug naar het scherm. Een tandwiel rechtsboven wijst ook naar het blauwe briefje" wide={true}> %}
#### De bouwstenen

- **Wireframes** langs de bovenkant laten zien wat elke persoon ziet. Een tandwiel staat voor automatisering: iets wat het systeem achter de schermen doet, zoals een betaling innen.
- **Commands** (blauw) zijn de intentie om het systeem te veranderen, zoals "boek kamer". Ze laten zien wat de gebruiker kan doen.
- **Events** (oranje) zijn feiten die het systeem opslaat, in de verleden tijd, zoals "kamer geboekt".
- **Views** (groen), ook read models genoemd, laten de gebruiker zien wat het systeem weet, zoals een kalender met vrije kamers. Ze voeden het volgende scherm.
{% </example> %}

{% <example img="/images/event-modeling-patterns.webp" alt="Vier kaarten. Linksboven: een scherm, een blauw command en een oranje event. Rechtsboven: twee oranje events die een groene view voeden, die een scherm met een kalender voedt. Linksonder: vier grijze briefjes van buiten die een groene view voeden, die een oranje event voortbrengt. Rechtsonder: een oranje event dat een groene takenlijst-view voedt, gelezen door een tandwiel, dat een blauw command stuurt dat een oranje event voortbrengt" wide={true}> %}
#### Vier patronen

Bijna elk systeem is te beschrijven met vier patronen:

- **Toestandsverandering:** een scherm stuurt een command, en het command slaat een event op.
- **Toestandsweergave:** events werken een view bij, en de view informeert een scherm.
- **Vertaling:** informatie uit een extern systeem wordt vertaald naar events die voor jou iets betekenen. Een stroom GPS-coördinaten wordt "gast heeft hotel verlaten".
- **Automatisering:** een proces leest een takenlijst (een view), stuurt voor elk item een command, bijvoorbeeld naar een betaalprovider, en slaat het antwoord op als event.
{% </example> %}

## Waarom?

- **Iedereen begrijpt het.** Een verhaal op een tijdlijn, met schermen en een paar kleuren, leg je in een paar minuten uit. De rest leren mensen door het samen te doen.
- **Het laat het hele systeem zien.** Je kunt elk veld volgen, van het scherm waar het wordt ingevoerd, via de events die het opslaan, tot de view of het rapport waar het terechtkomt. Als informatie geen herkomst of geen bestemming heeft, zie je dat meteen.
- **Het verbindt ontwerp en bouw.** De blauwdruk koppelt de gebruikerservaring aan hoe gegevens worden opgeslagen, zodat ontwerpers en ontwikkelaars vanuit hetzelfde beeld werken.
- **Het deelt werk op in kleine stukken.** Elk command of elke view, met de bijbehorende scenario's, is een klein stuk werk dat een team zelfstandig kan schatten en bouwen.
- **Het helpt eigenaarschap te verdelen.** Door de events in swimlanes te groeperen zie je welke delen van het systeem aparte teams kunnen beheren.

## In de praktijk

Event Modeling gaat in zeven stappen, met vertegenwoordigers van elke rol in de ruimte.

{% <stages> %}
{% <stage img="/images/event-modeling-brainstorm.webp" label="1. Brainstorm"> %}
Leg het doel uit, en schrijf dan elk event op dat je kunt bedenken. Alleen dingen die het systeem veranderen tellen.
{% </stage> %}
{% <stage img="/images/event-modeling-plot.webp" label="2. Het plot"> %}
Zet de events op een tijdlijn tot een geloofwaardig verhaal, en controleer samen of de volgorde klopt.
{% </stage> %}
{% <stage img="/images/event-modeling-storyboard.webp" label="3. Storyboard"> %}
Voeg boven de tijdlijn wireframes toe, met elk veld, in een swimlane per soort gebruiker.
{% </stage> %}
{% <stage img="/images/event-modeling-inputs.webp" label="4. Inputs"> %}
Verbind elk scherm met een blauw command aan de events die het veroorzaakt.
{% </stage> %}
{% <stage img="/images/event-modeling-outputs.webp" label="5. Outputs"> %}
Verbind events met groene views terug aan schermen.
{% </stage> %}
{% <stage img="/images/event-modeling-conway.webp" label="6. De wet van Conway"> %}
Groepeer de events in swimlanes die aparte teams kunnen beheren.
{% </stage> %}
{% <stage img="/images/event-modeling-scenarios.webp" label="7. Scenario's"> %}
Schrijf given-when-then-scenario's voor elk command en elke view.
{% </stage> %}
{% </stages> %}

Stel je voor dat het systeem al bestaat, en vraag: welke feiten heeft het in de loop van de tijd opgeslagen? In een brainstorm noemen mensen vaak dingen als "gast heeft de kalender bekeken". Leg die opzij: iets bekijken verandert niets, dus het is geen event.

Houd één scherm per moment op de tijdlijn. Elke verandering van toestand krijgt een eigen verticale strook van de blauwdruk, zodat schermen nooit op elkaar gestapeld worden. Is een alternatieve flow belangrijk, voeg die dan toe als aparte flow.

{% <example img="/images/event-modeling-lanes.webp" alt="Een tijdlijnpijl langs de bovenkant. Daaronder drie gekleurde swimlanes, blauw, groen en oranje, elk met links een groepje mensen en oranje events langs de baan"> %}
#### Swimlanes voor teams

Zodra je weet hoe informatie het systeem in en uit gaat, groepeer je de events in swimlanes, zoals voorraad, betaling en authenticatie. Elke baan is een deel van het systeem dat één team kan beheren. Zo bepaal jij hoe het systeem wordt verdeeld, in plaats van dat het volgt uit hoe de teams toevallig georganiseerd zijn. Dat is de wet van Conway: systemen hebben de neiging de structuur te weerspiegelen van de organisatie die ze bouwt.
{% </example> %}

{% <example img="/images/event-modeling-gwt.webp" alt="Drie rijen. Een donkerblauwe cirkel met twee oranje events ernaast, een oranje cirkel met een pijl en een blauw command, en een groene cirkel met een vinkje en een oranje event. Een gestippelde lijn verbindt de drie cirkels"> %}
#### Given, when, then

Elk scenario hoort bij precies één command of één view:

- **Command:** gegeven deze events, wanneer dit command wordt gestuurd, dan wordt dit event opgeslagen, of wordt het command geweigerd. Bijvoorbeeld: gegeven dat een gast zich heeft geregistreerd, wanneer die gast een kamer boekt, dan is de kamer geboekt.
- **View:** gegeven deze events, dan toont de view dit. Een view kan een event niet weigeren.
- **Automatisering:** gegeven deze takenlijst, wanneer het command voor elk item wordt gestuurd, dan komen deze events terug.

Schrijf ze samen, snel, terwijl mensen uit verschillende rollen ze nakijken. Dit vervangt het in je eentje schrijven van user stories in een tekstdocument. De stijl is dezelfde als bij [Behaviour Driven Development](/nl/practice/behavior-driven-development/).
{% </example> %}

Sluit af met een controle op volledigheid: elk veld heeft een herkomst en een bestemming nodig, en de events moeten de velden bevatten om het daar te krijgen. Het resultaat is een reeks heel kleine projecten, één per command of view met de bijbehorende scenario's.

Event Modeling past goed bij [Event Storming](/nl/practice/event-storming/), [Domain Storytelling](/nl/practice/domain-storytelling/) en de ideeën van [Domain Driven Design](/nl/blog/domain-driven-design/).

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Event Modeling met je team, klanten of belanghebbenden.

- [Event Storming](/nl/practice/event-storming/)
- [Domain Driven Design](/nl/blog/domain-driven-design/)
- [eventmodeling.org](https://eventmodeling.org/) {{ <en /> }}
- [Adam Dymitruk: Event Modeling: What is it?](https://eventmodeling.org/posts/what-is-event-modeling/) {{ <en /> }}
