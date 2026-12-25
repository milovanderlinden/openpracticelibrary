---
title: Everything-as-Code
template: practice.html
lang: nl
date: '2018-08-15T09:37:16+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Sla alles op als code - configuratie, infrastructuur en pipelines
  authors:
  - springdo
  - makentenza
  - milovanderlinden
  contributors:
  - author: springdo
    date: '2018-08-15'
  - author: makentenza
    date: '2018-08-15'
  - author: milovanderlinden
    date: '2026-12-25'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/everything-as-code-illustration.webp
  jumbotronAlt: Een getekend codebestand met drie pijlen die eruit komen, naar een wolk, een serverrek en een tandwiel
  participants: []
  area: foundation-technical
---
## Introductie

Everything as Code is de praktijk waarin je elk deel van een systeem als code behandelt. Je slaat de configuratie op in een versiebeheersysteem zoals git, naast de broncode van de applicatie.

{% <example img="/images/everything-as-code-stack.webp" alt="Zes gekleurde lagen op elkaar gestapeld: netwerkswitches, servers, een besturingssysteem, buildtools, applicatie-instellingen getoond als schakelaars, en uitrol getoond met een raket. Elke laag is met een stippellijn verbonden met een eigen codebestand, en alle bestanden staan op één tijdlijn van commits" wide={true}> %}
#### Van onder naar boven

Sla de configuratie van elke laag op als code: netwerkswitches, bare-metal servers, besturingssystemen, buildconfiguratie, applicatie-eigenschappen en uitrolconfiguratie. Dan wordt elke laag bijgehouden, en kun je haar met één klik opnieuw maken.

Ook het ontwerp van het systeem wordt als code opgeslagen.
{% </example> %}

In de oude wereld van IT vroeg infrastructuur om specialistische vaardigheden, fysieke hardware en kabels. Systemen waren kostbaar en werden zelden aangeraakt of bijgewerkt, vaak omdat de mensen die ze gebouwd hadden het bedrijf verlaten hadden. Cloudcomputing en cloud-native applicaties maakten virtuele infrastructuur goedkoop en makkelijk aan te maken. Als je de configuratie van die omgevingen als code opslaat, kun je hun hele levenscyclus beheren en ze opnieuw maken wanneer je wilt.

## Waarom?

{% <stages count={5}> %}
{% <stage img="/images/everything-as-code-trace.webp" label="Herleidbaar"> %}
Git legt vast wie wat veranderde, en waarom. Elke wijziging kan toegepast en teruggedraaid worden.
{% </stage> %}
{% <stage img="/images/everything-as-code-repeat.webp" label="Herhaalbaar"> %}
Dezelfde code maakt hetzelfde systeem, bij elke aanbieder.
{% </stage> %}
{% <stage img="/images/everything-as-code-tested.webp" label="Getest"> %}
Infrastructuur en code worden gevalideerd voordat ze productie bereiken.
{% </stage> %}
{% <stage img="/images/everything-as-code-phoenix-step.webp" label="Phoenix servers"> %}
Een kapotte server maak je gewoon opnieuw.
{% </stage> %}
{% <stage img="/images/everything-as-code-shared.webp" label="Gedeeld begrip"> %}
Ontwikkelaars en beheer beschrijven het product in dezelfde taal.
{% </stage> %}
{% </stages> %}

- **Herleidbaarheid.** Met je configuratie in git weet je wie haar veranderde en waarom. Wijzigingen kunnen toegepast en teruggedraaid worden, en elke wijziging is te herleiden tot wie haar maakte.
- **Herhaalbaarheid.** Overstappen van de ene cloudaanbieder naar de andere moet eenvoudig zijn. Kiezen waar je uitrolt, moet zijn als die week rondkijken voor de beste prijs. Met alles als code opgeslagen, kun je een systeem in een oogwenk opnieuw maken, bij verschillende aanbieders.
- **Testen.** Infrastructuur en code kunnen uitgerold, gevalideerd en naar productie gebracht worden met het vertrouwen dat ze zich gedragen zoals verwacht.
- **Phoenix servers.** Geen angst meer dat de configuratie van een server langzaam afdrijft. Moet een server gepatcht worden of gaat hij dood, geen probleem: maak hem opnieuw vanuit de opgeslagen configuratie.
- **Gedeeld begrip.** Als een multidisciplinair team Everything as Code gebruikt om alle delen van zijn product te beschrijven, spreken ontwikkelaars en beheer dezelfde taal over de staat van het product en gebruiken ze dezelfde tools om hun doelen te bereiken.

{% <example img="/images/everything-as-code-phoenix.webp" alt="Een grijs serverrek met een rood kruis, een stippellijn naar een codebestand, en een pijl van het codebestand naar een nieuw blauw serverrek met een groen vinkje"> %}
#### De phoenix server

Een server die met de hand gebouwd en met de hand veranderd wordt, wordt langzaam uniek: niemand weet precies hoe hij is ingericht. Martin Fowler noemt dat een snowflake server. Een [phoenix server](https://martinfowler.com/bliki/PhoenixServer.html) {{ <en /> }} is het tegenovergestelde: hij wordt regelmatig vernietigd en opnieuw gemaakt, vanaf nul, vanuit de code. Gaat er een dood, dan gaat er niets verloren.
{% </example> %}

## In de praktijk

{% <steps> %}
1. **Begin met één repository.** Zet de configuratie in versiebeheer naast de applicatie, of in een eigen repository.
2. **Beschrijf de infrastructuur.** Gebruik een tool voor infrastructure as code, zoals [Terraform](https://developer.hashicorp.com/terraform) {{ <en /> }} of de open-source fork [OpenTofu](https://opentofu.org/) {{ <en /> }}, om servers, databases, load balancers, firewallregels, certificaten, queues, monitoring en netwerkinstellingen aan te maken, in elke cloud of in je eigen datacenter.
3. **Beschrijf de configuratie.** Gebruik een tool zoals [Ansible](https://docs.ansible.com/) {{ <en /> }} om het besturingssysteem en de applicaties te installeren en te configureren.
4. **Zet ook de pipeline in code.** Sla de build- en uitrolpipelines op als code, zodat ze net als al het andere een versie hebben en gereviewd worden.
5. **Review wijzigingen als code.** Elke wijziging gaat door een pull request, een review en automatische tests.
6. **Stop met dingen met de hand veranderen.** Elke wijziging gaat via de code. Aanpakken zoals [GitOps](/practice/gitops/) {{ <en /> }} passen de toestand in git automatisch toe op het draaiende systeem.
{% </steps> %}

{% <example img="/images/everything-as-code-repeatable.webp" alt="Een codebestand met vier pijlen: naar drie wolken in verschillende kleuren, elk met een server erin, en naar een kantoorgebouw"> %}
#### Eén codebase, elke plek

Omdat de hele omgeving in code beschreven is, kun je dezelfde omgeving opnieuw maken bij een andere cloudaanbieder of in je eigen datacenter, bijvoorbeeld om te testen, om te herstellen na een ramp, of om te verhuizen.
{% </example> %}

Hetzelfde idee geldt voor documentatie: zie [Docs As Code](/practice/docs-as-code/) {{ <en /> }}. Het werkt goed samen met [Continuous Integration](/nl/practice/continuous-integration/) en [Continuous Deployment](/nl/practice/continuous-deployment/).

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Everything-as-Code met je team, klanten of belanghebbenden.

- [Martin Fowler: Infrastructure As Code](https://martinfowler.com/bliki/InfrastructureAsCode.html) {{ <en /> }}
- [Martin Fowler: Phoenix Server](https://martinfowler.com/bliki/PhoenixServer.html) {{ <en /> }}
- [Terraform](https://developer.hashicorp.com/terraform) {{ <en /> }}
- [OpenTofu](https://opentofu.org/) {{ <en /> }}
- [Documentatie van Ansible](https://docs.ansible.com/) {{ <en /> }}
- [Terence Wong: Everything as Code (EaC), what is it and why is it important?](https://hackernoon.com/everything-as-code-eac-what-is-it-and-why-is-it-important) {{ <en /> }}
- [GitOps](/practice/gitops/) {{ <en /> }}
- [Docs As Code](/practice/docs-as-code/) {{ <en /> }}
