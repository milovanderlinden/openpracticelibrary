---
title: Blue Green Deployments
template: practice.html
lang: nl
date: '2018-12-18T18:56:38.846000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Heb altijd een terugvaloptie
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-24'
  tags: []
  mobiusTag: delivery
  icon: /images/blue-green-deployments-illustration.webp
  jumbotronAlt: Gebruikers verbinden met een router, die hun verkeer naar de blauwe omgeving met versie 1.1 stuurt, terwijl de groene omgeving met versie 1.0 klaarstaat om terug te draaien
  participants:
  - DevOps-team
  area: delivery-deliver
  people: 2+
  time: 2+ uur
  perspectives:
  - product-ownership
  difficulty: moderate
---

## Introductie

Een nieuwe versie uitbrengen kan voelen als de motor van een vliegtuig vervangen tijdens de vlucht. Blue Green Deployment neemt het grootste deel van die druk weg. Het werkt met twee productieomgevingen die het team tot zijn beschikking heeft.

Een van de twee, laten we die **groen** noemen, is in bedrijf: ze krijgt het verkeer van de reverse proxy, load balancer of router. De andere, **blauw**, is een kopie die wordt bijgewerkt naar de nieuwe versie. Als blauw klaar is, stuurt de router het verkeer er gewoon naartoe.

## Waarom?

- **Snelle feedback.** Dit is een praktijk met een feedbacklus: het team krijgt snel feedback uit het echte gebruik van de wijzigingen. Het maakt [Continuous Delivery](/practice/continuous-delivery/) {{ <en /> }} mogelijk.
- **Veiligheid bij complexe releases.** Het neemt de tijdsdruk weg, en brengt de downtime terug tot praktisch nul.
- **Klanten merken het niet.** Zolang de nieuwe versie net zo goed presteert, zien gebruikers geen haperingen of onbeschikbaarheid van de dienst of het product.
- **Direct een weg terug.** Heeft de nieuwe versie nadelige effecten, dan kan het team direct terugdraaien, wat de negatieve gevolgen voor klanten beperkt.

## In de praktijk

{% <stages> %}
{% <stage img="/images/blue-green-deployments-deploy.webp" label="1 · Uitrollen op blauw"> %}
Groen bedient de gebruikers. Installeer de nieuwe versie op blauw, zonder de haast van downtime.
{% </stage> %}
{% <stage img="/images/blue-green-deployments-test.webp" label="2 · Blauw testen"> %}
Doe smoke tests en controles op blauw, terwijl groen de gebruikers blijft bedienen.
{% </stage> %}
{% <stage img="/images/blue-green-deployments-switch.webp" label="3 · Omschakelen"> %}
Richt de router op blauw. De gebruikers krijgen nu de nieuwe versie.
{% </stage> %}
{% <stage img="/images/blue-green-deployments-rollback.webp" label="4 · Terugdraaien als het nodig is"> %}
Gaat er iets mis, richt de router dan direct weer op groen.
{% </stage> %}
{% </stages> %}

### Stap voor stap

{% <steps> %}
1. **Rol de nieuwe versie uit op blauw.** Het team kan alle taken voor de upgrade op de blauwe omgeving uitvoeren, zonder de haast van downtime. Groen blijft de gebruikers bedienen.
2. **Test blauw.** Zorg dat blauw allerlei smoke tests en controles doorstaat voordat een gebruiker het ziet.
3. **Schakel de router om.** Stuur de reverse proxy, load balancer of router om naar blauw.
4. **Houd in de gaten, en houd groen klaar.** Gaat het mis, schakel dan direct terug naar de stabiele groene omgeving. Werkt alles goed, dan dient de nu verouderde groene omgeving als de blauwe voor de volgende release.
{% </steps> %}

### Om rekening mee te houden

- **Gegevens.** Beide omgevingen delen vaak een database. Zorg dat wijzigingen in de database werken met zowel de oude als de nieuwe versie, zodat je nog terug kunt schakelen.
- **Sessies en langlopend werk.** Bepaal wat er gebeurt met gebruikers die midden in iets zitten als je omschakelt.
- **Kosten.** Je hebt twee productieomgevingen nodig, of in elk geval genoeg capaciteit om beide versies een tijdje naast elkaar te draaien.

### Verwante praktijken

Blue Green Deployment schakelt alle gebruikers tegelijk om. Een [Canary Release](/nl/practice/canary-release/) brengt eerst een kleine groep gebruikers over naar de nieuwe versie. Met [Feature Toggles](/practice/feature-toggles/) {{ <en /> }} en [Dark Launches](/practice/dark-launches/) {{ <en /> }} breng je code uit zonder nieuwe functies meteen aan iedereen te laten zien.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Blue Green Deployments met je team, klanten of belanghebbenden.

- [BlueGreenDeployment](https://martinfowler.com/bliki/BlueGreenDeployment.html) {{ <en /> }} door Martin Fowler
- [Blue-green Deployments, A/B Testing, and Canary Releases](http://blog.christianposta.com/deploy/blue-green-deployments-a-b-testing-and-canary-releases/) {{ <en /> }} door Christian Posta
- [Continuous Delivery](/practice/continuous-delivery/) {{ <en /> }}
- [Feature Toggles](/practice/feature-toggles/) {{ <en /> }}
- [Canary Release](/nl/practice/canary-release/)
- [Dark Launches](/practice/dark-launches/) {{ <en /> }}
