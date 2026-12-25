---
title: Burndown
template: practice.html
lang: nl
date: '2018-04-07T22:33:55+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Visualisatie van het werk dat nog gedaan moet worden binnen een bepaalde periode
  authors:
  - tdbeattie
  - mtakane
  - milovanderlinden
  contributors:
  - author: tdbeattie
    date: '2018-04-07'
  - author: mtakane
    date: '2018-04-07'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - culture
  mobiusTag: foundation
  icon: /images/burndown-illustration.webp
  jumbotronAlt: Een canvas met een sprint burndown chart. Een oranje lijn van het resterende werk volgt de gestreepte doellijn omlaag naar nul, waar een groene vlag het eind van de sprint markeert. Naast de grafiek liggen twee plakbriefjes en een potlood
  difficulty: moderate
  participants:
  - Facilitator (zoals een Scrum Master)
  - Het hele team dat verantwoordelijk is voor het leveren van het werk dat in de grafiek zichtbaar is.
  area: foundation-culture-and-collaboration
  people: 2+
  time: 5-10 minuten
---
## Introductie

Hoeveel werk is er nog, en halen we het op tijd? Een burndown chart beantwoordt beide vragen in één oogopslag. Het is een visualisatie van het werk dat binnen een bepaalde periode nog gedaan moet worden. Het resterende werk, of de backlog, staat op de verticale as, en de tijd loopt langs de horizontale as.

Elke dag markeert het team hoeveel werk er nog is. De lijn "brandt af" naar nul. Ernaast laat een rechte doellijn zien waar het team zou zijn als het werk in een gelijkmatig tempo afnam.

Teams gebruiken burndown charts vaak om de voortgang binnen vaste periodes te volgen, zoals een Sprint Burndown chart. Ze kunnen ook voortgang over langere periodes en naar mijlpalen laten zien, zoals een Release Burndown chart.

## Waarom?

- **Zie waar je staat.** De grafiek geeft elke dag echte data over het tempo van het team, zonder statusoverleg.
- **Zie problemen vroeg.** Door de echte lijn met de doellijn te vergelijken, zie je of het huidige tempo het team naar het afgesproken doel brengt, terwijl er nog tijd is om in te grijpen.
- **Begin het juiste gesprek.** Een vlakke of stijgende lijn is een vraag voor het team: zitten we vast, is het werk gegroeid, hebben we het onderschat?
- **Straal informatie uit.** Aan de wand houdt de grafiek het team en geïnteresseerde belanghebbenden op de hoogte, zonder dat iemand erom hoeft te vragen.

## In de praktijk

{% <stages> %}
{% <stage img="/images/burndown-axes.webp" label="1 · Teken de assen"> %}
De tijd langs de onderkant, het werk langs de zijkant.
{% </stage> %}
{% <stage img="/images/burndown-target.webp" label="2 · Teken de doellijn"> %}
Van al het werk aan het begin naar nul aan het eind.
{% </stage> %}
{% <stage img="/images/burndown-track.webp" label="3 · Brand het af"> %}
Markeer elke dag hoeveel werk er nog is.
{% </stage> %}
{% <stage img="/images/burndown-discuss.webp" label="4 · Bespreek het"> %}
Wat vertelt de grafiek het team?
{% </stage> %}
{% </stages> %}

### Stap voor stap

{% <steps> %}
1. **Teken de assen.** Teken een horizontale en een verticale lijn op de flip-over.
2. **Markeer de tijd.** Zet op de horizontale as de tijdseenheid. Bij een Sprint Burndown is dat waarschijnlijk elke dag van de sprint.
3. **Markeer het werk.** Zet op de verticale as het werk dat je meet. Dat kan het aantal taken zijn, het aantal stories of features, het aantal story points, of de geschatte tijd.
4. **Teken de doellijn.** Trek een schuine lijn van het maximale aantal werkeenheden aan het begin naar nul op het laatste tijdstip. Deze lijn staat voor de doel- of streeftrend.
5. **Brand het werk af.** Teken naarmate werk af is een lijn in een andere kleur, die voor elk tijdstip laat zien hoeveel werk er nog over is.
6. **Bespreek het.** Kijk regelmatig naar de grafiek, bijvoorbeeld bij de [daily stand-up](/nl/practice/daily-standup/), en bespreek met het team en geïnteresseerde belanghebbenden welke informatie ze uitstraalt.
{% </steps> %}

{% <example img="/images/burndown-example.webp" alt="Een task burndown chart van sprint 2 met 31 taken, van woensdag tot dinsdag. De echte lijn blijft net boven de gestreepte doellijn, daalt sterk tussen donderdag en vrijdag, en eindigt op dinsdag met 3 taken over, waar de doellijn nul bereikt" wide={true}> %}
#### Een sprint, afgebrand

Dit team begon zijn tweede sprint met 31 taken. Op donderdag liep het achter, en haalde dat in met een grote daling op vrijdag. Het grootste deel van de sprint bleef de echte lijn dicht bij de doellijn, maar aan het eind van dinsdag waren er nog 3 taken over. Dat is een goed onderwerp voor de [retrospective](/nl/practice/retrospectives/): wat vertraagde de laatste dagen, en wat kan het team eraan doen?
{% </example> %}

{% <example img="/images/burndown.webp" alt="Foto van een task burndown van sprint twee, met de hand getekend op flip-overpapier met ruitjes, met een zwarte doellijn en een rode lijn voor het echte werk"> %}
#### Een burndown op een flip-over

Een voorbeeld van een burndown chart die met de hand is getekend op flip-overpapier met ruitjes, met een zwarte doellijn en een rode lijn voor het echte werk. Open de foto om hem op ware grootte te zien.
{% </example> %}

### De grafiek lezen

De vorm van de lijn vertelt een verhaal. Dit zijn vier vormen die je vaak ziet, en de vragen die ze oproepen.

{% <stages> %}
{% <stage img="/images/burndown-shape-on-track.webp" label="Op koers"> %}
De echte lijn volgt de doellijn naar nul. Ga zo door.
{% </stage> %}
{% <stage img="/images/burndown-shape-late.webp" label="Trage start"> %}
In het begin wordt weinig afgerond. Is er werk begonnen maar niet af? Zijn de taken te groot?
{% </stage> %}
{% <stage img="/images/burndown-shape-scope.webp" label="Werk erbij"> %}
De lijn gaat omhoog: er is werk toegevoegd. Was dat afgesproken, en wat kan er in plaats daarvan uit?
{% </stage> %}
{% <stage img="/images/burndown-shape-flat.webp" label="Vast"> %}
De lijn blijft dagenlang vlak. Zit het team vast, of werkt niemand de grafiek bij?
{% </stage> %}
{% </stages> %}

### Waar je op moet letten

- **Een burndown verbergt toegevoegd werk.** Als werk op dezelfde dag wordt toegevoegd en afgerond, beweegt de lijn niet. Verandert de scope vaak, dan laat een [Burnup Chart](/nl/practice/burnup-chart/) het afgeronde werk en het totale werk als twee aparte lijnen zien.
- **Tel wat je kunt afronden.** Taken of stories die af of niet af zijn, geven een eerlijkere lijn dan uren die "bijna af" zijn.
- **Houd hem actueel, en zichtbaar.** Een grafiek aan de wand die het team elke dag bijwerkt, zegt meer dan een perfecte grafiek in een tool die niemand opent.

### Benodigde materialen

- Een groot vel flip-overpapier, het liefst met ruitjes
- Flip-overstiften, in minstens twee kleuren
- Een lange liniaal

## Media

{{ <youtube id="HV76WzqpSI0" title="Jeff Sutherland's background to the Burndown Chart" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Burndown met je team, klanten of belanghebbenden.

- [JIRA Burndown Charts](https://www.atlassian.com/agile/tutorials/burndown-charts) {{ <en /> }}
- [Burnup Chart](/nl/practice/burnup-chart/)
- [Realtime Retrospective](/nl/practice/realtime-retrospective/)
- [Visualisation of Work](/nl/practice/visualisation-of-work/)
