---
title: Blameless Postmortem
template: practice.html
lang: nl
date: '2022-03-22T11:10:08.413000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Maak van een incident een investering in toekomstige betrouwbaarheid
  authors:
  - jfilipcz
  - milovanderlinden
  contributors:
  - author: jfilipcz
    date: '2022-03-22'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - learn
  mobiusTag: delivery
  icon: /images/blameless-postmortem-illustration.webp
  jumbotronAlt: Een team zit samen aan tafel en kijkt naar een tijdlijn van een incident, die loopt van een melding, via onderzoek en oplossingen, naar een groen vinkje
  participants: []
---

## Introductie

Er ging iets mis. Diensten lagen eruit, mensen hebben hard gewerkt om het op te lossen, en nu draait alles weer. Wat doe je nu? Een Blameless Postmortem maakt van het incident een investering in toekomstige betrouwbaarheid.

Het is een praktijk om een incident of storing achteraf te beoordelen: de tijdlijn, de omstandigheden in de omgeving, en alle factoren die ertoe leidden. Ook wordt gekeken hoe de organisatie invloed had op wat mensen deden voor, tijdens en na de storing. Deelnemers en belanghebbenden zien snel welke factoren het meest bijdroegen aan het incident. En het dient om te leren: deelnemers doen diepgaande ervaring op, en de samenvatting van de postmortem kan worden gedeeld met iedereen die geïnteresseerd is.

Een postmortem kun je zien als de doorontwikkeling van een Root Cause Analysis (RCA), die bijna alle grote IT-supportorganisaties doen. Het grote verschil is de manier waarop hij wordt uitgevoerd. Een blameless postmortem stelt niet alleen de grondoorzaak vast: hij zorgt ervoor dat er onderweg geen schadelijk oordeel wordt geveld. Vaak is hij ook minder formeel, zodat het echte verhaal voor de documentatie gaat.

> "Het is niet onze taak om met de vinger te wijzen naar een engineer die de pech had een verkeerd configuratiebestand toe te passen. Het is onze taak uit te zoeken waarom die het verkeerde koos, en wat we persoonlijk en als organisatie kunnen doen om dat in de toekomst te voorkomen."

## Waarom?

- **Begrijp wat er echt gebeurde.** Breng de factoren in kaart die tot het incident leidden, en die de tijdlijn beïnvloedden, ten goede of ten kwade.
- **Verbeter de communicatie,** binnen het team en tussen alle teams die betrokken waren bij de aanpak van het incident. Als we open over fouten kunnen praten, kunnen we over alles praten.
- **Maak het veilig om te falen.** Bevorder een cultuur waarin het goed is om te falen, en ervan te leren.

## In de praktijk

Een geslaagde blameless postmortem rust op twee fundamenten: **informatie** over het incident, en **psychologische veiligheid** voor alle deelnemers, zodat ze zich vrij kunnen uitspreken.

{% <stages> %}
{% <stage img="/images/blameless-postmortem-gather.webp" label="1 · Verzamelen"> %}
Leg de feiten vast: tickets, rapporten, en elke genomen actie, met de uitkomst en een tijdstip.
{% </stage> %}
{% <stage img="/images/blameless-postmortem-safety.webp" label="2 · De toon zetten"> %}
Spreek af dat het doel leren is, niet de schuld geven. Iedereen handelde met de beste bedoelingen.
{% </stage> %}
{% <stage img="/images/blameless-postmortem-timeline.webp" label="3 · De tijdlijn doorlopen"> %}
Loop het incident stap voor stap door, en bespreek elke actie.
{% </stage> %}
{% <stage img="/images/blameless-postmortem-act.webp" label="4 · Handelen en delen"> %}
Benoem actiepunten, schrijf een korte samenvatting, en volg het op.
{% </stage> %}
{% </stages> %}

### Verzamel de informatie

Leg voor het overleg zoveel mogelijk informatie vast: incidenttickets, rapporten en, het belangrijkst, een lijst van de acties die zijn genomen om het incident te verhelpen en op te lossen. Welke vorm dat spoor van acties ook heeft, zorg dat het vastlegt wat er gedaan werd, bij voorkeur wat de uitkomst was, en wanneer. De volgorde van acties en uitkomsten is vaak cruciaal om het totaalbeeld te zien.

Breng alle partijen in kaart die betrokken waren bij de aanpak van het incident, en zorg dat ze allemaal vertegenwoordigd zijn. Belangrijke belanghebbenden uit de business willen misschien aansluiten. Het wordt sterk aangeraden dat ze niet aan de postmortem zelf deelnemen, omdat hun aanwezigheid anderen ervan kan weerhouden vrijuit te spreken. Betrek ze zodra senior engineers de postmortem hebben opgesteld en op juistheid hebben gecontroleerd.

### Zet de toon

Schep voor het overleg verwachtingen: een postmortem gaat niet over het vaststellen van schuld, maar over wat goed ging en wat misging. Conclusies moeten respectvol zijn, en zich alleen richten op afzonderlijke acties. Als mensen het oneens zijn over een genomen actie, leg dan het onderwerp van de onenigheid uitgebreid uit, en presenteer een alternatieve aanpak.

Een blameless postmortem gaat ervan uit dat iedereen handelde met de beste bedoelingen, op basis van de informatie die er op dat moment was. Hij erkent dat dingen falen en dat mensen fouten maken. Het is dus de verantwoordelijkheid van de organisatie om rekening te houden met en voorbereid te zijn op storingen en fouten: het uitdrukkelijke doel van een postmortem is de organisatie te helpen verbeteren.

### Doorloop de tijdlijn

Als iedereen deze regels accepteert, de informatie is vastgelegd en alle partijen vertegenwoordigd zijn, ben je klaar voor het overleg. Volg de tijdlijn van het incident: hoe het werd ontdekt, welke acties werden genomen, enzovoort. Denk aan een rollenspel, met het spoor van acties als script. Bespreek of iedereen die nodig was voor de oplossing op tijd betrokken was, en alles wat verder van belang was voor de aanpak.

Houd rekening met de context van elke actie, en met de informatie die beschikbaar was op het moment dat die werd genomen. Gebruik ook wat je achteraf weet om in de toekomst betere wegen te kiezen. Bespreek elke belangrijke actie met drie vragen:

- *Wat leidde ertoe dat de actie werd genomen?*
- *Was de uitkomst positief of negatief?*
- *Wat zouden we anders kunnen doen, nu we de uitkomst kennen?*

{% <example img="/images/blameless-postmortem-five-whys.webp" alt="Vijf keer waarom voor een incident waarbij de webwinkel 40 minuten uit de lucht was. Waarom? De database had geen schijfruimte meer. Waarom? Oude logbestanden werden nooit opgeruimd. Waarom? De opruimtaak was uitgezet tijdens een migratie. Waarom? Niemand merkte het, omdat de taak geen monitoring had. Waarom? Onze checklist voor migraties bevat geen achtergrondtaken. Actie: voeg achtergrondtaken en de monitoring ervan toe aan de checklist voor migraties" wide={true}> %}
#### Graaf dieper met vijf keer waarom

Om van wat er gebeurde naar waarom het kon gebeuren te komen, vraag je meerdere keren achter elkaar [waarom](/nl/practice/five-whys-5-whys/). Let op waar dit voorbeeld eindigt: niet bij een persoon die iets vergat, maar bij een proces dat de organisatie kan verbeteren.
{% </example> %}

### Handel en deel

Het gesprek kan kleine en grote problemen aan het licht brengen. Als de groep het erover eens is dat iets de aanpak van het incident beïnvloedde, positief of negatief, bespreek dan hoe je het kunt verhelpen, en maak een actiepunt aan om het te volgen. Houd een open blik: sommige dingen zijn met technische middelen op te lossen, andere gaan over procedures. Ze helpen allemaal om het risico op het volgende incident te verkleinen.

Sluit het overleg af als alle deelnemers het incident verklaard en goed begrepen vinden, en de samenvatting van de postmortem is opgesteld en door alle aanwezigen geaccepteerd. De samenvatting voor belanghebbenden en andere geïnteresseerden moet kort en precies zijn. Ze richt zich op feiten, laat persoonlijke factoren buiten beschouwing, en is bedoeld om anderen te helpen dezelfde fouten te voorkomen.

Tot slot: zorg dat de actiepunten worden opgevolgd. Niets geeft de volgende postmortem meer vaart dan weten dat de vorige de manier van werken van de organisatie echt verbeterde. Een postmortem is ook een prima bron van scripts voor een andere praktijk: het [Wheel of Misfortune](/practice/wheel-of-misfortune/) {{ <en /> }}.

### Tips voor de facilitator

- **Geef het goede voorbeeld,** en laat het gedrag zien dat je van anderen wilt zien.
- **Moedig "ik"-uitspraken aan** in plaats van "jij"-uitspraken.
- **Verplaats je in de ander:** zoek naar de redenen waarom een redelijk, rationeel en fatsoenlijk persoon in die situatie zo zou handelen.
- **Houd het gesprek op koers.** Als het overleg afglijdt naar schuld geven, stuur het dan terug, ook als dat betekent dat je het overleg pauzeert of beëindigt.
- **Prijs de deelnemers** omdat ze zich aan de blameless werkwijze houden.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van de Blameless Postmortem met je team, klanten of belanghebbenden.

- [Measuring Psychological Safety](/nl/practice/measuring-psychological-safety/)
- [Debriefing Facilitation Guide](https://extfiles.etsy.com/DebriefingFacilitationGuide.pdf) {{ <en /> }}
- [Wheel-of-Misfortune](/practice/wheel-of-misfortune/) {{ <en /> }}
- [Five Whys](/nl/practice/five-whys-5-whys/)
