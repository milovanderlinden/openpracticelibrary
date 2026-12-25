---
title: Expand and Contract Pattern
template: practice.html
lang: nl
date: '2020-07-23T05:12:29.611000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Een patroon dat helpt bij moderniserings- en migratieprojecten.
  authors:
  - gsampaio-rh
  - milovanderlinden
  contributors:
  - author: gsampaio-rh
    date: '2020-07-23'
  - author: milovanderlinden
    date: '2026-12-25'
  area: delivery-deliver
  perspectives: []
  participants:
  - Ontwikkelteam
  mobiusTag: delivery
  icon: /images/expand-and-contract-pattern-illustration.webp
  jumbotronAlt: Een tijdlijnpijl boven drie groepen balken. De eerste groep is helemaal paars, de middelste groep heeft paarse en groene balken naast elkaar, en de laatste groep is helemaal groen
---
## Introductie

Het expand and contract pattern, ook wel parallel change genoemd, is een veilige manier om een wijziging door te voeren die anders dingen kapot zou maken: een wijziging aan een interface, een API, een databaseschema of een heel systeem. In plaats van alles in één keer te veranderen, splits je de wijziging in drie fasen: **uitbreiden** (expand), **migreren** (migrate) en **inkrimpen** (contract).

{% <example img="/images/expand-and-contract-pattern-phases.webp" alt="Drie kaarten naast elkaar, elk met drie laptops verbonden met een dienst met een tandwiel. In de eerste heeft de dienst een paarse en een groene aansluiting en gebruiken alle laptops de paarse. In de tweede gebruiken twee laptops de groene aansluiting en één nog de paarse. In de derde is de paarse aansluiting weg en gebruiken alle laptops de groene" wide={true}> %}
#### Uitbreiden, migreren, inkrimpen

1. **Uitbreiden:** voeg de nieuwe versie toe naast de oude. Beide werken tegelijk, en bestaande gebruikers merken niets.
2. **Migreren:** zet de gebruikers van de oude versie een voor een over naar de nieuwe versie, in hun eigen tempo.
3. **Inkrimpen:** als niemand de oude versie meer gebruikt, haal je haar weg.
{% </example> %}

Danilo Sato beschreef het patroon als [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html) {{ <en /> }} op de site van Martin Fowler, en Tim Wellhausen schreef het uit als het patroon [Expand and Contract](https://www.tim-wellhausen.de/papers/ExpandAndContract/ExpandAndContract.html) {{ <en /> }}.

## Waarom?

- **Geen big bang.** Je hoeft nooit de aanbieder en al zijn gebruikers op hetzelfde moment te veranderen. Elke stap is klein en kan op zichzelf gereleased worden.
- **Geen downtime.** De oude en de nieuwe versie draaien naast elkaar, zodat het systeem tijdens de hele wijziging blijft werken.
- **Gebruikers stappen over in hun eigen tempo.** Teams die je API of dienst gebruiken, kunnen migreren wanneer het hun uitkomt. Voor externe gebruikers is de migratiefase meestal de langste.
- **Makkelijk terug te draaien.** Tot de inkrimpfase is de oude versie er nog. Als de nieuwe versie problemen geeft, kunnen gebruikers terugschakelen.
- **Het past bij continuous delivery.** Elke fase houdt de main branch releasebaar, dus het patroon werkt goed samen met [Continuous Deployment](/nl/practice/continuous-deployment/), [Feature Flag](/nl/practice/feature-toggles/) en [Blue Green Deployments](/nl/practice/blue-green-deployments/).

## In de praktijk

{% <stages count={3}> %}
{% <stage img="/images/expand-and-contract-pattern-expand.webp" label="Uitbreiden"> %}
Voeg de nieuwe versie toe naast de oude, zonder de oude te veranderen.
{% </stage> %}
{% <stage img="/images/expand-and-contract-pattern-migrate.webp" label="Migreren"> %}
Zet alle gebruikers stap voor stap over naar de nieuwe versie.
{% </stage> %}
{% <stage img="/images/expand-and-contract-pattern-contract.webp" label="Inkrimpen"> %}
Haal de oude versie weg zodra niemand haar gebruikt.
{% </stage> %}
{% </stages> %}

### Een database veranderen

{% <example img="/images/expand-and-contract-pattern-database.webp" alt="Vier databasetabellen op een rij, verbonden met pijlen. De eerste heeft twee blauwe kolommen en een paarse kolom. De tweede voegt een lege groene kolom toe. In de derde is de groene kolom gevuld. De vierde heeft alleen de blauwe kolommen en de groene kolom: de paarse kolom is weg" wide={true}> %}
#### Een kolom hernoemen of vervangen

Een database is een typische plek om het patroon te gebruiken, omdat de applicatie en de data niet op precies hetzelfde moment kunnen veranderen.

1. **Uitbreiden:** voeg de nieuwe kolom toe, naast de oude.
2. De applicatie schrijft naar beide kolommen.
3. Kopieer de bestaande data van de oude kolom naar de nieuwe.
4. **Migreren:** de applicatie leest uit de nieuwe kolom. Controleer of alles werkt.
5. Stop met schrijven naar de oude kolom.
6. **Inkrimpen:** haal de oude kolom weg.

Elke stap is een aparte release, en je kunt na elke stap stoppen of teruggaan.
{% </example> %}

### Een API veranderen

{% <steps> %}
1. **Uitbreiden:** voeg het nieuwe endpoint of veld toe, en houd het oude werkend. Markeer het oude als verouderd (deprecated).
2. **Migreren:** informeer de gebruikers van de API, help ze over te stappen, en meet wie de oude versie nog gebruikt.
3. **Inkrimpen:** als de oude versie niet meer gebruikt wordt, of de afgesproken datum voorbij is, haal je haar weg.
{% </steps> %}

### Een systeem moderniseren

Hetzelfde idee werkt op grotere schaal. Als je een oud systeem vervangt, bouw je het nieuwe ernaast, zet je functies en gebruikers een voor een over, en zet je het oude systeem aan het eind uit. Dat staat bekend als de [Strangler Fig Application](https://martinfowler.com/bliki/StranglerFigApplication.html) {{ <en /> }}.

### Tips

- Vergeet de inkrimpfase niet. Twee versies naast elkaar zijn meer werk om te onderhouden, en de oude wordt een risico als niemand haar weghaalt.
- Meet het gebruik van de oude versie, zodat je weet wanneer je haar veilig kunt weghalen.
- Spreek een deadline af voor de migratiefase, vooral met externe gebruikers.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van het Expand and Contract Pattern met je team, klanten of belanghebbenden.

- [Danilo Sato: Parallel Change (martinfowler.com)](https://martinfowler.com/bliki/ParallelChange.html) {{ <en /> }}
- [Tim Wellhausen: Expand and Contract](https://www.tim-wellhausen.de/papers/ExpandAndContract/ExpandAndContract.html) {{ <en /> }}
- [Martin Fowler: Strangler Fig Application](https://martinfowler.com/bliki/StranglerFigApplication.html) {{ <en /> }}
- [Feature Flag](/nl/practice/feature-toggles/)
- [Blue Green Deployments](/nl/practice/blue-green-deployments/)
