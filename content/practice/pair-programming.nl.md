---
title: Pair Programming
template: practice.html
lang: nl
date: '2019-05-09T21:15:43.697000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Meer kennis delen en betere communicatie tussen teamleden
  authors:
  - syvanen
  - trncb
  - mabulgu
  - hsavolai
  - mvmaestri
  - ilaria66
  - jonathanjohnston
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2019-05-09'
  - author: trncb
    date: '2019-05-09'
  - author: mabulgu
    date: '2019-05-09'
  - author: hsavolai
    date: '2019-05-09'
  - author: mvmaestri
    date: '2019-05-09'
  - author: ilaria66
    date: '2019-05-09'
  - author: jonathanjohnston
    date: '2019-05-09'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - methods
  - culture
  - delivery
  mobiusTag: foundation
  icon: /images/pair-programming-illustration.webp
  jumbotronAlt: Twee getekende mensen aan één bureau met één scherm met codehaken; de persoon links heeft het toetsenbord, naast de persoon rechts staat een kompas, en een pijl boven het scherm laat zien dat ze wisselen
  people: '2'
  time: Van een uur tot een hele dag, met pauzes
  participants:
  - Twee teamleden
  area: foundation-culture-and-collaboration
  perspectives: []
  difficulty: easy
---

## Introductie

Bij pair programming werken twee teamleden samen aan één taak op één werkplek: één scherm, één toetsenbord en muis. Eén van hen typt, de ander denkt vooruit en kijkt mee, en ze wisselen vaak van rol.

## Waarom?

- **Kennis delen:** wat de één weet, leert de ander al doende, zodat kennis niet bij één persoon blijft hangen.
- **Hogere kwaliteit:** het werk wordt beoordeeld en verbeterd terwijl het wordt gedaan.
- **Vertrouwen:** zo nauw samenwerken bouwt vertrouwen op tussen teamleden.
- **Snellere doorstroming:** er is geen wachten op een review achteraf. De review gebeurt terwijl de code wordt geschreven, dus het werk is eerder af.

{% <example img="/images/pair-programming-async-vs-pair.webp" alt="Twee getekende tijdlijnen. Bovenaan twee mensen met elk één lange balk: korte stukken werk kaatsen met stippellijnen heen en weer tussen hen, met lange wachttijden ertussen, en eronder een lange dubbele pijl. Onderaan werkt een groepje zonder onderbreking aan één balk, met een korte dubbele pijl en een groen vinkje" wide={true}> %}
#### Wachten op reviews, of pairen

Bovenaan schrijft één persoon code en vraagt de ander om een review. Elke vraag en wijziging kaatst heen en weer, met wachten ertussen, dus het werk duurt lang voordat het af is. Onderaan doet het tweetal de review tijdens het werk, en is het veel eerder klaar.
{% </example> %}

## In de praktijk

{% <example img="/images/pair-programming-driver-navigator.webp" alt="Twee getekende mensen aan een bureau met één scherm. Boven de persoon links, die het toetsenbord heeft, een ballon met codehaken; boven de persoon rechts een ballon met een kompas, een vlag en een gestippelde route"> %}
#### Driver en navigator

- **De driver** (links) heeft toetsenbord en muis, en richt zich op het werk dat voorligt: de code schrijven.
- **De navigator** (rechts) richt zich op het grotere geheel: de code beoordelen terwijl die wordt geschreven, het doel voor ogen houden, en zorgen dat de huidige taak eraan bijdraagt.
{% </example> %}

{% <stages count={5}> %}
{% <stage img="/images/pair-programming-task.webp" label="Kies een taak"> %}
Eén tegelijk.
{% </stage> %}
{% <stage img="/images/pair-programming-roles.webp" label="Neem rollen"> %}
Driver en navigator.
{% </stage> %}
{% <stage img="/images/pair-programming-review.webp" label="Review"> %}
Al doende.
{% </stage> %}
{% <stage img="/images/pair-programming-switch.webp" label="Wissel"> %}
Ongeveer elke 15 minuten.
{% </stage> %}
{% <stage img="/images/pair-programming-integrate.webp" label="Integreer"> %}
Klein, vaak.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Kies samen een taak,** en spreek af hoe "klaar" eruitziet.
2. **Neem rollen.** Eén persoon is driver, achter het toetsenbord; de ander navigeert.
3. **Doe de review al doende.** De navigator beoordeelt het werk terwijl het wordt gedaan, stelt vragen, en houdt het doel in het oog.
4. **Wissel vaak van rol,** bijvoorbeeld elke 15 minuten, zodat jullie allebei beide kanten van het werk ervaren.
5. **Integreer vaak.** Commit en integreer kleine wijzigingen; de review is al gebeurd.
{% </steps> %}

### Wat pairen niet is

Bij pairen werk je samen aan de taak, als gelijken. Het is niet dat één persoon het domein uitlegt, mentort, de eigen code laat zien, om bevestiging vraagt, of op zoek gaat naar bugs in afgeronde code. Daarvoor passen andere praktijken beter, zoals [Mentorship](/practice/mentorship/) {{ <en /> }} of een [Code Review](/practice/code-review/) {{ <en /> }}.

### Pairen op afstand

- **Deel dezelfde tools,** voor code, documenten en een whiteboard, zodat wisselen makkelijk is.
- **Houd camera's aan,** en gebruik een doorlopend videogesprek, zodat het voelt alsof je in dezelfde ruimte zit. Breakout rooms werken goed voor meerdere tweetallen.
- **Eén gedeeld scherm:** wie driver is, deelt het eigen scherm, zodat duidelijk is waar de focus ligt.
- **Wissel vaak:** korte beurten houden allebei betrokken.
- **Stilte is prima:** je hoeft niet de hele tijd te praten. Momenten van stil nadenken en werken zijn normaal.

Met meer dan twee mensen, zie [Mob Programming](/nl/practice/mob-programming/).

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Pair Programming met je team, klanten of belanghebbenden.

- [Pair programming](https://en.wikipedia.org/wiki/Pair_programming) {{ <en /> }} op Wikipedia
- [The last unicorn developer: pairing and mobbing](https://medium.com/@springdo/the-last-unicorn-developer-pairing-and-mobbing-c2caaa29b54) {{ <en /> }} op Medium
- [The unwritten manual for pair programming](https://speakerdeck.com/lemiorhan/unwritten-manual-for-pair-programming) {{ <en /> }} op Speaker Deck
- [De blog van Dragan Stepanovic](https://draganstepanovic.com/) {{ <en /> }}, over pairen, mobben en asynchrone code reviews
- [Mob Programming](/nl/practice/mob-programming/)
