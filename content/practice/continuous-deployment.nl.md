---
title: Continuous Deployment
template: practice.html
lang: nl
date: '2018-09-10T08:38:12.013000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Wijzigingen vaker uitrollen om sneller feedback van eindgebruikers te krijgen.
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
  mobiusTag: foundation
  icon: /images/continuous-deployment-illustration.webp
  jumbotronAlt: Twee teamleden sturen een wijziging door een pipeline met drie groene vinkjes en een automatisch groen tandwiel, rechtstreeks naar productie, getoond als een scherm met een stijgende grafiek. Een gestippelde pijl loopt van productie terug naar het team
  people: 1+
  difficulty: moderate
  participants:
  - Teamleden
  area: foundation-technical
---
## Introductie

Bij Continuous Deployment (CD) gaat elke wijziging die door de geautomatiseerde pipeline komt vanzelf naar productie, zonder dat iemand op een knop drukt. Het is de volgende stap na [Continuous Integration](/nl/practice/continuous-integration/) en [Continuous Delivery](/nl/practice/continuous-delivery/). Waar Continuous Delivery elke wijziging *klaar* maakt voor release, *releaset* Continuous Deployment haar.

Dat werkt alleen als de software op elk moment gereleased kan worden. Het ontwikkelteam houdt de code en haar configuratie dus altijd uitrolbaar, en de configuratie van de software en de orkestratie van de uitrol worden onderdeel van het werk van het team.

{% <example img="/images/continuous-deployment-loop.webp" alt="Een lus van vijf cirkels met pijlen ertussen: codehaken voor ontwikkelen, een tandwiel voor bouwen, een kolf voor testen, een raket voor uitrollen en een stijgende lijn voor monitoren, die terugleidt naar ontwikkelen"> %}
#### Een lus zonder overdracht

Ontwikkelen, bouwen, testen, uitrollen en monitoren volgen elkaar op zonder op een mens te wachten. Wat het team leert van het monitoren van productie, gaat meteen in de volgende wijziging. De lus is maar zo snel en zo veilig als de traagste en zwakste stap, dus elke stap is geautomatiseerd.
{% </example> %}

## Waarom?

- **Uitrolbaar gaat voor nieuw.** Het team houdt de code en configuratie uitrolbaar, en geeft dat voorrang boven nieuwe features.
- **Snelle feedback van gebruikers.** Een wijziging bereikt gebruikers minuten nadat ze is samengevoegd, zodat het team snel leert of ze helpt.
- **Elke feature gaat live als ze af is.** Niets wacht op een releasedatum of een release train.
- **Everything as code.** Configuratie en de orkestratie van de uitrol moeten geautomatiseerd zijn, en dat brengt [Everything as Code](/nl/practice/everything-as-code/) met zich mee.
- **Snel herstel.** Kleine wijzigingen zijn makkelijk terug te draaien, en dezelfde automatisering die een wijziging uitrolt, kan haar ongedaan maken.

## In de praktijk

Continuous Deployment vraagt nauwe samenwerking tussen iedereen die betrokken is bij het bouwen, uitrollen en draaien van de software. Alles wat met uitrollen te maken heeft, wordt zoveel mogelijk geautomatiseerd.

{% <stages> %}
{% <stage img="/images/continuous-deployment-merge.webp" label="1 · Samenvoegen"> %}
Een kleine wijziging gaat de main branch in.
{% </stage> %}
{% <stage img="/images/continuous-deployment-checks.webp" label="2 · Controleren"> %}
De pipeline voert elke controle uit.
{% </stage> %}
{% <stage img="/images/continuous-deployment-deploy.webp" label="3 · Uitrollen"> %}
Ze gaat naar productie, gevolgd door een smoketest.
{% </stage> %}
{% <stage img="/images/continuous-deployment-monitor.webp" label="4 · Monitoren"> %}
Houd haar in de gaten, en draai terug als ze zich misdraagt.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Zorg eerst dat Continuous Delivery goed werkt.** De pipeline moet al een release opleveren die je live zou durven zetten. Als mensen elke release nog met de hand controleren, automatiseer die controles dan voordat je de knop weghaalt.
2. **Houd wijzigingen klein.** Voeg vaak kleine wijzigingen samen. Elke wijziging is makkelijk te begrijpen, te testen en ongedaan te maken.
3. **Verberg onaf werk.** Omdat nieuwe code meteen naar productie gaat, gebruik je [feature toggles](/nl/practice/feature-toggles/) en [dark launches](/nl/practice/dark-launches/) om werk dat nog niet klaar is uit het zicht van gebruikers te houden.
4. **Rol automatisch uit, en doe een smoketest.** Voer na elke uitrol een paar snelle tests tegen productie uit om te bevestigen dat de belangrijkste functies nog werken.
5. **Release geleidelijk.** [Canary releases](/nl/practice/canary-release/) en [Blue Green Deployments](/nl/practice/blue-green-deployments/) beperken de impact van een slechte wijziging en maken snel terugschakelen mogelijk.
6. **Houd het in de gaten en draai terug.** Monitor de applicatie en reageer op wat je ziet, het liefst automatisch.
{% </steps> %}

{% <example img="/images/continuous-deployment-monitoring.webp" alt="Een monitoringscherm met twee grafieken, responstijd boven en fouten onder. Vlak na een blauwe stippellijn, de uitrol, stijgen beide grafieken; bij een oranje stippellijn, het terugdraaien, dalen beide weer naar normaal. Rechts leidt een alarmbel naar een groene pijl voor terugdraaien" wide={true}> %}
#### Houd elke uitrol in de gaten

Continuous Deployment vraagt goede monitoring van de applicatie. Maak de monitoring zichtbaar, en markeer elke uitrol erop, zodat een verandering in responstijden of in de verhouding tussen fouten en successen opvalt zodra een nieuwe versie is uitgerold. Nog beter: laat een alarm het terugdraaien starten.

In de tekening markeert de blauwe stippellijn een uitrol. Responstijden (boven) en fouten (onder) stijgen meteen daarna, er gaat een alarm af, en de oranje stippellijn markeert het automatisch terugdraaien naar de vorige versie.
{% </example> %}

## Media

{{ <podcast url="https://anchor.fm/openpracticelibrary/episodes/CICD-w-Tyler-Auerbeck-ejr13l" title="CI/CD with Tyler Auerbeck" show="Open Practice Podcast" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Continuous Deployment met je team, klanten of belanghebbenden.

- [Continuous Integration](/nl/practice/continuous-integration/)
- [Continuous Delivery](/nl/practice/continuous-delivery/)
- [Feature Toggles](https://martinfowler.com/articles/feature-toggles.html) {{ <en /> }}, van Pete Hodgson op martinfowler.com
- [Dark Launches](/nl/practice/dark-launches/)
