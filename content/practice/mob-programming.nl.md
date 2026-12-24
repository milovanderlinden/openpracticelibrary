---
title: Mob Programming
template: practice.html
lang: nl
date: '2018-08-31T11:28:28.928000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Zoals pair programming, maar met het hele team.
  authors:
  - sammarland-rh
  - syvanen
  - jonathanjohnston
  - ilaria66
  - mvmaestri
  - milovanderlinden
  contributors:
  - author: sammarland-rh
    date: '2018-08-31'
  - author: syvanen
    date: '2018-08-31'
  - author: jonathanjohnston
    date: '2018-08-31'
  - author: ilaria66
    date: '2018-08-31'
  - author: mvmaestri
    date: '2018-08-31'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - culture
  - delivery
  - learn
  mobiusTag: foundation
  icon: /images/mob-programming-illustration.webp
  jumbotronAlt: Een getekend team rond één groot scherm met code; één persoon zit achter het toetsenbord en de anderen praten in tekstballonnen
  participants:
  - Ontwikkelteam
  area: foundation-culture-and-collaboration
  people: 3+
  time: Wisselend
  perspectives:
  - facilitation-tips-for-remote-sessions
  difficulty: easy
---

## Introductie

Bij mob programming komt het hele team samen om één feature of één stuk functionaliteit te bouwen, tegelijk, op één computer.

Je kunt het ook gebruiken als **mob learning**, als je snel nieuwe informatie wilt delen die iedereen in het team nodig heeft.

{% <example img="/images/mob-programming-team.webp" alt="Een foto van vier ontwikkelaars rond een bureau met twee grote monitors vol code en een laptop; een wijst naar het scherm terwijl een ander typt"> %}
#### Het hele team, één scherm

Iedereen kijkt naar dezelfde code, en het team bespreekt het werk samen.
{% </example> %}

## Waarom?

- **Gedeeld begrip.** Het hele team begrijpt hoe een feature wordt gebouwd of een probleem wordt opgelost.
- **Snel inwerken.** Het is een snelle manier om nieuwe teamleden bij te praten.
- **Kennis delen.** Nieuwe informatie bereikt iedereen tegelijk.

## In de praktijk

{% <stages> %}
{% <stage img="/images/mob-programming-screen.webp" label="Eén scherm"> %}
Iedereen kan het zien.
{% </stage> %}
{% <stage img="/images/mob-programming-driver.webp" label="Driver"> %}
Achter het toetsenbord.
{% </stage> %}
{% <stage img="/images/mob-programming-navigators.webp" label="Navigators"> %}
Praten het door.
{% </stage> %}
{% <stage img="/images/mob-programming-rotate.webp" label="Wisselen"> %}
Korte beurten.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Zet één scherm klaar.** De makkelijkste manier om te mobben is één laptop aangesloten op een groot scherm of een beamer die het hele team kan zien.
2. **Kies een driver.** De persoon achter toetsenbord en muis is de **driver**. De anderen zijn **navigators**.
3. **Bouw het samen.** Het team bouwt de feature door de ontwikkeling samen door te praten; de driver typt.
4. **Wissel.** Als je aan het bouwen bent, wissel dan regelmatig van driver. Korte beurten houden iedereen gefocust en alle meningen in beeld. Voor kennis delen is wisselen niet nodig.
{% </steps> %}

{% <example img="/images/mob-programming-roles.webp" alt="Een getekend team rond een groot scherm met code: een oranje driver achter het toetsenbord in het midden, vier navigators eromheen met tekstballonnen, een groene pijl die langs de rij gaat, en een oranje stopwatch"> %}
#### Driver en navigators

De driver (oranje) typt; de navigators besluiten samen wat er getypt wordt. Als de stopwatch afloopt, gaat het toetsenbord naar de volgende persoon.

Stille momenten waarin mensen nadenken en werken zijn prima. Niemand hoeft de hele tijd te praten.
{% </example> %}

### Mobben op afstand

{% <example img="/images/mob-programming-remote.webp" alt="Een getekend videogesprek: één groot gedeeld scherm met code bovenaan, en daaronder zes videotegels van teamleden, elk met een groen cameralampje"> %}
#### Tips voor mobben op afstand

- **Houd camera's aan,** en houd een doorlopend, open videogesprek, alsof je in dezelfde ruimte zit. Met videotools met breakout rooms kun je parallel pairen en mobben.
- **Eén gedeeld scherm.** Eén facilitator deelt het hoofdscherm, zodat iedereen ziet waar de focus ligt. Tools die laten zien waar iedereen op de pagina is, helpen het team bij hetzelfde onderwerp te houden.
- **Wissel de leiding** van de sessies. Zo blijft het team betrokken, is er minder passief gedrag, en raakt niet één persoon vermoeid.
- **Gebruik dezelfde tools** voor documenten en whiteboards, zodat iedereen makkelijk kan meedoen.
{% </example> %}

### Mobben op documenten

Pairen en mobben werken ook voor documenten, niet alleen voor code.

- **Eerst verbreden, dan samenbrengen.** Laat het team aan het begin alle ideeën in een leeg document zetten. Spreek daarna de structuur af, en verdeel het werk.
- **Iedereen typt.** In een documentatiemob kan iedereen tegelijk in het document typen, anders dan bij een programmeermob met één persoon achter het toetsenbord.
- **Houd bij wie wat doet.** Noteer bij het verdelen van het werk wie verantwoordelijk is voor elk deel. Zo is de status ook makkelijker te volgen.

{{ <youtube id="jhImlR4_Vto" title="Taming the Mob: An Intro to Mob Programming" lang="nl" /> }}

{{ <youtube id="SHOVVnRB4h0" title="Mob Programming: A Whole Team Approach • Woody Zuill • GOTO 2017" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Mob Programming met je team, klanten of belanghebbenden.

- [Mob programming](https://en.wikipedia.org/wiki/Mob_programming) {{ <en /> }} op Wikipedia
- [The last unicorn developer: pairing and mobbing](https://medium.com/@springdo/the-last-unicorn-developer-pairing-and-mobbing-c2caaa29b54) {{ <en /> }} door Dónal Spring
- [Mob programming](https://web.archive.org/web/20200808054118/https://blog.marland.io/mob-programming/) {{ <en /> }} door Sam Marland (gearchiveerd)
- [Tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/)
- [Pair Programming](/nl/practice/pair-programming/)
