---
title: Observability
template: practice.html
lang: nl
date: '2021-03-19T11:06:35.939000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Omgaan met de onbekende onbekenden.
  authors:
  - ckavili
  - milovanderlinden
  contributors:
  - author: ckavili
    date: '2021-03-19'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - methods
  - insight
  - measure
  mobiusTag: foundation
  icon: /images/observability-illustration.webp
  jumbotronAlt: Een groot vergrootglas boven een klein netwerk van verbonden servers, met rechts drie kaarten die eruit komen; een lijngrafiek, een lijst logregels en een set horizontale tracebalken, met in elk één punt roze gemarkeerd
  people: 2+
  time: Doorlopend, onderdeel van het bouwen en draaien van het systeem
  difficulty: moderate
  participants:
  - Ontwikkelaars
  - Beheer en site reliability engineers
  - Product owner
---
## Introductie

In de [regeltechniek](https://en.wikipedia.org/wiki/Control_theory) {{ <en /> }} is observability (waarneembaarheid) hoe goed je de interne toestand van een systeem kunt afleiden uit wat het naar buiten geeft.

In software is observability je vermogen om te ontdekken wat er binnen je systemen gebeurt. Het geeft je een volledig beeld en een diep begrip van het systeem. Je vindt problemen sneller, begrijpt wat ze veroorzaakte, en geeft klanten uiteindelijk een betere ervaring.

## Waarom?

Systemen worden steeds complexer, en dus groeit het aantal dingen dat mis kan gaan. Vaak heb je antwoorden nodig op vragen die je gisteren nog niet had: de *onbekende onbekenden*. Een waarneembaar systeem laat je op elk moment elke vraag stellen, en helpt je de weg te vinden van gevolg naar oorzaak.

- **Problemen en hun oorzaak vinden:** wat traag is, wat geoptimaliseerd moet worden, wanneer een fout optreedt, en vooral waarom.
- **Gebruikers begrijpen:** hoe mensen het product gebruiken, zodat je features en fixes kunt afbakenen.
- **Prioriteren:** beslissen welke features en fixes als volgende komen.
- **Waarde controleren:** zien of de code die je oplevert de waarde levert die je verwachtte, en je ideeën bevestigen of verwerpen.
- **Gedeeld begrip:** het hele team krijgt een dieper, gezamenlijk beeld van het systeem, en van wat snel aandacht nodig heeft.

## In de praktijk

Bij observability gaat het erom dat je elke vraag kunt stellen over hoe het systeem werkt. Begin dus met vragen stellen, en verzamel de data om ze te beantwoorden.

{% <stages count={5}> %}
{% <stage img="/images/observability-questions.webp" label="Vragen"> %}
Wat moeten we weten?
{% </stage> %}
{% <stage img="/images/observability-instrument.webp" label="Instrumenteren"> %}
Laat het systeem vertellen.
{% </stage> %}
{% <stage img="/images/observability-collect.webp" label="Verzamelen"> %}
Metrics, logs, traces.
{% </stage> %}
{% <stage img="/images/observability-correlate.webp" label="Verbinden"> %}
Koppel ze aan elkaar.
{% </stage> %}
{% <stage img="/images/observability-answer.webp" label="Antwoorden"> %}
Van gevolg naar oorzaak.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Stel vragen.** Maak als team een lijst van wat je moet weten over het systeem en zijn gebruikers. Neem vragen op over storingen, prestaties, en hoe het product gebruikt wordt.
2. **Instrumenteer het systeem.** Laat de code de data uitsturen die die vragen beantwoordt. Bepaal wat waardevol is voor jouw systeem; je hebt niet alles nodig.
3. **Verzamel de signalen.** Breng de telemetrie op één plek samen, meestal als metrics, logs en traces (zie hieronder).
4. **Verbind ze.** Koppel de signalen aan elkaar, bijvoorbeeld met een uniek ID voor elk request, zodat je één request door alle signalen heen kunt volgen.
5. **Beantwoord, en blijf vragen.** Gebruik de data om van een gevolg naar de oorzaak te gaan. Komt er een nieuwe vraag op die je niet kunt beantwoorden, ga dan terug naar stap 2.
{% </steps> %}

### De signalen

Telemetrie wordt vaak beschreven als drie pijlers: metrics, logs en traces. Het zijn niet de enige bronnen van informatie, maar meestal wel de belangrijkste.

- **Metrics:** getallen die het systeem meten, zoals hoeveel requests per seconde een dienst afhandelt, of hoeveel geheugen hij gebruikt. Metrics zijn meestal het beginpunt, en een goede manier om de algemene prestaties en gezondheid in de gaten te houden.
- **Events:** een gedetailleerd verslag van iets wat het systeem deed.
- **Logs:** een onveranderlijk, van tijd voorzien, leesbaar verslag van events door de tijd heen.
- **Traces:** het pad van begin tot eind van één request of transactie, als een reeks samenhangende events. Een trace laat het werk bij elke stap zien, zodat je ziet waar tijd verloren gaat, en welke laag een knelpunt of storing veroorzaakt.

{% <example img="/images/observability-signals.webp" alt="Drie getekende kaarten: een lijngrafiek met een roze piek, een lijst logregels met één roze regel, en tracebalken met één rode balk. Een roze stippellijn verbindt de drie, omlaag naar een persoon met een vraagteken en een roze stip"> %}
#### Eén request, drie signalen

Een gebruiker klaagt, maar je monitoring zegt dat alles in orde is. Met een uniek request-ID (de roze stip) vind je het request van die gebruiker in de metrics, de logs en de trace, en zie je wat er op dat moment gebeurde.
{% </example> %}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Observability met je team, klanten of belanghebbenden.

- [Observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) {{ <en /> }} van OpenTelemetry
- [What is observability?](https://newrelic.com/resources/ebooks/what-is-observability) {{ <en /> }} van New Relic
- [Observability glossary](https://www.honeycomb.io/resources/getting-started/observability-glossary) {{ <en /> }} van Honeycomb
- [Chaos Engineering](/nl/practice/chaos-engineering/)
