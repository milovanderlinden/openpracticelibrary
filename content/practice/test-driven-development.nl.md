---
title: Test Driven Development
template: practice.html
lang: nl
date: '2018-09-10T11:36:21.873000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Je software verbeteren in korte ontwikkelcycli.
  authors:
  - syvanen
  - zenigata
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2018-09-10'
  - author: zenigata
    date: '2018-09-10'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - methods
  - foundation
  - delivery
  mobiusTag: foundation
  icon: /images/test-driven-development-illustration.webp
  jumbotronAlt: Een scherm met een codesymbool binnen een cyclus van drie pijlen die een rode cirkel met een kruis, een groene cirkel met een vinkje en een blauwe cirkel met een moersleutel verbinden
  people: 1+
  time: Minuten per cyclus, doorlopend
  difficulty: moderate
  participants:
  - Ontwikkelaars
  area: foundation-technical
---
## Introductie

Test Driven Development (TDD) is een manier om software te ontwikkelen door een heel korte cyclus te herhalen. Elke eis wordt eerst omgezet in een test, en pas daarna wordt de code geschreven die voor die test slaagt. Dat geeft de ontwikkelaar een vangnet, dat bugs buiten houdt en het veilig maakt om de code te verbeteren.

Dat is het tegenovergestelde van ontwikkelen waarbij code toegevoegd kan worden zonder bewijs dat ze aan de eisen voldoet.

## Waarom?

- **Kleine stappen.** Ontwikkelaars maken kleine verbeteringen, omdat de code eerst alleen voor de test hoeft te slagen.
- **Modulaire, flexibele code.** Code groeit in kleine, onafhankelijke eenheden.
- **Snelle feedback.** De tests vertellen je meteen of je laatste wijziging, of refactoring, iets kapot heeft gemaakt dat eerst werkte.
- **Een gedetailleerde specificatie.** Samen beschrijven de tests precies wat de code doet.

## In de praktijk

{% <example img="/images/test-driven-development-cycle.webp" alt="Een cyclus van drie pijlen rond een scherm met een codesymbool: van een rode cirkel met een kruis, naar een groene cirkel met een vinkje, naar een blauwe cirkel met een moersleutel, en terug naar rood"> %}
### Rood, groen, refactor

TDD volgt een cyclus van drie stappen, die elk maar minuten duren. Rood: een nieuwe test faalt. Groen: de eenvoudigste code laat hem slagen. Refactor: je ruimt de code op, terwijl alle tests groen blijven. Daarna begin je opnieuw met het volgende kleine stukje gedrag.
{% </example> %}

{% <stages> %}
{% <stage img="/images/test-driven-development-red.webp" label="Rood"> %}
Schrijf een falende test
{% </stage> %}
{% <stage img="/images/test-driven-development-green.webp" label="Groen"> %}
Laat hem slagen
{% </stage> %}
{% <stage img="/images/test-driven-development-refactor.webp" label="Refactor"> %}
Ruim de code op
{% </stage> %}
{% <stage img="/images/test-driven-development-repeat.webp" label="Herhaal"> %}
Volgende kleine stap
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Schrijf een test.** Kies het volgende kleine stukje gedrag, en schrijf er een test voor. Voer hem uit, en controleer dat hij om de juiste reden faalt.
2. **Laat hem slagen.** Schrijf de eenvoudigste code die de test laat slagen. Voeg niet meer toe dan de test vraagt.
3. **Refactor.** Verbeter de code en de tests, haal dubbelingen weg en maak namen duidelijker. Voer na elke wijziging alle tests uit, en houd ze groen.
4. **Herhaal.** Ga verder met de volgende test, in kleine stappen, tot de feature af is.
{% </steps> %}

TDD werkt goed samen met [Pair Programming](/nl/practice/pair-programming/), en de tests worden onderdeel van de [Test Automation](/practice/test-automation/) {{ <en /> }} in je pipeline.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Test Driven Development met je team, klanten of belanghebbenden.

- [Test-driven development](https://en.wikipedia.org/wiki/Test-driven_development) {{ <en /> }} op Wikipedia
- [Programmer Test Principles](https://medium.com/@kentbeck_7670/programmer-test-principles-d01c064d7934) {{ <en /> }} van Kent Beck
- [Test Automation](/practice/test-automation/) {{ <en /> }}
- [Behavior-Driven Development](/nl/practice/behavior-driven-development/)
