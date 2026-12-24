---
title: Code Review
template: practice.html
lang: nl
date: '2020-08-12T20:44:12.964000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Verbeter kwaliteit en kennisdeling door samenwerking en peer review.
  authors:
  - mabulgu
  - milovanderlinden
  contributors:
  - author: mabulgu
    date: '2020-08-12'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - learn
  mobiusTag: delivery
  icon: /images/code-review-illustration.webp
  jumbotronAlt: Een codewijziging in een editorvenster, met verwijderde regels in oranje en toegevoegde regels in groen. Twee reviewopmerkingen wijzen naar de gewijzigde regels, twee reviewers staan ernaast, en een groen vinkje keurt de wijziging goed
  people: 2+
  time: 10-60 min
  difficulty: easy
  participants:
  - Developers
---

## Introductie

Code review is een activiteit voor kwaliteitsborging van software waarbij iemand anders dan de auteur een stuk code controleert voordat het deel van het product wordt. De reviewer leest de wijziging, stelt vragen en stelt verbeteringen voor; de auteur antwoordt en verbetert de code. Samen zorgen ze dat de code schoon is, doet wat ze moet doen, en te begrijpen is voor de volgende developer die ermee te maken krijgt.

Code review komt in veel vormen: van een blik van tien minuten op een bugfix, tot een pull request op GitHub of GitLab, tot een overleg waarin het team samen door de code loopt. [Pair programming](/nl/practice/pair-programming/) en [mob programming](/nl/practice/mob-programming/) zijn ook vormen van code review, waarbij de code wordt beoordeeld terwijl ze wordt geschreven.

## Waarom?

- **Gezamenlijk eigenaarschap van de code.** Het belangrijkste voordeel van code review is [collective code ownership](https://wiki.c2.com/?CollectiveCodeOwnership) {{ <en /> }}, een idee uit [eXtreme Programming (XP)](http://www.extremeprogramming.org/) {{ <en /> }}: de [code](https://martinfowler.com/bliki/CodeOwnership.html) {{ <en /> }} is van niemand persoonlijk, maar van het team. Iedereen kan bij alles en alles veranderen, omdat meer dan één persoon elk deel kent.
- **Vang problemen vroeg.** Een probleem dat in een review wordt gevonden, is goedkoper op te lossen dan een probleem dat bij het testen wordt gevonden, of door een gebruiker. In zijn boek [Code Complete](https://learning.oreilly.com/library/view/code-complete-second/0735619670/) {{ <en /> }} zegt Steve McConnell het zo:

  > Een deel van het managen van een software-engineeringproces is problemen vangen in de fase met de "laagste waarde", dat wil zeggen: op het moment dat er het minst is geïnvesteerd en problemen het minst kosten om te verhelpen. Om dat doel te bereiken, gebruiken developers "quality gates": periodieke tests of reviews die bepalen of de kwaliteit van het product in een fase goed genoeg is om door te gaan naar de volgende.

- **Programmeren zonder ego.** Als reviewen normaal is, zijn fouten ook normaal, en makkelijker te accepteren en te herstellen. Zoals Jeff Atwood zegt: ["hoeveel 'karate' je ook kent, iemand anders zal altijd meer weten"](https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/) {{ <en /> }}. En als de reviewer minder weet dan de auteur, vraagt de review juist om respect en geduld.
- **Deel kennis.** Reviews verspreiden kennis van de code en het systeem door het team, en zijn een natuurlijke manier om nieuwere engineers te begeleiden.
- **En meer.** Betere code, minder defecten, gemotiveerde committers, en op de lange termijn betere schattingen.

## In de praktijk

### Waar je op let

{% <steps> %}
- **Schone code:** Is de code [clean](https://learning.oreilly.com/library/view/clean-code/9780136083238/) {{ <en /> }}?
- **Ontwerp:** Is de code goed ontworpen, en past ze bij je systeem?
- **Functionaliteit:** Gedraagt de code zich zoals de developer bedoelde? Is het het juiste gedrag voor gebruikers? Zijn, kijkend naar de eisen, alle gevallen volledig geïmplementeerd?
- **Complexiteit:** Kan de code eenvoudiger? Zou een andere developer deze code makkelijk begrijpen en gebruiken als die er in de toekomst mee te maken krijgt? Zoals Martin Fowler schrijft in [Refactoring: Improving the Design of Existing Code](https://learning.oreilly.com/library/view/refactoring-improving-the/9780134757681/) {{ <en /> }}:

  > Elke dwaas kan code schrijven die een computer begrijpt. Goede programmeurs schrijven code die mensen begrijpen.

- **Tests:** Heeft de code correcte, goed ontworpen geautomatiseerde tests? Zijn de nieuwe tests voldoende voor de nieuwe code? Moeten bestaande tests veranderen door de wijziging in de code?
- **Namen:** Heeft de developer duidelijke namen gekozen voor variabelen, klassen, methodes enzovoort?
- **Commentaar:** Is het commentaar duidelijk en nuttig?
- **Stijl:** Volgt de code de bestaande stijlgidsen?
- **Documentatie:** Heeft de developer ook de relevante documentatie bijgewerkt?
{% </steps> %}

### Soorten review

Code reviews zijn in drie soorten te verdelen, naar hoe lang ze duren en waar ze voor zijn.

{% <stages count={3}> %}
{% <stage img="/images/code-review-inspection.webp" label="Inspectie"> %}
Een lange review van ongeveer een uur, met een moderator.
{% </stage> %}
{% <stage img="/images/code-review-walkthrough.webp" label="Walkthrough"> %}
Een werkoverleg om uit te leggen en te leren.
{% </stage> %}
{% <stage img="/images/code-review-short.webp" label="Korte review"> %}
Ongeveer tien minuten, voor een kleine wijziging.
{% </stage> %}
{% </stages> %}

- **Inspecties** zijn lange reviews van ongeveer een uur. Een derde persoon kan aansluiten als moderator, om de review te begeleiden. Houd de klok in de gaten: na een uur neemt de aandacht voor details meestal af.
- **Walkthroughs** kosten veel minder tijd, en worden vaak een werkoverleg. Ze zijn een goede kans voor senior developers om concepten uit te leggen aan nieuwere programmeurs.
- **Korte reviews** duren ongeveer tien minuten, voor kleine wijzigingen zoals bugfixes en releasefixes.

### Een pull request reviewen

De meest gebruikte manier om code te reviewen is tegenwoordig de pull request (in GitLab een merge request).

{% <stages> %}
{% <stage img="/images/code-review-open.webp" label="1 · Openen"> %}
Stel de wijziging voor vanuit een branch.
{% </stage> %}
{% <stage img="/images/code-review-review.webp" label="2 · Reviewen"> %}
Geef commentaar op de regels die ertoe doen.
{% </stage> %}
{% <stage img="/images/code-review-discuss.webp" label="3 · Bespreken"> %}
Antwoord, verbeter, en push opnieuw.
{% </stage> %}
{% <stage img="/images/code-review-merge.webp" label="4 · Mergen"> %}
Keur goed, en merge in de hoofdlijn.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Open de pull request.** De auteur beschrijft wat de wijziging doet en waarom, en vraagt een of meer reviewers ernaar te kijken. Houd de wijziging klein: een kleine pull request krijgt een betere review, en krijgt die eerder.
2. **Review.** De reviewers lezen de wijziging met de vragen hierboven in gedachten, en geven commentaar op specifieke regels. Ze kunnen ook de code draaien, of de resultaten van de geautomatiseerde tests bekijken.
3. **Bespreek.** De auteur beantwoordt het commentaar, en verbetert de code waar nodig. Gaat het gesprek te vaak heen en weer, praat dan in plaats van te typen.
4. **Keur goed en merge.** Als de reviewers tevreden zijn, keuren ze de wijziging goed, en wordt ze in de hoofdlijn gemerged.
{% </steps> %}

{% <example img="/images/code-review-comment.webp" alt="Een voorbeeld van een reviewopmerking. Een functie met drie geneste if-statements is gemarkeerd. De reviewer schrijft: Suggestie: kunnen we hier eerder returnen? Met drie geneste ifs komt elke foutmelding ver van de controle te staan waar ze bij hoort, waardoor je makkelijk een geval mist. De auteur antwoordt: Goed punt, aangepast. Dat maakt het ook makkelijker de controle op de gebruikersnaam toe te voegen die we nog nodig hebben. Een groen vinkje keurt de wijziging goed" wide={true}> %}
#### Een opmerking die helpt

Een voorbeeld van een reviewopmerking bij een pull request. De reviewer is specifiek, legt uit *waarom* de wijziging zou helpen, en brengt het als suggestie. De opmerking gaat over de code, niet over de persoon die haar schreef.
{% </example> %}

### Reviews zonder ego

Een review werkt alleen als mensen zich veilig voelen om hun code te laten reviewen. Zoals Jeff Atwood schrijft in [The Ten Commandments of Ego-less Programming](https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/) {{ <en /> }}:

> **Je bent niet je code.** Onthoud dat het hele punt van een review is problemen te vinden, en er zullen problemen gevonden worden. Vat het niet persoonlijk op als er een boven water komt.

- **Als reviewer** geef je commentaar op de code, niet op de auteur. Stel vragen in plaats van opdrachten te geven, leg je redenering uit, en noem ook wat goed is.
- **Als auteur** vat je het niet persoonlijk op. Elke opmerking is een kans om te leren, en de reviewer staat aan jouw kant.

### Welke techniek?

{% <example img="/images/code-review-efficiency.webp" alt="Technieken voor code review gerangschikt van hogere naar lagere efficiëntie: mob programming en pair programming, waarbij code wordt gereviewd terwijl je haar schrijft; dan pull requests, de efficiëntste techniek na het schrijven; dan code review-sessies, over de schouder meekijken, een code buddy, en via reviewtools"> %}
#### Van hogere naar lagere efficiëntie

[Mob programming](/nl/practice/mob-programming/), [pair programming](/nl/practice/pair-programming/) en varianten zoals [ping-pong programming](/practice/ping-pong-programming/) {{ <en /> }} geven je ook de voordelen van code review. Het verschil is dat de reviewer naast je zit, en je code reviewt terwijl je haar schrijft. Daarmee zijn het de efficiëntste technieken.

Van de technieken waarbij code wordt gereviewd nadat ze is geschreven, zijn pull requests het efficiëntst. Daarom worden ze zo veel gebruikt op platforms als GitHub en GitLab.

<p class="practice-credit">Gebaseerd op <a href="https://speakerdeck.com/lemiorhan/10-faulty-behaviors-of-code-review?slide=7">10 Faulty Behaviors of Code Review</a> van Lemi Orhan Ergin</p>
{% </example> %}

## Media

{{ <youtube id="1Ge__2Yx_XQ" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Code Review met je team, klanten of belanghebbenden.

- [Wikiwand: Code Review](https://www.wikiwand.com/en/Code_review) {{ <en /> }}
- [10 Faulty Behaviors of Code Review](https://speakerdeck.com/lemiorhan/10-faulty-behaviors-of-code-review) {{ <en /> }}
- [Crafting Better Code Reviews](https://dev.to/vaidehijoshi/crafting-better-code-reviews) {{ <en /> }}
- [Google Engineering Practices: Code Review](https://google.github.io/eng-practices/review/) {{ <en /> }}
- [Atlassian's Code Reviews](https://www.atlassian.com/agile/software-development/code-reviews) {{ <en /> }}
- [9 Best Practices for Code Review](https://www.perforce.com/blog/qac/9-best-practices-for-code-review) {{ <en /> }}
- [Code Review Best Practices](https://medium.com/palantir/code-review-best-practices-19e02780015f) {{ <en /> }}
- [The Ten Commandments of Ego-less Programming](https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/) {{ <en /> }}
