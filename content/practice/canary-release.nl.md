---
title: Canary Release
template: practice.html
lang: nl
date: '2018-12-18T19:00:46.071000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Een klein aantal echte gebruikers kennis laten maken met een nieuwe versie
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - learn
  mobiusTag: delivery
  icon: /images/canary-release-illustration.webp
  jumbotronAlt: Gebruikers verbinden met een router, die 95 procent van het verkeer via een dikke lijn naar versie 1.0 stuurt en 5 procent via een dunne lijn naar versie 1.1. Een gele kanarie zit boven op versie 1.1
  participants:
  - DevOps-team
  area: delivery-measure-and-learn
  people: 2+
  time: 2+ uur
  perspectives:
  - product-ownership
  difficulty: moderate
---

## Introductie

Mijnwerkers namen vroeger een kanarie in een kooitje mee de kolenmijn in. De vogel reageerde op gevaarlijke gassen lang voordat die levensgevaarlijk werden voor de mijnwerkers: een vroege waarschuwing, op tijd om naar buiten te gaan.

Een Canary Release brengt die vroege waarschuwing naar software. Het is een vorm van [Continuous Delivery](/nl/practice/continuous-delivery/) waarbij maar een klein deel van de echte gebruikers van een product de nieuwe versie krijgt. Het team let op regressies, prestatieproblemen en andere nadelige effecten, en kan die gebruikers makkelijk terugzetten naar de oude, werkende versie als er een probleem opduikt. Gaat alles goed, dan gaan er steeds meer gebruikers naar de nieuwe versie, totdat iedereen erop zit.

## Waarom?

- **Snelle feedback uit echt gebruik.** Dit is een praktijk met een feedbacklus: het team krijgt snel feedback op de wijzigingen uit het echte gebruik. Het maakt [Continuous Delivery](/nl/practice/continuous-delivery/) mogelijk.
- **Veiligheid door gefaseerd uitrollen.** Het aantal gebruikers op de nieuwe versie groeit geleidelijk, terwijl het team de prestaties van het platform en de risico's van regressies, traagheid of zelfs downtime nauwlettend volgt.
- **De meeste klanten merken nooit een probleem.** Als er nadelige effecten opduiken, draait het team de release terug voordat het merendeel van de klanten er last van heeft, ook al is het maar kort.

## In de praktijk

{% <stages> %}
{% <stage img="/images/canary-release-deploy.webp" label="1 · Uitrollen naast de oude versie"> %}
De nieuwe versie draait, maar nog geen enkele gebruiker ziet haar.
{% </stage> %}
{% <stage img="/images/canary-release-expose.webp" label="2 · Een paar gebruikers sturen"> %}
Een klein deel van de echte gebruikers krijgt de nieuwe versie.
{% </stage> %}
{% <stage img="/images/canary-release-monitor.webp" label="3 · Volgen en vergelijken"> %}
Fouten, responstijden en middelen, naast de oude versie.
{% </stage> %}
{% <stage img="/images/canary-release-grow.webp" label="4 · Uitbreiden, of terugdraaien"> %}
Bij elke stap meer gebruikers, totdat iedereen erop zit.
{% </stage> %}
{% </stages> %}

<p class="practice-credit">De kanarie in de tekeningen is gebaseerd op <a href="https://commons.wikimedia.org/wiki/File:Domestic_canary_silhouette.svg">Domestic canary silhouette</a> van Skimel. De tekeningen met de kanarie vallen onder <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</p>

### Stap voor stap

{% <steps> %}
1. **Rol de nieuwe versie uit naast de oude.** Beide versies draaien in productie. De router, load balancer of een [feature toggle](/nl/practice/feature-toggles/) bepaalt welke gebruikers welke versie krijgen.
2. **Laat een kleine groep gebruikers de nieuwe versie zien.** Begin met een klein percentage, of met een groep die je kiest, zoals je eigen medewerkers of één regio.
3. **Volg en vergelijk.** Houd de foutpercentages, responstijden en het gebruik van middelen van de nieuwe versie in de gaten, en vergelijk ze met de oude. Spreek vooraf af wat als probleem telt.
4. **Breid stap voor stap uit, of draai terug.** Ziet alles er goed uit, zet dan meer gebruikers over op de nieuwe versie, en controleer opnieuw. Gaat er iets mis, zet de gebruikers dan meteen terug op de oude versie.
{% </steps> %}

{% <example img="/images/canary-release-rollout.webp" alt="Een uitrolplan in vijf stappen: 1 procent, medewerkers en testaccounts, een uur lang; 5 procent, één regio, een dag lang; 25 procent, meer regio's, een dag lang; 50 procent, de helft van alle gebruikers, een dag lang; daarna 100 procent, iedereen. Tussen elke stap zit een controle. Faalt een controle, dan gaat iedereen terug naar versie 1.0" wide={true}> %}
#### Een uitrolplan

Een voorbeeld van hoe een team de stappen van een Canary Release kan plannen. Tussen elke stap toetst het team de monitoring aan grenzen die het vooraf heeft afgesproken. Als een controle faalt, gaat iedereen terug naar de oude versie, en onderzoekt het team het probleem voordat het opnieuw probeert.
{% </example> %}

### Hoe het samenhangt met andere praktijken

{% <options count={3}> %}
{% <option> %}
#### A/B-testen

Net als een Canary Release laat [A/B-testen](/nl/practice/split-testing-a-b-testing/) maar een deel van de gebruikers iets nieuws zien. Maar bij A/B-testen vergelijk je meestal kleine aanpassingen aan een bestaande functie, om de bedrijfsresultaten te verbeteren. Een Canary Release kan een compleet nieuwe versie zijn, en gaat over technische prestaties.
{% </option> %}
{% <option> %}
#### Dark Launches

Een [Dark Launch](/nl/practice/dark-launches/) laat ook een deel van de gebruikers een nieuwe functie zien. Die richt zich op hoe gebruikers op de functie reageren en hoe ze haar gebruiken. Een Canary Release richt zich op de technische prestaties van het gewijzigde product, of van een functie die in de architectuur te isoleren is.
{% </option> %}
{% <option> %}
#### Blue Green Deployments

[Blue Green Deployments](/nl/practice/blue-green-deployments/) schakelen alle gebruikers tegelijk om naar de nieuwe versie, met direct een weg terug. Een Canary Release brengt gebruikers geleidelijk over.
{% </option> %}
{% </options> %}

[Feature Toggles](/nl/practice/feature-toggles/) zijn een ondersteunende praktijk: ze maken het mogelijk Canary Releases in bestaande producten toe te passen.

## Media

{{ <youtube id="FT2O-qLj9Hc" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van de Canary Release met je team, klanten of belanghebbenden.

- [Canary Release](https://martinfowler.com/bliki/CanaryRelease.html) {{ <en /> }} door Danilo Sato, op de site van Martin Fowler
- [Blue-green Deployments, A/B Testing, and Canary Releases](http://blog.christianposta.com/deploy/blue-green-deployments-a-b-testing-and-canary-releases/) {{ <en /> }} door Christian Posta
- [Continuous Delivery](/nl/practice/continuous-delivery/)
- [Split Testing A B Testing](/nl/practice/split-testing-a-b-testing/)
- [Dark Launches](/nl/practice/dark-launches/)
- [Blue Green Deployments](/nl/practice/blue-green-deployments/)
- [Feature Toggles](/nl/practice/feature-toggles/)
