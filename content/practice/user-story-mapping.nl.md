---
title: User Story Mapping & Value Slicing
template: practice.html
lang: nl
date: '2017-04-20T05:00:00+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Maak lichte releaseplannen door waarde uit een verzameling features te snijden
  authors:
  - mtakane
  - rdebeasi
  - milovanderlinden
  contributors:
  - author: mtakane
    date: '2017-04-20'
  - author: rdebeasi
    date: '2017-04-20'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - insight
  - options
  mobiusTag: options
  icon: /images/user-story-mapping-illustration.webp
  jumbotronAlt: "Een story map op een bord: een pijl langs de bovenkant, een rij magenta plakbriefjes met activiteiten, kolommen blauwe plakbriefjes met stories daaronder en drie gestippelde snijlijnen in groen, geel en grijs, met links bij elke plak een raket in de kleur ervan"
  people: 4+
  time: Ongeveer 4 uur, in sessies van ongeveer 90 minuten
  difficulty: easy
  participants:
  - Facilitator
  - Product Owner
  - UX-ontwerp
  - Analisten
  - Ontwikkelaars
  - Testers
  area: discovery-loop-outcomes
  perspectives: []
---

## Introductie

User Story Mapping is een doorontwikkeling van de traditionele agile backlog, bekend gemaakt door Jeff Patton in 2008. Het is een effectieve manier om lichte releaseplannen te maken die het gewone agile opleveren sturen. Aan het eind van een story mapping-sessie heb je:

- een backlog van werk, als stories of eenvoudige featurenamen, waarvan het team denkt dat het binnen de planningsperiode kan opleveren, wat betekent dat sommige items buiten de scope vallen
- de backlog in ongeveer drie iteraties gesneden, als de opzet van een plan
- genoeg detail in de eerste iteratie om aan het werk te gaan

## Waarom?

- **Schatten waar mensen mee kunnen leven.** Niemand schat graag, maar het is vaak nodig. Veel teams vinden story mapping veel beter te doen dan planning poker of t-shirtmaten.
- **Een natuurlijke volgorde.** Veel werk heeft een natuurlijk verloop van begin via midden naar eind. Een platte backlog verliest dat; een story map houdt het vast, en plant meer dan één iteratie tegelijk.
- **Het grote geheel.** Backlog-items staan in de context van het hele bedrijfsproces, zodat het team het grote geheel niet uit het oog verliest, een bekende valkuil bij Scrum.

## In de praktijk

{% <example img="/images/user-story-mapping-slices.webp" alt="Een story map op een bord: een pijl langs de bovenkant, een rij magenta plakbriefjes met activiteiten, kolommen blauwe plakbriefjes met stories daaronder en drie gestippelde snijlijnen in groen, geel en grijs. De stories boven de groene lijn zijn uitgelicht als de eerste plak"> %}
### De map en de plakken

De ruggengraat langs de bovenkant bevat de activiteiten van de gebruiker, van links naar rechts in de volgorde waarin ze gebeuren. Onder elke activiteit liggen de stories die haar ondersteunen, gestapeld van meest naar minst belangrijk. Horizontale lijnen snijden de map in releases: elke plak loopt dwars door alle activiteiten, zodat elke release een dunne, werkende versie van de hele reis oplevert.
{% </example> %}

{% <stages> %}
{% <stage img="/images/user-story-mapping-backbone.webp" label="Ruggengraat"> %}
De activiteiten van de gebruiker
{% </stage> %}
{% <stage img="/images/user-story-mapping-stories.webp" label="Stories"> %}
Stapel op belang
{% </stage> %}
{% <stage img="/images/user-story-mapping-slice.webp" label="Snijden"> %}
Trek de releaselijnen
{% </stage> %}
{% <stage img="/images/user-story-mapping-plan.webp" label="Plannen"> %}
Werk de eerste plak uit
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Bouw de ruggengraat.** Breng de reis van de gebruiker in kaart als een rij activiteiten, van links naar rechts, op brede plakbriefjes. Een [Event Storming](/nl/practice/event-storming/)-sessie of een impact map is een goede bron.
2. **Voeg de stories toe.** Zet onder elke activiteit de stories of features die haar ondersteunen, op kleine plakbriefjes. Stapel ze verticaal, met de belangrijkste bovenaan.
3. **Snijd de waarde.** Trek horizontale lijnen over de map om ongeveer drie releases te vormen. Schuif stories omhoog of omlaag tot elke plak op zichzelf waarde levert, over de hele reis. Stories onder de laatste lijn vallen voorlopig buiten de scope.
4. **Bepaal de omvang van de plakken.** Ga met het team na of elke plak in haar planningsperiode past, en stel bij.
5. **Werk de eerste plak uit.** Geef de stories in de eerste plak genoeg detail om het team aan het werk te laten gaan.
{% </steps> %}

### Wat je nodig hebt

- Een rol tekenpapier voor de muur: anders vallen plakbriefjes vaak van de muur.
- Brede plakbriefjes in 3 kleuren, en kleine vierkante plakbriefjes in 2 kleuren.
- Stiften, en tape of touw voor de snijlijnen.

Reken op ongeveer 4 uur, pauzes niet meegerekend. Verdeel het over sessies van ongeveer 90 minuten, zo nodig op verschillende dagen. User Story Mapping hoort meestal bij het deel Beslissen van de Mobius Loop.

## Media

{{ <youtube id="So_nQ7zdyQs" title="Why user story mapping?" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van User Story Mapping & Value Slicing met je team, klanten of belanghebbenden.

- [The new user story backlog is a map](http://jpattonassociates.com/the-new-backlog/) {{ <en /> }} van Jeff Patton
- [User story mapping materials](http://jpattonassociates.com/user-story-mapping/) {{ <en /> }} van Jeff Patton
- [PI Planning](http://www.scaledagileframework.com/pi-planning/) {{ <en /> }} in SAFe
- [Site mapping](https://web.archive.org/web/20231029110251/https://methods.18f.gov/decide/site-mapping/) {{ <en /> }} van 18F (gearchiveerde kopie)
- [How to apply a design thinking process from scratch](https://medium.com/digital-experience-design/how-to-apply-a-design-thinking-hcd-ux-or-any-creative-process-from-scratch-b8786efbf812) {{ <en /> }}, over het Double Diamond-model
- [Backlog Refinement](/nl/practice/backlog-refinement/) in de Open Practice Library
- [Tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/) op de blog van de Open Practice Library
