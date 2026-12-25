---
title: Service Level Indicators
template: practice.html
lang: nl
date: '2021-04-14T21:07:30.597000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Maak de kwaliteit van je dienst meetbaar
  authors:
  - ckavili
  - milovanderlinden
  contributors:
  - author: ckavili
    date: '2021-04-14'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - methods
  - measure
  mobiusTag: foundation
  icon: /images/service-level-indicators-illustration.webp
  jumbotronAlt: Een getekende dashboardgrafiek met een groene lijn die boven een gestreepte rode drempel blijft, op één dip na, naast een meter die grotendeels groen is; daaronder stuurt een persoon een request naar een dienst, gemeten op een groen punt dicht bij de gebruiker
  people: 3+
  time: 1 tot 2 uur voor een eerste sessie, daarna 1 tot 2 weken observeren
  difficulty: moderate
  participants:
  - Product owner
  - Business owner
  - Ontwikkel- of platformteam
---
## Introductie

Service Level Indicators (SLI's) zijn betekenisvolle metingen van je dienst, vanuit het gezichtspunt van je gebruikers. Ze meten waar gebruikers om geven, zoals beschikbaarheid, latency of responstijd.

## Waarom?

- **Betere beslissingen:** Site Reliability Engineering (SRE) gebruikt drie samenhangende praktijken: SLI's, service level objectives (SLO's) en error budgets. Samen helpen ze teams onderbouwde beslissingen te nemen en werk op basis van data te prioriteren. SLO's en error budgets geven een objectieve manier om betrouwbaarheid af te wegen tegen nieuwe features.
- **Het fundament:** SLI's zijn het belangrijkste deel, omdat goede beslissingen betekenisvolle metingen nodig hebben.
- **Focus:** platforms worden steeds complexer, met meer onderdelen en meer data. Een paar goed gekozen SLI's houden iedereen gericht op wat er voor gebruikers toe doet.

## In de praktijk

Houd een sessie met de product owner, de business owner en het team om te bepalen welke metingen je als SLI gebruikt.

{% <stages count={3}> %}
{% <stage img="/images/service-level-indicators-journey.webp" label="Gebruikersreizen"> %}
Wat betekent "goed" voor gebruikers?
{% </stage> %}
{% <stage img="/images/service-level-indicators-components.webp" label="Onderdelen"> %}
Welke delen gebruikt elke reis?
{% </stage> %}
{% <stage img="/images/service-level-indicators-define.webp" label="SLI's bepalen"> %}
Gemeten over een periode.
{% </stage> %}
{% <stage img="/images/service-level-indicators-data.webp" label="Meetpunten"> %}
Zo dicht mogelijk bij de gebruiker.
{% </stage> %}
{% <stage img="/images/service-level-indicators-baseline.webp" label="Nulmeting"> %}
Begin vroeg met meten.
{% </stage> %}
{% <stage img="/images/service-level-indicators-iterate.webp" label="Observeren en bijstellen"> %}
Vergelijk met de tevredenheid van gebruikers.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Bepaal wat "goed" betekent voor je gebruikers.** Begin bij de belangrijkste gebruikersreizen. Vraag: "Hoe gebruiken gebruikers de dienst?" en "Wat hopen ze ermee te bereiken?"
2. **Breng de onderdelen van het systeem in kaart.** Bepaal voor elke reis de grenzen van het systeem en de interacties tussen systemen. Welke delen van je infrastructuur raakt de reis? Dat zijn de onderdelen die gebruikers mogelijkheden bieden.
3. **Bepaal SLI's voor elk onderdeel.** Kies een of meer SLI's per onderdeel, en zoek waar je ze kunt meten. Ze moeten weerspiegelen wat gebruikers als "goed" zien. Meet over een periode, zoals een venster van een uur, en niet op één moment, zodat je eerdere, huidige en toekomstige prestaties kunt vergelijken: bijvoorbeeld "fouten per dag" of "gemiddelde latency per uur".
4. **Kies de meetpunten.** Bepaal hoe, waar en met welke telemetrie of metrics je meet, en plan de invoering. Meet zo dicht mogelijk bij de gebruiker, zodat de data de ervaring van de gebruiker weerspiegelt.
5. **Maak een nulmeting.** Begin zo snel mogelijk met meten, ook als het verleidelijk is om eerst een paar dingen te repareren zodat de getallen er "beter" uitzien. Met een nulmeting kun je onderbouwde beslissingen nemen en vooruitgang zien.
6. **Observeer en stel bij.** Houd je SLI's een tijdje in de gaten, bijvoorbeeld een of twee weken. Kijk hoe ze samenhangen met hoe tevreden gebruikers zijn, en verfijn ze.
{% </steps> %}

{% <example img="/images/service-level-indicators-example.webp" alt="Een getekende gebruikersreis: een persoon, dan drie schermen verbonden met pijlen: een inlogscherm met een slot, een pagina met een formulier, en een pagina met een groene knop; daaronder twee grafieken: een met een groene lijn boven een gestreepte drempel voor geslaagde requests, en een met een blauwe lijn onder een drempel met één piek, naast een stopwatch, voor de responstijd" wide={true}> %}
### Een voorbeeld: een platformteam

Een platformteam koos zijn eerste SLI's. Het maakte een lijst van de belangrijkste dingen die zijn gebruikers willen doen:

- sandboxomgevingen op het platform aanmaken;
- makkelijk nieuwe applicaties onboarden;
- weten hoe hun applicaties ervoor staan;
- een melding krijgen als een probleem hun applicaties of gebruikers raakt;
- live problemen debuggen, en bij een probleem bij logs en metrics kunnen;
- applicaties automatisch laten schalen onder belasting.

Het team koos één reis: **makkelijk nieuwe applicaties onboarden**, via het selfserviceportaal. De gebruiker logt in met het bedrijfsaccount, gaat naar de onboardingpagina, en vult een formulier in met de gegevens van de applicatie.

Voor gebruikers betekent "goed" in deze reis dat het portaal altijd beschikbaar is, ze inlogt als ze de juiste inloggegevens geven, en snel genoeg reageert. De betrokken onderdelen zijn de browser die het portaal toont, het portaal dat op het platform draait, de authenticatiedienst die de inloggegevens van de gebruiker controleert, en de platformdiensten die de onboarding starten.

Het team bepaalde twee SLI's:

- het percentage geslaagde requests (requests die geen serverfout teruggeven, een 5xx-statuscode);
- het aandeel requests dat het portaal binnen 5 seconden beantwoordt.

Ze maten zo dicht mogelijk bij de gebruiker, en bouwden een dashboard dat de kwaliteit van hun dienst laat zien.
{% </example> %}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Service Level Indicators met je team, klanten of belanghebbenden.

- [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) {{ <en /> }}, met een deel over indicatoren, in het boek Site Reliability Engineering van Google
- [Best practices for setting SLOs and SLIs for modern, complex systems](https://newrelic.com/blog/observability/best-practices-for-setting-slos-and-slis-for-modern-complex-systems) {{ <en /> }} op het blog van New Relic
- [Picking good SLIs](https://github.com/operate-first/sre/blob/main/picking_good_slis.md) {{ <en /> }} van Operate First
- [Observability](/nl/practice/observability/)
