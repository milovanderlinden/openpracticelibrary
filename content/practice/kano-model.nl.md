---
title: Kano-model
template: practice.html
lang: nl
date: '2018-12-18T18:52:22.120000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Maak de impact en prioriteit van verschillende functies zichtbaar en leg ze uit.
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - validate
  mobiusTag: discovery
  icon: /images/kano-model-illustration.webp
  jumbotronAlt: Een getekende Kano-grafiek met een blij gezicht bovenaan en een verdrietig gezicht onderaan de verticale as, en drie curves, een groene die rechts steil stijgt, een rechte blauwe diagonaal, en een donkere die stijgt tot net onder de horizontale as
  participants:
  - Product Owner
  - Deliveryteam
  - Belanghebbenden uit de business, zoals productmanagers
  area: discovery-loop-outcomes
  people: 2+
  time: 60 minuten
  perspectives:
  - product-ownership
  difficulty: easy
---

## Introductie

Het Kano-model is gebaseerd op het werk van professor Noriaki Kano over productontwikkeling en klanttevredenheid. Het helpt je te besluiten hoeveel je aan elke functie werkt, en hoe ver je die verbetert, door functies in soorten in te delen: functies die aan basisbehoeften voldoen, functies die aan prestatiebehoeften voldoen, en functies die verrukken.

{% <panel page> %}
#### Tevredenheid tegenover uitvoering

De horizontale as toont hoe goed een functie is uitgevoerd, van helemaal niet (links) tot volledig (rechts). De verticale as toont de klanttevredenheid, van ontevreden (het verdrietige gezicht) tot tevreden (het blije gezicht). Elke soort functie volgt een eigen curve.
{% </panel> %}

## Waarom?

- **Prioriteer.** Het Kano-model wordt in productmanagement veel gebruikt om functies te prioriteren. Het maakt het makkelijk de impact en prioriteit van elke functie zichtbaar te maken en uit te leggen.
- **Kies wat je test.** Nieuwe producten komen met veel ideeën en hypotheses, en je kunt ze niet allemaal testen en evalueren. Het model helpt je ze te filteren en te kiezen waar je het eerst aan werkt.
- **Betrek het hele team.** Het is eenvoudig, visueel en makkelijk te begrijpen, zodat het hele productteam kan meebeslissen. Dat maakt productbesluiten transparant.
- **Ondersteun de Product Owner** bij het opbouwen van de roadmap en de backlog, en bij het uitleggen van prioriteiten aan belanghebbenden.
- **Vind richtingen om bij te sturen.**

## In de praktijk

Professor Kano deelt de voorkeuren van klanten in vijf categorieën in.

{% <stages count={5}> %}
{% <stage img="/images/kano-model-must.webp" label="Must-be"> %}
Verwacht. Ontbreekt het, dan volgt teleurstelling.
{% </stage> %}
{% <stage img="/images/kano-model-performance.webp" label="Eendimensionaal"> %}
Beter betekent tevredener.
{% </stage> %}
{% <stage img="/images/kano-model-attractive.webp" label="Aantrekkelijk"> %}
Verrukt, maar wordt niet gemist.
{% </stage> %}
{% <stage img="/images/kano-model-indifferent.webp" label="Onverschillig"> %}
Maakt geen verschil.
{% </stage> %}
{% <stage img="/images/kano-model-reverse.webp" label="Omgekeerd"> %}
Sommige klanten vinden het vervelend.
{% </stage> %}
{% </stages> %}

1. **Must-be** (ook wel musts, basisbehoeften of dissatisfiers): functies die klanten vanzelfsprekend vinden. Als ze goed zijn uitgevoerd, zijn klanten neutraal. Als ze ontbreken of slecht zijn uitgevoerd, zijn klanten erg teleurgesteld.
2. **Eendimensionaal** (ook wel wants, prestatiebehoeften of satisfiers): functies die tot tevredenheid leiden als ze er zijn, en tot ontevredenheid als ze er niet zijn. Hoe beter ze zijn, hoe blijer de klant.
3. **Aantrekkelijk** (ook wel delighters of exciters): functies die tevreden maken als ze er zijn, maar geen ontevredenheid veroorzaken als ze er niet zijn.
4. **Onverschillig** (ook wel neutrals): functies die hoe dan ook geen verschil maken voor de tevredenheid. Het zijn vaak over het hoofd geziene functies, of functies die er voor de besluiten van klanten niet toe doen.
5. **Omgekeerd:** functies die, als ze goed zijn uitgevoerd, sommige klanten ontevreden maken. Die klanten hebben misschien liever iets eenvoudigers.

Zet de functies op een Kano-grafiek, en bespreek in het team in welke categorie elke functie hoort.

{% <example img="/images/kano-model-whiteboard.webp" alt="De oorspronkelijke, met de hand getekende Kano-grafiek op een whiteboard, met de assen Satisfied, Dissatisfied, Not implemented en Fully implemented, en de curves Musts/Basic, Wants/Performance, Exciters/Delighters en Reverse"> %}
#### Getekend op een whiteboard

Een met de hand getekende Kano-grafiek, met vier curves: musts of basisbehoeften (zwart), wants of prestaties (blauw), exciters of delighters (groen), en omgekeerd (rood).
{% </example> %}

{% <example img="/images/kano-model-what-to-build.webp" alt="Een getekende releasedoos met vier donkere vierkantjes met vinkjes, drie blauwe vierkantjes en één gestippeld leeg vierkantje, en een grote gele ster"> %}
#### Besluit wat je bouwt

Zorg dat je product een goede mix van de categorieën heeft:

- **Neem alle must-be-behoeften op** (de donkere vierkantjes met vinkjes). Die zijn verplicht.
- **Neem genoeg eendimensionale en aantrekkelijke functies op** (de blauwe vierkantjes), en optimaliseer ze net genoeg. Het is prima als klanten om meer vragen: als ze nog steeds waarde in het product zien, kun je deze functies in de volgende iteraties verbeteren.
- **Overweeg een delighter** (de ster) in een zeer competitieve markt, om je product te laten opvallen. Onderscheiden je basis- en prestatiefuncties je al, sla de delighters dan over, breng het product zo snel mogelijk uit, en voeg ze in een latere release toe.
{% </example> %}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van het Kano-model met je team, klanten of belanghebbenden.

- [Het Kano-model](https://en.wikipedia.org/wiki/Kano_model) {{ <en /> }} op Wikipedia
- [How-Now-Wow Prioritization Matrix](/nl/practice/how-now-wow-prioritization-matrix/)
- [Impact & Effort Prioritization Matrix](/nl/practice/impact-effort-prioritization-matrix/)
- [Whole Product Plotting](/nl/practice/whole-product-plotting/)
