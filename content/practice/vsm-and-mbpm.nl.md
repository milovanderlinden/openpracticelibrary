---
title: Value Stream Mapping
template: practice.html
lang: nl
date: '2017-09-12T05:00:00+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Maak zichtbaar hoe werk door je systeem stroomt, met metrics om verbeterbeslissingen te onderbouwen.
  authors:
  - sherl0cks
  - mtakane
  - tdbeattie
  - springdo
  - eranderson921
  - stevepereira
  - milovanderlinden
  contributors:
  - author: sherl0cks
    date: '2017-09-12'
  - author: mtakane
    date: '2017-09-12'
  - author: tdbeattie
    date: '2017-09-12'
  - author: springdo
    date: '2017-09-12'
  - author: eranderson921
    date: '2017-09-12'
  - author: stevepereira
    date: '2017-09-12'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - methods
  - measure
  - delivery
  mobiusTag: foundation
  icon: /images/value-stream-mapping-illustration.webp
  jumbotronAlt: Een getekende value stream map - een klantgebouw bovenaan met pijlen naar het eerste en vanaf het laatste van vier procesblokken, gestippelde pijlen en gele wachtrijdriehoeken tussen de blokken, en een tijdlijn eronder met groene werkstappen en oranje wachttijden
  area: discovery-loop-why
  people: 5 to 10
  time: 2 tot 3 dagen
  difficulty: hard
  participants:
  - Business analisten
  - Directeuren
  - Architecten
  - Het team
---
## Introductie

Value Stream Mapping (VSM) is een lean-techniek voor procesverbetering. De waardestroom is de reeks processen, of activiteiten, die samen de goederen of de dienst maken die een organisatie aan haar klant levert.

Een value stream map laat die hele reeks op één pagina zien, vanaf het moment dat een klant ergens om vraagt tot het moment dat die het ontvangt. Het geeft het grote overzichtsbeeld dat leidinggevenden nodig hebben om strategische beslissingen te nemen in een bredere transformatie.

De techniek komt voort uit de diagrammen voor "materiaal- en informatiestroom" van Toyota, beschreven in het boek Lean Thinking, en werd populair door het boek Learning to See.

## Waarom?

Bij het leveren van software is VSM een uitstekend hulpmiddel om naar een bestaand leveringsproces als geheel te kijken: van het bepalen van eisen en het inrichten van infrastructuur tot het ontwikkelen en releasen van de applicatie.

Een value stream map helpt om:

- een gedeeld begrip op te bouwen van hoe waarde echt geleverd wordt
- duidelijkheid, overeenstemming en urgentie voor verbetering te scheppen
- breuken, dubbel werk en onnodige complicaties bloot te leggen
- concrete verbeterplannen te maken, gebaseerd op data
- in systemen te denken, zodat het verbeteren van één deel de hele stroom niet slechter maakt

## In de praktijk

{% <stages> %}
{% <stage img="/images/value-stream-mapping-walk.webp" label="Loop de stroom af"> %}
Volg één aanvraag van begin tot eind
{% </stage> %}
{% <stage img="/images/value-stream-mapping-measure.webp" label="Meten"> %}
Leg proces- en wachttijden vast
{% </stage> %}
{% <stage img="/images/value-stream-mapping-waste.webp" label="Verspilling vinden"> %}
Zie wachtrijen, overdrachten en herstelwerk
{% </stage> %}
{% <stage img="/images/value-stream-mapping-future.webp" label="Toekomstige situatie"> %}
Ontwerp een betere stroom en plan die
{% </stage> %}
{% </stages> %}

{% <example img="/images/value-stream-mapping-current-state.webp" alt="Een getekende value stream map: een klantgebouw bovenaan, een pijl daarvandaan naar het eerste van vier procesblokken en van het laatste blok terug, gestippelde pijlen en gele wachtrijdriehoeken tussen de blokken, en een tijdlijn eronder met groene stappen voor werk en oranje lijnen voor wachten"> %}
### De kaart van de huidige situatie

Teken de klant bovenaan. Teken daaronder de belangrijkste processen van links naar rechts, meestal vijf tot vijftien, met de stroom van werk ertussen. Markeer de wachtrijen van werk dat tussen processen wacht.

Noteer onder elk proces de gegevens: de doorlooptijd (vanaf het moment dat werk binnenkomt tot het verder gaat), de procestijd (de tijd die er echt aan gewerkt wordt) en het percentage werk dat compleet en correct binnenkomt.

De tijdlijn onderaan telt die op. De meeste teams zijn verrast als ze zien hoe klein de werktijd is vergeleken met de wachttijd.
{% </example> %}

{% <steps> %}
1. **Kies de waardestroom.** Kies één product of dienst, en spreek af waar de stroom begint en eindigt.
2. **Haal de juiste mensen erbij.** Nodig mensen uit die het werk doen in elk deel van de stroom, en een leidinggevende die met het resultaat aan de slag kan.
3. **Breng de huidige situatie in kaart.** Loop samen door de stroom en teken elk proces, de overdrachten en de informatiestroom.
4. **Voeg de metrics toe.** Leg voor elk proces de doorlooptijd, de procestijd en het percentage compleet en correct vast, en tel ze op in de tijdlijn.
5. **Ontwerp de toekomstige situatie.** Teken hoe de stroom zou moeten werken, met minder wachten, minder overdrachten en minder herstelwerk.
6. **Plan de verbeteringen.** Maak van de verschillen tussen de twee kaarten een plan met eigenaren en data.
{% </steps> %}

### Materialen

Sommige teams werken liever met whiteboards, maar de meeste gebruiken papier en plakbriefjes:

- een rol tekenpapier of een lege wand, 2 tot 2,5 meter breed, afhankelijk van de ruimte
- grote plakbriefjes in verschillende kleuren, zoals 10 bij 15 cm
- stiften voor de plakbriefjes
- een potlood en gum om lijnen tussen de plakbriefjes te trekken

Werkt het team op afstand, gebruik dan een gedeeld online whiteboard.

### Hoe het samenhangt

VSM gaat goed samen met [Metrics Based Process Mapping (MBPM)](/nl/practice/metrics-based-process-mapping/). Samen laat VSM de stroom van waarde op hoofdlijnen zien om strategische verbeteringen te maken, en laat MBPM de gedetailleerde stroom binnen een deel ervan zien om tactische verbeteringen te maken.

Voor een snellere, lichtere versie, zie [Rapid Value Stream Mapping](/nl/practice/rapid-value-stream-mapping/). Om je te richten op de ene stap die de hele stroom beperkt, zie [The Theory of Constraints](/practice/the-theory-of-constraints/) {{ <en /> }}.

## Links die we aanraden

- [Value Stream Mapping and Process Mapping](https://vimeo.com/149407030) {{ <en /> }}, webinar van Karen Martin
- [VSM and MBPM: when you opt for each](https://www.slideshare.net/slideshow/vsmmbpmwhenyouoptforeach/56277850) {{ <en /> }}, slides van Karen Martin
- [Value Stream Mapping](https://tkmg.com/books/value-stream-mapping/) {{ <en /> }}, boek van Karen Martin en Mike Osterling
- [Value Streams are Made of People](https://lizkeogh.com/value-streams-are-made-of-people/) {{ <en /> }} van Liz Keogh
- [Lean Thinking](https://www.lean.org/store/book/lean-thinking-2nd-edition/) {{ <en /> }} van James P. Womack en Daniel T. Jones
- [Learning to See](https://www.lean.org/store/workbooks/learning-to-see/) {{ <en /> }} van Mike Rother en John Shook
- [How to apply a design thinking, HCD, UX or any creative process from scratch](https://medium.com/digital-experience-design/how-to-apply-a-design-thinking-hcd-ux-or-any-creative-process-from-scratch-b8786efbf812) {{ <en /> }}, over het Double Diamond-ontwerpmodel
