---
title: Split Testing - A/B-testen
template: practice.html
lang: nl
date: '2018-12-17T22:03:07.370000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Kwantitatief testen van twee alternatieve ontwerpen om te leren welke beter tot een specifiek doel leidt
  authors:
  - valyonchev
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-17'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - measure
  - validate
  - options
  mobiusTag: options
  icon: /images/split-testing-illustration.webp
  jumbotronAlt: Een getekende groep mensen die door twee gebogen pijlen wordt verdeeld over twee versies van dezelfde webpagina, één met een groene vierkante knop en één met een blauwe afgeronde knop, naast een staafdiagram waarin de blauwe staaf het hoogst is en een groen vinkje heeft
  participants:
  - Product Owner
  - Data scientist
  - UX-designer
  - DevOps-team
  area: delivery-measure-and-learn
  people: 2+
  time: Een aantal dagen
  perspectives:
  - product-ownership
  difficulty: moderate
---

## Introductie

A/B-testen, ook wel split testing genoemd, is een gerandomiseerd experiment dat twee versies van een product vergelijkt. Beide versies draaien tegelijk live in productie, en elke gebruiker krijgt willekeurig de ene of de andere.

Terwijl de test loopt, verzamel je gegevens over verkeer, interactie, bestede tijd en andere relevante meetwaarden. De verandering in het gedrag van gebruikers laat daarna zien welke versie beter presteert op de uitkomst die je wilde verbeteren.

Je kunt meer dan twee versies testen, zolang je ze steeds per paar vergelijkt. De twee versies in een paar moeten op één kenmerk na identiek zijn. Om meerdere wijzigingen tegelijk te testen, zie [Split Testing - Multivariate Testing](/nl/practice/split-testing-multivari-testing/).

## Waarom?

- **Objectieve besluiten:** echt gebruikersgedrag, geen mening, beslist over ontwerp, functies en gedrag.
- **Eenvoudig en snel:** vaak kun je al een conclusie trekken door alleen de conversie of activiteit van de twee versies te vergelijken.
- **De motor afstellen:** in [The Lean Startup](https://theleanstartup.com/) {{ <en /> }} noemt Eric Ries dit soort kleine, gemeten verbeteringen "tuning the engine", de motor afstellen. Het verbetert de prestaties van het product, de gebruikerservaring en de resultaten die het product je organisatie oplevert.

A/B-testen heeft wel grenzen. De twee versies mogen niet veel verschillen, dus een grotere wijziging aan het product kan veel tests vragen.

## In de praktijk

{% <stages count={3}> %}
{% <stage img="/images/split-testing-variants.webp" label="Varianten"> %}
Eén verschil
{% </stage> %}
{% <stage img="/images/split-testing-split.webp" label="Verdelen"> %}
Willekeurige gebruikers
{% </stage> %}
{% <stage img="/images/split-testing-run.webp" label="Draaien"> %}
Tegelijkertijd
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Kies een beoogde uitkomst.** Bepaal welk gedrag je wilt veranderen, en welke meetwaarde dat laat zien, zoals aanmeldingen of aankopen.
2. **Maak twee versies.** Begin bij de huidige versie en verander precies één ding, zoals de kleur, de vorm of de tekst van een knop.
3. **Verdeel het verkeer.** Stuur elke gebruiker willekeurig naar versie A of versie B. Zorg dat je appels met appels vergelijkt, bijvoorbeeld nieuwe gebruikers met nieuwe gebruikers en terugkerende gebruikers met terugkerende gebruikers (cohorten).
4. **Draai beide tegelijk.** Draai de versies altijd gelijktijdig, omdat veel factoren in de tijd veranderen en de resultaten kunnen vertekenen.
{% </steps> %}

{% <stages count={3}> %}
{% <stage img="/images/split-testing-measure.webp" label="Meten"> %}
Vergelijk de gegevens
{% </stage> %}
{% <stage img="/images/split-testing-choose.webp" label="Kiezen"> %}
Houd de winnaar
{% </stage> %}
{% <stage img="/images/split-testing-repeat.webp" label="Herhalen"> %}
Test het volgende idee
{% </stage> %}
{% </stages> %}

{% <steps start={4}> %}
5. **Vergelijk de resultaten.** Bekijk de meetwaarde voor elke versie. Is er geen significant verschil, laat de test dan langer lopen of probeer een ander paar.
6. **Houd de winnaar.** Rol de betere versie uit naar iedereen.
7. **Test opnieuw.** Gebruik de winnaar als startpunt voor de volgende test.
{% </steps> %}

{% <example img="/images/split-testing-one-change.webp" alt="Een getekend paar identieke webpagina's, één met een groene vierkante knop en één met een blauwe afgeronde knop; de knoppen zijn rood omcirkeld, met een isgelijkteken en een kruis tussen de pagina's, en een muisaanwijzer op de blauwe knop"> %}
### Verander één ding

Twee versies van een pagina zijn in alles gelijk op één ding na, hier de knop. Als de resultaten verschillen, weet je wat de oorzaak was. Als je meerdere dingen tegelijk verandert, kun je niet zeggen welke wijziging het verschil maakte.
{% </example> %}

Om versies aan sommige gebruikers wel en aan andere niet uit te brengen, kun je dezelfde technieken gebruiken als voor [Canary Releases](/practice/canary-release/) {{ <en /> }} en [Blue/Green Deployments](/practice/blue-green-deployments/) {{ <en /> }}.

{{ <youtube id="zFMgpxG-chM" title="What is A/B Testing? | Data Science in Minutes" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Split Testing - A/B-testen met je team, klanten of belanghebbenden.

- [The ultimate guide to A/B testing](https://www.smashingmagazine.com/2010/06/the-ultimate-guide-to-a-b-testing/) {{ <en /> }} door Paras Chopra, op Smashing Magazine
- [The ABCs of A/B testing](https://marketingland.com/the-abcs-of-ab-testing-42554) {{ <en /> }} door Cara Olson, op Marketing Land
- [Blue-green deployments, A/B testing, and canary releases](https://web.archive.org/web/20151224232923/http://blog.christianposta.com/deploy/blue-green-deployments-a-b-testing-and-canary-releases/) {{ <en /> }} door Christian Posta (gearchiveerde kopie)
- [The Lean Startup](https://theleanstartup.com/) {{ <en /> }} door Eric Ries
- [Split Testing - Multivariate Testing](/nl/practice/split-testing-multivari-testing/)
- [Design of Experiments](/nl/practice/design-of-experiments/)
