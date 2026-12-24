---
title: Feature Flag
template: practice.html
lang: nl
date: '2018-12-18T19:02:25.307000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Ook bekend als Feature Toggle / Bits / Flipping / Controls
  authors:
  - valyonchev
  - tenfourty
  - milovanderlinden
  contributors:
  - author: valyonchev
    date: '2018-12-18'
  - author: tenfourty
    date: '2018-12-18'
  - author: milovanderlinden
    date: '2026-12-24'
  tags: []
  mobiusTag: options
  icon: /images/feature-toggles-illustration.webp
  jumbotronAlt: Een getekend pad dat zich splitst bij een groene schakelaar. De schakelaar staat aan, dus een doorgetrokken groen pad leidt omhoog naar een ster, terwijl een gestippeld grijs pad omlaag leidt naar een grijze doos
  participants:
  - Product Owner
  - Productteam
  area: foundation-technical
  people: 1+
  time: 1+ uur
  perspectives:
  - product-ownership
  difficulty: moderate
---
## Introductie

Feature flags, ook wel feature toggles, bits, flipping of controls genoemd, zijn een engineeringpraktijk waarmee je **verandert wat je software doet zonder de code te wijzigen en opnieuw uit te rollen**.

In software is een flag een waarde die waar of onwaar is. Een feature is een stuk functionaliteit dat een bepaalde waarde levert. In zijn eenvoudigste vorm is een feature flag gewoon een `if`-statement rond een stuk functionaliteit.

{% <example img="/images/feature-toggles-config.webp" alt="Een configuratiebestand met een groene schakelaar die aan staat, en een pijl naar een scherm dat nu bovenaan een gele banner met een ster toont" wide={true}> %}
#### Een eenvoudig voorbeeld

Deze pseudocode komt uit de [gids over feature flags van CloudBees](https://www.cloudbees.com/blog/ultimate-feature-flag-guide) {{ <en /> }}, voorheen Rollout:

```
if(configFile["IsHoliday"] == true) {
  writeGreetingMessage("Happy holidays!");
}
```

De code leest de variabele `IsHoliday` uit een configuratiebestand, buiten de broncode van het programma. Als die `true` is, roept de code `writeGreetingMessage()` aan met het bericht "Happy holidays!".

Je verandert wat de software doet door het configuratiebestand bij te werken terwijl ze draait. Je wijzigt de code niet en rolt haar niet opnieuw uit.
{% </example> %}

Feature flags scheiden dus het **uitrollen** van code van het **releasen** van een feature. De beslissing kan uit een configuratiebestand komen, uit een scherm tijdens het draaien, of per request genomen worden, op basis van de context: bijvoorbeeld een bepaalde gebruiker of organisatie.

## Waarom?

- **Experimenten.** Laat een nieuwe feature aan sommige gebruikers zien en aan andere niet, en meet het verschil.
- **Veiligere releases.** Zet een nieuwe feature eerst aan voor een kleine groep, en zet haar meteen weer uit als ze problemen geeft.
- **Uitrollen wanneer je wilt.** Onaf werk kan uitgeschakeld naar productie, zodat ontwikkelaars elke dag in de main branch kunnen samenvoegen in plaats van langlevende branches bij te houden.
- **Controle in productie.** Beheerders kunnen een dure of riskante feature uitzetten of terugschroeven zonder nieuwe release.
- **De business beslist wanneer.** De product owner kan een feature releasen wanneer het de business uitkomt, niet wanneer de deployment plaatsvindt.

{% <example img="/images/feature-toggles-release.webp" alt="Een tijdlijn. Aan het begin een raket voor de deployment met een schakelaar die uit staat. Verderop drie punten met schakelaars die aan staan, met daarboven eerst één persoon, dan twee mensen, dan vier mensen"> %}
#### Eerst uitrollen, later releasen

De code wordt uitgerold met de flag uit: nog niemand ziet de feature. Later zet je haar aan, voor één persoon, voor een groep, en uiteindelijk voor iedereen. Als er iets misgaat, zet je haar weer uit.
{% </example> %}

## In de praktijk

Feature flags worden op veel manieren gebruikt:

{% <stages count={3}> %}
{% <stage img="/images/feature-toggles-canary.webp" label="Canary releases"> %}
Release eerst voor een kleine groep. Zie [Canary Release](/nl/practice/canary-release/).
{% </stage> %}
{% <stage img="/images/feature-toggles-dark.webp" label="Dark launches"> %}
Draai nieuwe code in productie zonder dat gebruikers haar zien. Zie [Dark Launches](/nl/practice/dark-launches/).
{% </stage> %}
{% <stage img="/images/feature-toggles-ab.webp" label="Experimenten"> %}
[A/B-tests](/nl/practice/split-testing-a-b-testing/) en [multivariate tests](/nl/practice/split-testing-multivari-testing/).
{% </stage> %}
{% <stage img="/images/feature-toggles-kill.webp" label="Noodschakelaars"> %}
Zet iets meteen uit als het zich misdraagt.
{% </stage> %}
{% <stage img="/images/feature-toggles-migrate.webp" label="Migraties"> %}
Schakel tijdens een migratie of upgrade tussen een oude en een nieuwe dienst.
{% </stage> %}
{% <stage img="/images/feature-toggles-trunk.webp" label="Trunk-based development"> %}
Voeg onaf werk dagelijks samen, uitgeschakeld. Zie [Continuous Deployment](/practice/continuous-deployment/) {{ <en /> }}.
{% </stage> %}
{% </stages> %}

### Vier soorten flags

[Het artikel van Pete Hodgson op martinfowler.com](https://www.martinfowler.com/articles/feature-toggles.html) {{ <en /> }} deelt feature flags in langs twee dimensies: **hoe lang de flag bestaat** (dagen tot jaren) en **hoe dynamisch de beslissing is** (vast bij de deployment, veranderd door tijdens het draaien te herconfigureren, of per request beslist).

{% <example img="/images/feature-toggles-kinds.webp" alt="Een grafiek met twee assen. Langs de horizontale as wordt de beslissing dynamischer, langs de verticale as bestaat de flag langer. Een breed gebied linksonder bevat een raket, een hoog gebied in het midden een tandwiel, een gebied rechtsboven een slot en een gebied rechts in het midden een kolf" wide={true}> %}
#### Release-, experiment-, ops- en permissieflags

- **Releaseflags** (raket) laten je onafgemaakte of ongeteste code uitgeschakeld naar productie brengen. Ze horen dagen of weken te bestaan.
- **Experimentflags** (kolf) worden gebruikt voor A/B- en multivariate tests. Elke gebruiker wordt in een groep geplaatst, en tijdens het draaien krijgt elke groep zijn eigen codepad. De beslissing wordt per request genomen.
- **Opsflags** (tandwiel) bepalen hoe het systeem zich in bedrijf gedraagt. Je voegt er misschien een toe bij het releasen van een feature waarvan het effect op de prestaties onduidelijk is, zodat beheerders haar snel kunnen uitzetten of terugschroeven. Sommige bestaan lang.
- **Permissieflags** (slot) veranderen de features of de ervaring die bepaalde gebruikers krijgen, zoals premiumfeatures voor betalende klanten, of alfa- en bètafeatures voor interne gebruikers en bètatesters. Ze bestaan vaak jaren en worden per request beslist.
{% </example> %}

### Tips

- **Verwijder flags die je niet meer nodig hebt.** Elke flag is een extra tak in de code die je moet testen en onderhouden. Plan het verwijderen van een releaseflag op het moment dat je haar toevoegt.
- **Houd je flags bij.** Weet welke flags er zijn, wie de eigenaar is en wanneer ze weg moeten.
- **Test beide paden.** Zolang een flag bestaat, moet de code met de flag aan én met de flag uit werken.
- **Overweeg een standaard.** [OpenFeature](https://openfeature.dev/) {{ <en /> }} is een open standaard voor feature flags die met veel tools werkt.

### Combineren met andere praktijken

Feature flags maken het veel makkelijker om [A/B-testen](/nl/practice/split-testing-a-b-testing/), [Canary Release](/nl/practice/canary-release/) en [Dark Launches](/nl/practice/dark-launches/) toe te passen, waarbij de flag de nieuwe feature of versie aanzet voor een bepaalde groep gebruikers. Ze zijn onmisbaar voor de praktijk [Design of Experiments](/nl/practice/design-of-experiments/), en ze werken goed samen met [Blue Green Deployments](/nl/practice/blue-green-deployments/) en het [Expand and Contract Pattern](/practice/expand-and-contract-pattern/) {{ <en /> }}.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Feature Flags met je team, klanten of belanghebbenden.

- [Pete Hodgson: Feature Toggles (aka Feature Flags), on martinfowler.com](https://www.martinfowler.com/articles/feature-toggles.html) {{ <en /> }}
- [Wikipedia: Feature toggle](https://en.wikipedia.org/wiki/Feature_toggle) {{ <en /> }}
- [Stack Overflow: What is a "feature flag"?](https://stackoverflow.com/questions/7707383/what-is-a-feature-flag) {{ <en /> }}
- [CloudBees: The ultimate feature flag guide](https://www.cloudbees.com/blog/ultimate-feature-flag-guide) {{ <en /> }}
- [featureflags.io: literature](https://featureflags.io/literature/) {{ <en /> }}
- [OpenFeature](https://openfeature.dev/) {{ <en /> }}
- [Canary Release](/nl/practice/canary-release/)
- [Dark Launches](/nl/practice/dark-launches/)
- [Split Testing - A/B-testen](/nl/practice/split-testing-a-b-testing/)
- [Split Testing - Multivariate Testing](/nl/practice/split-testing-multivari-testing/)
- [Blue Green Deployments](/nl/practice/blue-green-deployments/)
