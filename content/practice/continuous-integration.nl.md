---
title: Continuous Integration
template: practice.html
lang: nl
date: '2018-08-10T12:22:43+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Lever kleine, frequente wijzigingen in plaats van grote, zeldzame wijzigingen
  authors:
  - tdbeattie
  - rdebeasi
  - mtakane
  - springdo
  - zenigata
  - rmarting
  - itblaked
  - milovanderlinden
  contributors:
  - author: tdbeattie
    date: '2018-08-10'
  - author: rdebeasi
    date: '2018-08-10'
  - author: mtakane
    date: '2018-08-10'
  - author: springdo
    date: '2018-08-10'
  - author: zenigata
    date: '2018-08-10'
  - author: rmarting
    date: '2018-08-10'
  - author: itblaked
    date: '2018-08-10'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/continuous-integration-illustration.webp
  difficulty: moderate
  participants:
  - Teamleden
  area: foundation-technical
  people: 1+
  time: Minuten
  jumbotronAlt: Een dikke blauwe hoofdlijn met een pijl. Vijf korte gekleurde takken gaan eruit en komen er iets verderop weer in samen, elk met een groen vinkje
---
## Introductie

Bij Continuous Integration (CI) leveren ontwikkelaars kleine, frequente wijzigingen in plaats van grote, zeldzame. Elke wijziging wordt samengevoegd in de gedeelde main branch, en elke keer draaien er geautomatiseerde buildstappen en tests om te zorgen dat de code nog werkt zoals verwacht. Dat gebeurt vele keren per dag, zodat de codebase doorlopend geïntegreerd wordt, in plaats van in één grote en pijnlijke stap aan het eind.

{% <example img="/images/continuous-integration-small-changes.webp" alt="Twee manieren van werken. Boven: zes korte takken gaan uit de hoofdlijn en komen snel terug, elk met een groen vinkje. Onder: drie lange takken, elk met veel commits, komen allemaal op hetzelfde punt terug, gemarkeerd met een rood uitroepteken" wide={true}> %}
#### Klein en vaak, niet groot en zelden

Als werk wekenlang op een aparte branch blijft, komen alle wijzigingen bij het samenvoegen in één keer bij elkaar. Conflicten stapelen zich op, en als de build breekt, weet niemand welke wijziging het deed. Als elke wijziging klein is en binnen een dag samengevoegd wordt, wordt ze op zichzelf gecontroleerd, en wordt een probleem gevonden terwijl de ontwikkelaar nog weet wat er veranderd is.
{% </example> %}

## Waarom?

- **Minder bezigheidswerk, betere software.** Geautomatiseerd testen vervangt repetitieve handmatige controles, en vangt fouten op voordat ze bij iemand anders komen.
- **Minder integratieproblemen.** Kleine, regelmatige commits betekenen kleine, makkelijke merges.
- **Snellere feedback.** Een ontwikkelaar weet binnen minuten of een wijziging samenwerkt met die van alle anderen.
- **Makkelijker voor nieuwkomers.** Snelle feedback maakt het veilig voor nieuwe bijdragers om hun eerste wijzigingen te maken.
- **Het is leuk!** Werkende software in kleine stappen opleveren is leuker dan wachten tot iemand een gigantische wijziging met de hand test.
- **Het fundament voor wat volgt.** [Continuous Delivery](/nl/practice/continuous-delivery/) en [Continuous Deployment](/nl/practice/continuous-deployment/) bouwen erop voort.

## In de praktijk

{% <stages> %}
{% <stage img="/images/continuous-integration-code.webp" label="1 · Code"> %}
Maak een kleine wijziging op een kortlevende branch.
{% </stage> %}
{% <stage img="/images/continuous-integration-review.webp" label="2 · Review"> %}
Een collega reviewt en accepteert haar.
{% </stage> %}
{% <stage img="/images/continuous-integration-build.webp" label="3 · Bouwen en testen"> %}
De automatisering bouwt en test haar.
{% </stage> %}
{% <stage img="/images/continuous-integration-feedback.webp" label="4 · Feedback"> %}
Groen: samenvoegen. Rood: eerst repareren.
{% </stage> %}
{% </stages> %}

{% <example img="/images/continuous-integration-loop.webp" alt="Vijf kaarten in een lus: codehaken voor een kleine wijziging, een collega met een vinkje voor de review, een tandwiel voor de build, een kolf voor de tests en drie vinkjes voor de feedback. Een gestippelde pijl loopt van de feedback terug naar de code. Daaronder een groen vinkje en een rood kruis" wide={true}> %}
#### De integratielus

De lus is bewust kort: een kleine wijziging, een snelle review, een automatische build en test, en binnen minuten een antwoord. Groen betekent dat de wijziging is samengevoegd en de ontwikkelaar aan de volgende begint. Rood betekent dat repareren voorgaat, voordat iemand er meer bovenop bouwt.
{% </example> %}

De tests en buildstappen draaien meestal op een automatiseringsserver zoals [Jenkins](https://www.jenkins.io/) {{ <en /> }} of [Travis CI](https://www.travis-ci.com/) {{ <en /> }}, of in de pipelines die bij codeplatforms horen, zoals [GitLab CI/CD](https://docs.gitlab.com/ci/) {{ <en /> }} en [GitHub Actions](https://docs.github.com/en/actions) {{ <en /> }}. Er zijn ook cloud-native oplossingen voor Kubernetes, zoals [Tekton](https://tekton.dev/) {{ <en /> }}.

{% <steps> %}
1. **Houd alles in versiebeheer.** De code, de tests, de buildscripts en de pipeline zelf, zoals bij [Everything as Code](/nl/practice/everything-as-code/).
2. **Automatiseer de build.** Eén commando, of één push, bouwt de software vanaf nul, zonder handmatige stappen.
3. **Laat de build zichzelf testen.** Voeg geautomatiseerde tests toe die bij elke build draaien. [Test-Driven Development](/nl/practice/test-driven-development/) helpt je die samen met de code te laten groeien.
4. **Voeg minstens één keer per dag samen in main.** Houd branches kortlevend. Onaf werk kan achter [feature toggles](/nl/practice/feature-toggles/) verborgen worden in plaats van op een branch te wachten.
5. **Voer de controles uit bij elke wijziging,** voor en na het samenvoegen. Een [code review](/nl/practice/code-review/), of [pairen](/nl/practice/pair-programming/), voegt een tweede paar ogen toe.
6. **Houd het snel.** Mik op feedback binnen ongeveer tien minuten. Voer de snelste tests eerst uit, en verplaats trage tests naar een latere fase.
7. **Repareer een kapotte build meteen.** Een rode main branch is de eerste prioriteit van het team, omdat niemand veilig kan integreren tot hij weer groen is.
{% </steps> %}

## Media

{{ <podcast url="https://anchor.fm/openpracticelibrary/episodes/CICD-w-Tyler-Auerbeck-ejr13l" title="CI/CD with Tyler Auerbeck" show="Open Practice Podcast" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Continuous Integration met je team, klanten of belanghebbenden.

- [Continuous Integration](https://martinfowler.com/articles/continuousIntegration.html) {{ <en /> }}, van Martin Fowler
- [Trunk Based Development](https://trunkbaseddevelopment.com/) {{ <en /> }}
- [Jenkins](https://www.jenkins.io/) {{ <en /> }}
- [Travis CI](https://www.travis-ci.com/) {{ <en /> }}
- [Tekton](https://tekton.dev/) {{ <en /> }}
- [Documentatie van GitLab CI/CD](https://docs.gitlab.com/ci/) {{ <en /> }}
- [Documentatie van GitHub Actions](https://docs.github.com/en/actions) {{ <en /> }}
