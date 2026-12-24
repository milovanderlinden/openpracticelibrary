---
title: Ubiquitous Language
template: practice.html
lang: nl
date: '2023-01-10T09:22:39.364000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Leg de begrippen en concepten van een bedrijfsdomein ondubbelzinnig vast.
  authors:
  - jtudelag
  - milovanderlinden
  contributors:
  - author: jtudelag
    date: '2023-01-10'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - culture
  - learn
  - foundation
  mobiusTag: foundation
  icon: /images/ubiquitous-language-illustration.webp
  jumbotronAlt: Twee mensen, elk met een tekstballon met een andere groene vorm, een vierkant en een cirkel, met pijlen van beiden naar een open boek in het midden dat een vierkant, een cirkel en een driehoek met hun beschrijvingen bevat
  people: 3+
  time: Doorlopend
  difficulty: easy
  participants:
  - Team
  - Product Owner
  - Belanghebbenden
  - Gebruikers
  perspectives:
  - domain-driven-design
---

## Introductie

Ubiquitous Language is de praktijk om een precieze, ondubbelzinnige taal op te bouwen die iedereen deelt die bij het ontwikkelen van de software betrokken is. Meestal is het een gemeenschappelijke taal van het ontwikkelteam en de gebruikers, maar het houdt daar niet op: de Product Owner en andere belanghebbenden nemen haar ook over.

De praktijk komt uit Domain-Driven Design. Eric Evans introduceerde haar in 2003, in zijn boek "Domain-Driven Design: Tackling Complexity in the Heart of Software".

## Waarom?

Als een bedrijfsdomein complex is, begrijpen teamleden en gebruikers hetzelfde concept vaak verschillend. Voorbeelden zijn "time travelling" bij het ontwikkelen van AI-modellen, of "merge versus join" in data engineering.

Zonder gedeeld begrip levert het team langzamer en met minder kwaliteit. Gebruikers raken ook gefrustreerd, omdat wat er gebouwd wordt niet is wat ze voor ogen hadden.

Een Ubiquitous Language helpt om:

- het bedrijfsdomein en de gebruikers beter te begrijpen
- dubbelzinnigheid uit het ontwikkelproces te halen
- een gemeenschappelijke taal te creëren voor iedereen die betrokken is, vooral ontwikkelaars en gebruikers

## In de praktijk

{% <example img="/images/ubiquitous-language-glossary.webp" alt="Een open boek met drie items, elk een gekleurde vorm, een groen vierkant, een blauwe cirkel en een oranje driehoek, gevolgd door regels tekst op beide pagina's"> %}
### De woordenlijst

Het resultaat van de praktijk is een woordenlijst van begrippen en concepten, met hun definities. Maak die beschikbaar voor iedereen die betrokken is, niet alleen voor de ontwikkelaars, zodat ze hem kunnen lezen en nakijken. Een git-repository werkt goed, omdat wijzigingen dan te volgen en voor te stellen zijn.

Wees niet bang om te tekenen in plaats van te schrijven: sommige concepten zijn makkelijker uit te leggen in een diagram dan in woorden.
{% </example> %}

{% <stages> %}
{% <stage img="/images/ubiquitous-language-collect.webp" label="Verzamelen"> %}
Concepten uit andere praktijken
{% </stage> %}
{% <stage img="/images/ubiquitous-language-define.webp" label="Definiëren"> %}
Schrijf de definities
{% </stage> %}
{% <stage img="/images/ubiquitous-language-validate.webp" label="Toetsen"> %}
Vraag om feedback
{% </stage> %}
{% <stage img="/images/ubiquitous-language-iterate.webp" label="Itereren"> %}
Houd het levend
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Verzamel concepten uit het domein.** Haal ze uit andere praktijken. [Event Storming](/nl/practice/event-storming/) is de perfecte plek om te beginnen: luister naar concepten die belangrijk zijn voor het domein, maar die niet alle deelnemers op dezelfde manier begrijpen. Andere praktijken voor ontdekking, zoals [Impact Mapping](/nl/practice/impact-mapping/) en [Empathy Mapping](/practice/empathy-mapping/) {{ <en /> }}, werken ook goed.
2. **Definieer ze.** Schrijf een definitie voor elk concept, of teken het.
3. **Toets ze.** Controleer de definities bij het ontwikkelteam, de gebruikers, de Product Owner en anderen, en vraag om feedback.
4. **Itereer.** Blijf de woordenlijst verfijnen, en gebruik dezelfde woorden in gesprekken, in de backlog en in de code.
{% </steps> %}

## Media

{{ <youtube id="pMuiVlnGqjk" title="What is DDD - Eric Evans - DDD Europe 2019" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Ubiquitous Language met je team, klanten of belanghebbenden.

- [Ubiquitous Language](https://martinfowler.com/bliki/UbiquitousLanguage.html) {{ <en /> }} van Martin Fowler
- [Domain-Driven Design: Tackling Complexity in the Heart of Software](https://www.domainlanguage.com/ddd/) {{ <en /> }} van Eric Evans
- [Developing the Ubiquitous Language](https://thedomaindrivendesign.io/developing-the-ubiquitous-language/) {{ <en /> }}
- [Event Storming](/nl/practice/event-storming/)
- [Domain Storytelling](/nl/practice/domain-storytelling/)
