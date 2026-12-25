---
title: Burnup Chart
template: practice.html
lang: nl
date: '2024-01-17T16:29:38.326000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: 'Het belangrijkste doel van een Burnup Chart is de voortgang van een project door de tijd heen te volgen.'
  authors:
  - moimero
  - milovanderlinden
  contributors:
  - author: moimero
    date: '2024-01-17'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - measure
  mobiusTag: delivery
  icon: /images/burnup-chart-illustration.webp
  jumbotronAlt: Een canvas met een burnup chart. Een groene lijn van afgerond werk stijgt naar een blauwe scopelijn die twee keer omhoog stapt. Een gestreepte voorspelling raakt de scopelijn bij een groene vlag. Naast de grafiek liggen twee plakbriefjes, één met een plus voor het werk dat erbij kwam, en een potlood
  difficulty: moderate
  participants:
  - Het team
---
## Introductie

Een Burnup Chart laat zien hoeveel werk er af is, en hoeveel werk er in totaal is. Het is een grafische weergave die in projectmanagement wordt gebruikt, vooral bij agile manieren van werken, om de voortgang van een project door de tijd heen te volgen.

De grafiek heeft twee hoofdlijnen. De **scopelijn** laat de totale hoeveelheid werk zien: alle taken, user stories of features die af moeten. De **lijn van het afgeronde werk** laat het werk zien dat tot nu toe af is. Naarmate het team werk afrondt, stijgt die lijn naar de scopelijn. Als de twee lijnen elkaar raken, is het werk af.

Omdat de scope een eigen lijn heeft, laat een burnup chart iets zien wat een [Burndown](/nl/practice/burndown/)-grafiek verbergt: als er werk bijkomt of afgaat, zie je de scopelijn bewegen.

## Waarom?

- **Zichtbare voortgang.** De grafiek laat duidelijk zien hoeveel werk af is en hoeveel er nog over is. Belanghebbenden en teamleden zien de voortgang in één oogopslag.
- **De scope volgen.** Elke verandering in de scope is zichtbaar in de scopelijn. Dat maakt de grafiek een nuttig hulpmiddel om over scope creep te praten, in plaats van dat het ongemerkt gebeurt.
- **Voorspelbaarheid.** Door het tempo te vergelijken met de totale scope kan het team voorspellen wanneer het werk waarschijnlijk af is, en plannen en tijdlijnen op tijd bijstellen.
- **Motivatie.** De lijn van het afgeronde werk zien stijgen geeft het team een gevoel van voldoening, en een duidelijk beeld van wat er nog te doen is.

## In de praktijk

{% <stages> %}
{% <stage img="/images/burnup-chart-scope.webp" label="1 · Teken de scope"> %}
Een lijn op de totale hoeveelheid werk.
{% </stage> %}
{% <stage img="/images/burnup-chart-done.webp" label="2 · Volg het afgeronde werk"> %}
Markeer met vaste tussenpozen wat af is.
{% </stage> %}
{% <stage img="/images/burnup-chart-change.webp" label="3 · Verschuif de scope"> %}
Als er werk bijkomt of afgaat, verschuif je de scopelijn.
{% </stage> %}
{% <stage img="/images/burnup-chart-forecast.webp" label="4 · Voorspel"> %}
Trek de lijn van het afgeronde werk door om te zien waar die de scope raakt.
{% </stage> %}
{% </stages> %}

### Stap voor stap

{% <steps> %}
1. **Bepaal de totale scope.** Begin met het bepalen van alle taken, user stories of features die af moeten. Teken dat als de bovenste lijn in je grafiek.
2. **Volg het afgeronde werk.** Werk de grafiek regelmatig bij met de hoeveelheid afgerond werk: aan het eind van elke dag, elke sprint, of een andere vaste tussenpoos. Dit is de stijgende lijn, die idealiter in de loop van de tijd dichter bij de scopelijn komt.
3. **Werk scopewijzigingen bij.** Als de scope verandert, verschuif je de scopelijn omhoog of omlaag, zodat de grafiek de huidige stand van het project laat zien.
4. **Bekijk en analyseer.** Bekijk de Burnup Chart regelmatig met het team en de belanghebbenden. Gebruik hem om de voortgang te bespreken, het einde te voorspellen, en het plan waar nodig bij te stellen.
{% </steps> %}

{% <example img="/images/burnup-chart-example.webp" alt="Een release burnup chart over tien sprints. De scopelijn begint bij 40 stories, gaat na sprint 3 met 8 stories omhoog en na sprint 6 met 4 stories, naar 52. De lijn van het afgeronde werk stijgt gestaag naar 38 stories in sprint 7. Een gestreepte voorspellingslijn raakt de scopelijn net voor sprint 10" wide={true}> %}
#### Een release, opgebrand

Het team plande een release van 40 stories. Na sprint 3 voegde de product owner 8 stories toe, en na sprint 6 nog eens 4: de scopelijn stapt omhoog naar 52. De lijn van het afgeronde werk bleef stijgen met ongeveer 5 stories per sprint, en bereikte 38 in sprint 7.

Als je die lijn in hetzelfde tempo doortrekt, raakt de voorspelling de scopelijn net voor het eind van sprint 10. Zonder de toegevoegde stories was het team in sprint 8 klaar geweest. De grafiek maakt die afweging zichtbaar, zodat het een bewuste keuze kan zijn.
{% </example> %}

### Burnup of burndown?

{% <options> %}
{% <option> %}
#### Burnup

Laat het afgeronde werk en de totale scope zien als aparte lijnen. Gebruik hem als de scope verandert, of als je wilt laten zien wat er wanneer bijkwam.
{% </option> %}
{% <option> %}
#### Burndown

Laat alleen het werk zien dat nog over is. Eenvoudig, en genoeg als de scope vastligt, zoals binnen één sprint. Zie [Burndown](/nl/practice/burndown/).
{% </option> %}
{% </options> %}

### Tools

Een burnup chart werkt goed op een whiteboard of flip-over. Veel tools voor projectmanagement kunnen burnup charts ook automatisch maken en bijwerken uit je projectdata, wat tijd bespaart en de grafiek nauwkeurig houdt.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van de Burnup Chart met je team, klanten of belanghebbenden.

- [What is a burn up chart and how to create one](https://www.atlassian.com/agile/project-management/burn-up-chart) {{ <en /> }}
- [Burndown](/nl/practice/burndown/)
- [Visualisation of Work](/nl/practice/visualisation-of-work/)
