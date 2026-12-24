---
title: Chaos Engineering
template: practice.html
lang: nl
date: '2022-07-22T09:16:22.656000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Chaos engineering is een manier om gedistribueerde software te testen door bewust storingen en foutscenario's te veroorzaken, om te controleren of de software bestand is tegen willekeurige verstoringen.
  authors:
  - sebw
  - milovanderlinden
  contributors:
  - author: sebw
    date: '2022-07-22'
  - author: milovanderlinden
    date: '2026-12-24'
  mobiusTag: delivery
  icon: /images/chaos-engineering-illustration.webp
  jumbotronAlt: Drie servers achter een load balancer. Een bliksemschicht treft de middelste server, die doorgestreept is. De andere twee blijven draaien, en een dashboard toont een stabiele lijn, ruim onder de grens
  participants: []
---

## Introductie

Wat gebeurt er als midden op de dag een server uitvalt? Met Chaos Engineering wacht je niet af tot je het merkt. Het is een praktijk waarin een organisatie het onvoorspelbare probeert te voorspellen, door met opzet storingen te veroorzaken op productiesystemen, om te zien hoe ze de chaos doorstaan. Het helpt om veerkracht op te bouwen tegen storingen in de infrastructuur, het netwerk en de applicaties.

Tests, bijvoorbeeld bij [test-driven development](/practice/test-driven-development/) {{ <en /> }}, controleren meestal op fouten die je kunt voorspellen: dat 2 + 2 = 4, of dat een database beschikbaar is voordat je ernaar schrijft. Chaos engineering gaat verder, met verstoringen waardoor applicaties op onvoorspelbare manieren reageren. Als een verstoring een probleem veroorzaakt, wordt de applicatie verbeterd zodat ze dat specifieke foutscenario doorstaat.

## Waarom?

- **Applicaties verbeteren.** Ontwikkelaars kunnen hun applicaties bestand maken tegen foutscenario's die moeilijk na te bootsen zijn in een CI/CD-pipeline.
- **Testen wat pipelines niet kunnen.** Beheer kan foutscenario's testen die moeilijk in CI/CD-pipelines in te bouwen zijn, zoals netwerkvertraging.
- **Vertrouwen voordat het echt gebeurt.** Het team vindt zwakke plekken op een moment dat het zelf kiest, in plaats van om drie uur 's nachts.

## In de praktijk

### De cyclus van een experiment

{% <stages> %}
{% <stage img="/images/chaos-engineering-hypothesis.webp" label="1 · Hypothese"> %}
Bepaal de stabiele toestand, en voorspel dat die standhoudt.
{% </stage> %}
{% <stage img="/images/chaos-engineering-testing.webp" label="2 · Testen"> %}
Veroorzaak een verstoring zoals die in het echt voorkomt.
{% </stage> %}
{% <stage img="/images/chaos-engineering-blast-radius.webp" label="3 · Impactgebied"> %}
Houd de impact klein, en wees klaar om te stoppen.
{% </stage> %}
{% <stage img="/images/chaos-engineering-insights.webp" label="4 · Inzichten"> %}
Leer, verbeter het systeem, en doe het opnieuw.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Stel een hypothese op.** Beschrijf de stabiele toestand van het systeem in meetbare termen, zoals responstijden of bestellingen per minuut. Voorspel dat die gelijk blijft als een bepaalde storing optreedt.
2. **Test het.** Veroorzaak de storing, zo dicht mogelijk bij een echte gebeurtenis, en houd de stabiele toestand in de gaten.
3. **Beperk het impactgebied.** Begin klein: één instantie, een klein deel van het verkeer, of eerst een testomgeving. Weet hoe je het experiment stopt en de verstoring meteen ongedaan maakt.
4. **Maak er inzichten van.** Als de stabiele toestand standhield, groeit je vertrouwen en kun je het experiment uitbreiden. Zo niet, dan heb je een zwakke plek gevonden voordat je gebruikers dat deden: verbeter de applicatie, en doe het experiment opnieuw.
{% </steps> %}

### Soorten verstoringen

{% <stages count={3}> %}
{% <stage img="/images/chaos-engineering-shutdown.webp" label="Server uitzetten"> %}
Zet een dienst, een server of een heel datacenter uit.
{% </stage> %}
{% <stage img="/images/chaos-engineering-latency.webp" label="Vertraging toevoegen"> %}
Bootst achteruitgang of uitval in een netwerk na.
{% </stage> %}
{% <stage img="/images/chaos-engineering-exhaustion.webp" label="Middelen uitputten"> %}
Laat een CPU volledig draaien, of vul een schijf.
{% </stage> %}
{% </stages> %}

### Tools

- [Chaos Mesh](https://chaos-mesh.org/) {{ <en /> }} is een chaos-engineeringplatform voor Kubernetes.
- [Chaos Monkey](https://netflix.github.io/chaosmonkey/) {{ <en /> }} beëindigt willekeurig instanties in productie.
- [Chaos Blade](https://chaosblade.io/) {{ <en /> }} is een cloud-native chaos-engineeringplatform dat meerdere omgevingen, clusters en talen ondersteunt.

### Waar je op moet letten

- **Zorg dat je kunt zien wat er gebeurt.** Zonder goede [observability](/practice/observability/) {{ <en /> }} en [service level indicators](/practice/service-level-indicators/) {{ <en /> }} kun je niet zien of de stabiele toestand standhield.
- **Laat het mensen weten.** Vertel de teams en de mensen met dienst wanneer een experiment loopt, in elk geval in het begin.
- **Leer zonder schuld.** Als een experiment een zwakke plek blootlegt, helpt een [blameless postmortem](/nl/practice/blameless-postmortem/) het team om ervan te leren.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Chaos Engineering met je team, klanten of belanghebbenden.

- [Principles of Chaos Engineering](https://principlesofchaos.org/) {{ <en /> }}
- [Chaos Engineering explained by Dynatrace](https://www.dynatrace.com/news/blog/what-is-chaos-engineering/) {{ <en /> }}
- [Chaos engineering op Wikipedia](https://en.wikipedia.org/wiki/Chaos_engineering) {{ <en /> }}
- [Observability](/practice/observability/) {{ <en /> }}
- [Blameless Postmortem](/nl/practice/blameless-postmortem/)
