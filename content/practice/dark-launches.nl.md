---
title: Dark Launches
template: practice.html
lang: nl
date: '2018-12-18T18:54:44.225000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Een kleine groep geïnteresseerde gebruikers features laten testen voordat anderen ze zien
  authors:
  - valyonchev
  - trncb
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: trncb
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - insight
  mobiusTag: options
  icon: /images/dark-launches-illustration.webp
  jumbotronAlt: Een lamp schijnt een lichtbundel op drie mensen in kleur, die naar een appvenster met een ster kijken, een nieuwe feature. Om hen heen, in de schaduw, staan grijze mensen
  participants:
  - Product Owner
  - DevOps Team
  area: delivery-measure-and-learn
  people: 2+
  time: 2-10 weken
  perspectives:
  - product-ownership
  difficulty: moderate
---
## Introductie

Een Dark Launch is een [continuous delivery](/nl/practice/continuous-delivery/)-praktijk waarin je een nieuwe feature eerst aan een kleine groep van je gebruikers geeft, en kijkt hoe ze die gebruiken en wat ze ervan vinden. Alle anderen werken verder met het product zoals het was, zonder iets van de wijziging te merken.

Het helpt het team om de echte impact van een nieuwe feature te begrijpen, ook van features waar niemand om vroeg en die gebruikers kunnen verrassen. Het is een van de laatste stappen om te valideren of een nieuwe feature bij het product en de markt past. In plaats van een feature in één keer aan al je gebruikers te geven, tast je eerst het terrein af, en zorg je dat ze werkt zoals bedoeld voordat ze voor iedereen live gaat.

{% <example img="/images/dark-launches-feature-flag.webp" alt="Een nieuwe feature, een appvenster met een ster, leidt naar drie schakelaars. De eerste staat aan en leidt naar een groene groep gebruikers. De andere twee staan uit, en hun groepen zijn grijs" wide={true}> %}
#### Een schakelaar per groep

De nieuwe feature staat in productie, maar achter een [feature toggle](/nl/practice/feature-toggles/), ook wel feature flag genoemd. De toggle staat aan voor een kleine groep gebruikers, en uit voor alle anderen. Hem voor meer mensen aanzetten, of weer uit, vraagt geen nieuwe release.

<p class="practice-credit">Gebaseerd op een slide van Justin Baker, 2016</p>
{% </example> %}

## Waarom?

Dark launches zijn een feedbacklus: het team krijgt snel feedback uit het echte gebruik van zijn wijzigingen.

- **Veiligheid.** Maar een klein deel van je gebruikers merkt er iets van, dus een fout doet weinig schade.
- **Echt begrip.** Het team leert welke impact de feature heeft, en hoe mensen haar echt gebruiken.
- **Verrassingen.** Mensen gebruiken een feature vaak op manieren waar het team nooit aan dacht. Dat kan goed of slecht zijn, en hoe dan ook kun je dat beter ontdekken met een paar gebruikers dan met allemaal.
- **Een duidelijke beslissing.** Op basis van echt gebruik beslist het team of de feature breed beschikbaar komt, verder ontwikkeld wordt, of verdwijnt.

{% <example img="/images/dark-launches-decide.webp" alt="Een appvenster met een ster leidt naar een kaart met een stijgende lijn en feedbacknotities, het kijken en luisteren. Drie pijlen leiden daarvandaan naar drie uitkomsten: een groen vinkje, een gele lus en een rood kruis" wide={true}> %}
#### Lanceren, leren, beslissen

Na de dark launch kijkt het team hoe mensen zich gedragen en luistert het naar wat ze zeggen. Dan beslist het: de feature uitrollen naar iedereen (het groene vinkje), haar verder ontwikkelen en het opnieuw proberen (de gele lus), of ermee stoppen (het rode kruis). Stoppen is ook een goede uitkomst: het bespaart de moeite van een feature bouwen en onderhouden die niemand nodig heeft.
{% </example> %}

## In de praktijk

{% <stages> %}
{% <stage img="/images/dark-launches-toggle.webp" label="1 · Toggle"> %}
Lever de feature achter een feature toggle.
{% </stage> %}
{% <stage img="/images/dark-launches-group.webp" label="2 · Kies een groep"> %}
Zet haar aan voor een paar geïnteresseerde gebruikers.
{% </stage> %}
{% <stage img="/images/dark-launches-watch.webp" label="3 · Kijk"> %}
Meet het gebruik, en verzamel feedback.
{% </stage> %}
{% <stage img="/images/dark-launches-decide-stage.webp" label="4 · Beslis"> %}
Uitrollen, verder ontwikkelen, of stoppen.
{% </stage> %}
{% </stages> %}

Het grootste risico voordat je live gaat, is hoe je gebruikers op je applicatie reageren en er hun weg in vinden. Stel jezelf voor de lancering drie vragen:

1. Kunnen je gebruikers de nieuwe feature vinden?
2. Weten ze van de wijziging?
3. Moeten ze er überhaupt van weten?

{% <steps> %}
1. **Bouw de feature achter een toggle.** Rol haar uitgeschakeld uit naar productie.
2. **Kies de groep.** Kies een kleine groep geïnteresseerde gebruikers, zoals bètatesters, collega's of één regio, en zet de feature voor hen aan.
3. **Bepaal wat je meet.** Spreek vooraf af welk gedrag en welke feedback je vertellen of de feature werkt, zodat je weet waar je op let.
4. **Kijk en luister.** Meet hoe de groep de feature gebruikt, en vraag wat ze ervan vinden.
5. **Ga live.** Als je de vragen hierboven beantwoord hebt en de resultaten positief zijn, moet live gaan makkelijk zijn: zet de feature voor iedereen aan, en schakel de oude functionaliteit uit of verwijder die, in de code of in de configuratie.
6. **Blijf kijken.** Houd in de gaten hoe je applicatie en je gebruikers zich gedragen na het live gaan. Je weet nooit 100 procent zeker dat alles werkt, dus houd de oude code een paar dagen of weken beschikbaar, of draaiend, voor het geval er bugs opduiken.
7. **Ruim op.** Zodra de feature stabiel is, verwijder je de toggle en de oude code, zodat ze zich niet opstapelen.
{% </steps> %}

### Verwante praktijken

{% <example img="/images/dark-launches-compare.webp" alt="Drie kaarten. Groen: een appvenster met een ster, gezien door twee van vier mensen. Blauw: twee versies van een appvenster, elk gezien door de helft van de mensen. Geel: een kanarie naast een server, met een dun geel plakje van de server gemarkeerd" wide={true}> %}
#### Dark launch, A/B-test of canary?

Alle drie laten ze maar een deel van je gebruikers iets nieuws zien, maar ze beantwoorden verschillende vragen. In de tekening: groen voor een dark launch, een nieuwe feature voor een kleine groep; blauw voor een A/B-test, twee versies voor twee helften; geel voor een canary release, een nieuwe versie voor een dun plakje van het verkeer.

- [Feature toggles](/nl/practice/feature-toggles/) zijn de praktijk die Dark Launches in bestaande producten mogelijk maakt.
- [A/B-testen](/nl/practice/split-testing-a-b-testing/) vergelijkt twee versies van een bestaande feature, om te zien welke de betere zakelijke uitkomst geeft. Een dark launch is meestal een helemaal nieuwe feature, en verkent of die de markt kan vergroten.
- Een [Canary Release](/nl/practice/canary-release/) richt zich op de technische prestaties van een nieuwe versie van het product, of van één feature als die in de architectuur te isoleren is. Een dark launch richt zich op hoe gebruikers op de feature reageren en haar gebruiken.
{% </example> %}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Dark Launches met je team, klanten of belanghebbenden.

- [Dark Launching: A Way to Test New Features Before Going Live](https://blog.leaseweb.com/2017/11/17/dark-launching/) {{ <en /> }}
- [Dark Launching](https://martinfowler.com/bliki/DarkLaunching.html) {{ <en /> }}, van Martin Fowler
- [Feature Toggles](https://martinfowler.com/articles/feature-toggles.html) {{ <en /> }}, van Pete Hodgson op martinfowler.com
- [Feature Toggles](/nl/practice/feature-toggles/)
- [Split Testing - A/B-testen](/nl/practice/split-testing-a-b-testing/)
- [Canary Release](/nl/practice/canary-release/)
- [Blue Green Deployments](/nl/practice/blue-green-deployments/)
- [Continuous Delivery](/nl/practice/continuous-delivery/)
