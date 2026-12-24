---
title: Metrics Based Process Mapping (MBPM)
template: practice.html
lang: nl
date: '2020-08-03T18:28:36.558000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  authors:
  - prakritiverma
  - mtakane
  - itblaked
  - milovanderlinden
  contributors:
  - author: prakritiverma
    date: '2020-08-03'
  - author: mtakane
    date: '2020-08-03'
  - author: itblaked
    date: '2020-08-03'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - value
  - measure
  - insight
  mobiusTag: discovery
  icon: /images/metrics-based-process-mapping-illustration.webp
  people: 2+
  difficulty: moderate
  participants:
  - Facilitator
  - Domeinexperts, zoals business analisten
  - Architecten
  - Uitvoerders
  area: discovery-loop-why
  time: 2+ uur
  subtitle: Breng je proces gedetailleerd in kaart en verzamel de belangrijkste nulmetingen.
  jumbotronAlt: Een getekende proceskaart met drie gekleurde swimlanes; gele plakbriefjes voor de stappen zigzaggen tussen de banen, elk met een strook van vier gekleurde vakjes voor de metrics, en één stap is gemarkeerd met een rood uitroepteken
---
## Introductie

Metrics-Based Process Mapping (MBPM) is een praktijk om een proces gedetailleerd in kaart te brengen. Het legt de processtappen vast, wie verantwoordelijk is voor elke stap, en de belangrijkste metrics voor tijd en kwaliteit. MBPM is een lean-techniek voor procesverbetering van de derde generatie, en het kan opgeschaald worden om een grotere organisatieverandering te ondersteunen.

{% <example img="/images/mbpm-delta-air4-cluster-vm-provisioning.webp" alt="Een foto van een lange wand bedekt met bruin papier met rijen gekleurde plakbriefjes, het resultaat van een gefaciliteerde MBPM-sessie" wide={true}> %}
#### Een gefaciliteerde MBPM-sessie

Een heel proces uitgelegd op een rol papier langs de wand, stap voor stap, met de metrics op elk plakbriefje.
{% </example> %}

## Waarom?

- **Tactische verbeteringen met de mensen die het werk doen.** MBPM laat het gedetailleerde beeld zien van hoe het werk gedaan wordt.
- **Verbetering van processen en workflows.** Het is ideaal als je een workflow verbetert, bijvoorbeeld voordat je een bedrijfsproces met technologie automatiseert.
- **Een nulmeting van de prestaties.** Meet hoeveel middelen en tijd een proces kost voordat je het automatiseert of verbetert, en daarna opnieuw, om de gewonnen waarde te laten zien.
- **Duidelijke prioriteiten.** De belangrijkste prestatiepunten in het proces maken het makkelijk om verbeterpunten te vinden en te prioriteren, in meetbare, stapsgewijze stappen.
- **Een gedeeld beeld.** De visualisatie van het proces is op zichzelf al een waardevol resultaat.
- **Een business case.** Duidelijke metrics helpen bij het opbouwen van de business case om het proces te veranderen.

## In de praktijk

{% <stages count={3}> %}
{% <stage img="/images/metrics-based-process-mapping-scope.webp" label="Afbakenen"> %}
Spreek het proces af.
{% </stage> %}
{% <stage img="/images/metrics-based-process-mapping-materials.webp" label="Voorbereiden"> %}
Papier, plakbriefjes, stiften.
{% </stage> %}
{% <stage img="/images/metrics-based-process-mapping-steps.webp" label="Stappen in kaart"> %}
Eén baan per actor.
{% </stage> %}
{% <stage img="/images/metrics-based-process-mapping-measure.webp" label="Meten"> %}
Metrics voor elke stap.
{% </stage> %}
{% <stage img="/images/metrics-based-process-mapping-improve.webp" label="Verbeteringen vinden"> %}
Pijnpunten en knelpunten.
{% </stage> %}
{% <stage img="/images/metrics-based-process-mapping-future.webp" label="Toekomstige situatie"> %}
Ontwerp het verbeterde proces.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Spreek het proces af.** MBPM brengt de specifieke stappen van één afgesproken proces in kaart. Spreek af waar het begint en waar het eindigt.
2. **Bereid de materialen voor.** De praktijk wordt meestal gedaan op whiteboards, papier en plakbriefjes, of op een digitaal canvas.
   - Op locatie: een rol tekenpapier, brede plakbriefjes in verschillende kleuren (zoals 10×15 cm), stiften, en een houtskoolpotlood en gum om lijnen tussen de briefjes te trekken. Een slaglijn is handig, maar niet nodig.
   - Op afstand: een digitaal canvas zoals [Miro](https://miro.com/) {{ <en /> }}, of een ander visualisatietool dat je prettig vindt. Het liefst kunnen meerdere deelnemers tegelijk stappen en metrics toevoegen.
3. **Breng de stappen per actor in kaart.** Bepaal samen, met facilitatie, elke stap van het proces, in de baan van de actor die ervoor verantwoordelijk is.
{% </steps> %}

{% <example img="/images/MBPM3.webp" alt="Een foto van een witte wand met horizontale banen van groene tape, met plakbriefjes voor de processtappen erlangs en een legenda in de hoek"> %}
#### Banen van tape op de wand

Elke baan van tape is één actor. De stappen staan in de baan van de actor die ze uitvoert; een legenda in de hoek legt de kleuren van de plakbriefjes uit.
{% </example> %}

{% <steps start={3}> %}
4. **Voeg de metrics toe.** Schat voor elke stap een of alle metrics uit het blok hieronder die passen.
{% </steps> %}

{% <example img="/images/metrics-based-process-mapping-metrics.webp" alt="Eén groot geel plakbriefje vertakt zich naar vier kaarten: een blauwe groep mensen, een oranje stopwatch, een rode zandloper, en een groene ring met een vinkje"> %}
#### De metrics van een stap

- **Middelen** (blauw): hoeveel middelen de stap nodig heeft, bijvoorbeeld het aantal mensen.
- **Procestijd** (oranje): de tijd die het kost om het werk echt te doen.
- **Doorlooptijd** (rood): de tijd vanaf het moment dat het werk beschikbaar is tot het af is en doorgegeven wordt aan de volgende stap.
- **% compleet en correct** (groen): het percentage van de keren dat de volgende stap haar werk kan doen zonder het binnenkomende werk te hoeven corrigeren, aanvullen of verduidelijken.
{% </example> %}

{% <example img="/images/mbpm.webp" alt="Een foto van een zwart bord met groene baanlabels links en rijen gele plakbriefjes, elk met een processtap en de metrics eronder geschreven"> %}
#### Metrics op elk briefje

Elk geel briefje bevat één stap, met de metrics onderaan geschreven.
{% </example> %}

{% <steps start={4}> %}
5. **Vind de verbeteringen.** Door het proces samen in kaart te brengen, ontstaat er een gedeeld begrip van, en worden de pijnpunten en knelpunten zichtbaar. Gebruik deze waarnemingen om mogelijke verbeteringen te vinden.
6. **Ontwerp de toekomstige situatie.** MBPM legt een kaart van de huidige situatie vast, en ontwerpt daarna een kaart van de toekomstige situatie om in te voeren.
{% </steps> %}

{% <example img="/images/metrics-based-process-mapping-current-future.webp" alt="Twee getekende proceskaarten boven elkaar, met een groene pijl ertussen. De bovenste kaart heeft negen stappen die over drie banen zigzaggen, waarvan één gemarkeerd met een rood uitroepteken. De onderste kaart heeft vijf stappen en een groen vinkje"> %}
#### Huidige en toekomstige situatie

- **De kaart van de huidige situatie** wordt meestal gemaakt in het Why-gebied van de [Discovery](/tags/discovery/)-lus.
- **De kaart van de toekomstige situatie** wordt meestal gemaakt in het Outcomes-gebied van de Discovery-lus.
{% </example> %}

### MBPM en Value Stream Mapping

MBPM gaat goed samen met [Value Stream Mapping](/nl/practice/vsm-and-mbpm/). Samen gebruikt laat een MBPM gedetailleerd één segment op uitvoeringsniveau zien van de value stream map op strategisch niveau. Een of meer Metrics-Based Process Maps kunnen aansluiten op segmenten van de kaart op hoger niveau.

{% <example img="/images/mbpm2.webp" alt="Een foto van een wand met een handgetekende banier, een rood briefje voor de trigger, groene labels voor afdelingen en teams in banen eronder, en gele briefjes voor de stappen"> %}
#### Van trigger tot resultaat

Het rode briefje is de trigger die het proces start: er is om een nieuwe feature gevraagd. De groene labels zijn de afdelingen en teams, elk met een eigen baan.
{% </example> %}

{% <example img="/images/MBPM5.webp" alt="Een schermafbeelding van een digitale proceskaart met vijf banen, groene baanlabels en gele plakbriefjes voor de stappen, de meeste in de middelste baan"> %}
#### Een MBPM op afstand

Dezelfde kaart op een digitaal canvas, voor een sessie op afstand.
{% </example> %}

{{ <youtube id="g1XSbEwR3bU" title="Visualizing, Measuring and Optimizing Your Processes with Metric Based Process Mapping" lang="nl" /> }}

{{ <youtube id="D43Ou4sDU5s" title="Metrics-Based Process Mapping Excel Tool Demo" lang="nl" /> }}

{{ <youtube id="cZM4R6Y_zNw" title="Modified MBPM with Lakshmi Balasubramanian and John Kyrus" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Metrics Based Process Mapping (MBPM) met je team, klanten of belanghebbenden.

- [Metrics-Based Process Mapping](https://www.slideshare.net/KarenMartinGroup/metrics-based-process-mapping) {{ <en /> }}, slides van Karen Martin
- [Value Stream Mapping & Process Mapping: when you opt for each](https://www.slideshare.net/KarenMartinGroup/vsmmbpmwhenyouoptforeach) {{ <en /> }}, slides van Karen Martin
- [Metrics-Based Process Mapping](https://tkmg.com/books/metrics-based-process-mapping/) {{ <en /> }}, het boek van Karen Martin en Mike Osterling
- [Value Stream Mapping](/nl/practice/vsm-and-mbpm/)
