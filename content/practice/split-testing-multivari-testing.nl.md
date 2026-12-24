---
title: Split Testing - Multivariate Testing
template: practice.html
lang: nl
date: '2018-12-17T21:55:06.953000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Test kwantitatief hoe meerdere factoren het succes van een ontwerp beïnvloeden
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-17'
  - author: milovanderlinden
    date: '2026-12-24'
  area: delivery-measure-and-learn
  perspectives:
  - product-ownership
  icon: /images/multivariate-testing-illustration.webp
  jumbotronAlt: Een getekende groep mensen die uitwaaiert over vier versies van een webpagina, die een oranje cirkel of een rode driehoek combineren met een groene vierkante of blauwe afgeronde knop, naast een staafdiagram waarin één staaf veel hoger is en een groen vinkje heeft
  people: 2+
  time: 2 tot 12 weken
  difficulty: hard
  participants:
  - Product Owner
  - Data scientist
  - UX-designer
  - DevOps-team
  tags:
  - validate
  - measure
  mobiusTag: delivery
---

## Introductie

Multivariate testing, ook wel multi-variable testing genoemd, laat zien hoe meerdere factoren samen beïnvloeden hoe goed een product presteert.

In een [A/B-test](/nl/practice/split-testing-a-b-testing/) vergelijk je twee versies die in één factor verschillen. In een multivariate test verschillen de versies in meerdere factoren tegelijk, bijvoorbeeld zowel de hoofdafbeelding als de knop. Net als bij A/B-testen draaien alle versies live in productie, en worden gebruikers willekeurig naar een ervan gestuurd.

## Waarom?

- **Bespaart tijd en moeite:** als er veel factoren meespelen, kost het een enorm aantal A/B-tests om ze een voor een te testen, of wordt het onmogelijk.
- **Laat zien hoe factoren op elkaar inwerken:** een A/B-test kan je niet vertellen of twee wijzigingen elkaar versterken of opheffen. Een multivariate test wel.
- **Vindt de beste combinatie:** het resultaat vertelt je welke combinatie van factoren, zoals functies, het best presteert.

Daarmee is het een belangrijke praktijk als je besluit of je een product moet bijsturen (pivot).

## In de praktijk

{% <stages count={5}> %}
{% <stage img="/images/multivariate-testing-factors.webp" label="Factoren"> %}
Wat je varieert
{% </stage> %}
{% <stage img="/images/multivariate-testing-combine.webp" label="Combineren"> %}
Versies bouwen
{% </stage> %}
{% <stage img="/images/multivariate-testing-split.webp" label="Verdelen"> %}
Willekeurige gebruikers
{% </stage> %}
{% <stage img="/images/multivariate-testing-analyse.webp" label="Analyseren"> %}
Effecten en samenspel
{% </stage> %}
{% <stage img="/images/multivariate-testing-best.webp" label="Beste"> %}
Winnende combinatie
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Kies de factoren.** Kies de factoren waarvan je denkt dat ze de prestaties beïnvloeden, en de waarden die je voor elk wilt testen, bijvoorbeeld twee hoofdafbeeldingen en twee knopstijlen.
2. **Bouw de versies.** Combineer de waarden tot versies van het product. Twee factoren met elk twee waarden geven vier versies.
3. **Verdeel het verkeer.** Maak alle versies beschikbaar in productie en stuur elke gebruiker willekeurig naar een ervan. Verzamel de ruwe gegevens over hoe gebruikers met elke versie omgaan.
4. **Analyseer de resultaten.** Gebruik variantieanalyse (ANOVA, of MANOVA voor meerdere uitkomsten) om het effect van elke factor te vinden, en van de factoren samen.
5. **Kies de beste combinatie.** Rol de versie uit die het best presteert, en gebruik die als begin van je volgende test.
{% </steps> %}

Een multivariate test vraagt veel meer verkeer dan een A/B-test, omdat de gebruikers over meer versies verdeeld worden. Zonder genoeg gegevens voor statistisch significante resultaten zijn de resultaten niet representatief voor al je gebruikers, en betekenen ze weinig.

{% <example img="/images/multivariate-testing-factorial.webp" alt="Een getekende vergelijking: links vier versies van een webpagina die twee afbeeldingen en twee knoppen combineren, elk met een groen vinkje; rechts dezelfde vier, maar alleen twee zijn duidelijk en afgevinkt, terwijl de andere twee vervaagd zijn"> %}
### Volledig of gedeeltelijk?

- **Full factorial testing** test elke mogelijke combinatie van de factoren (links). Het geeft het meest complete antwoord, maar vraagt het meeste verkeer.
- **Fractional factorial testing** test alleen een deel van de combinaties (rechts), zo gekozen dat je de hoofdeffecten nog kunt schatten.
- **Taguchi testing** kiest de gedeeltelijke set combinaties met heuristieken of andere methodes.
{% </example> %}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Split Testing - Multivariate Testing met je team, klanten of belanghebbenden.

- [Multivariate testing 101: a scientific method of optimizing design](https://www.smashingmagazine.com/2011/04/multivariate-testing-101-a-scientific-method-of-optimizing-design/) {{ <en /> }} door Paras Chopra, op Smashing Magazine
- [Multivariate testing in action: five simple steps to increase conversion rates](https://www.smashingmagazine.com/2010/11/multivariate-testing-in-action-five-simple-steps-to-increase-conversion-rates/) {{ <en /> }} door Paras Chopra, op Smashing Magazine
- [Split Testing - A/B Testing](/nl/practice/split-testing-a-b-testing/)
- [Design of Experiments](/nl/practice/design-of-experiments/)
