---
title: Definition of Done
template: practice.html
lang: nl
date: '2018-08-29T20:14:43.236000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Gedeelde kennis en begrip van wat het betekent dat een werkitem af is voor een team
  authors:
  - tdbeattie
  - mtakane
  - mvmaestri
  - milovanderlinden
  contributors:
  - author: tdbeattie
    date: '2018-08-29'
  - author: mtakane
    date: '2018-08-29'
  - author: mvmaestri
    date: '2018-08-29'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - culture
  mobiusTag: foundation
  icon: /images/definition-of-done-illustration.webp
  jumbotronAlt: Een oranje plakbriefje, een werkitem, gaat door een klembord met vijf afgevinkte punten en komt er groen uit, met een groot groen vinkje
  participants:
  - Het team
  area: foundation-culture-and-collaboration
  people: 2+
  time: 15 minuten
  perspectives:
  - facilitation-tips-for-remote-sessions
  difficulty: easy
---

## Introductie

Een Definition of Done is een korte lijst criteria waaraan elk werkitem moet voldoen voordat iemand in het team het af noemt. Het team stelt die samen op, houdt hem bij en houdt zich er zelf aan, en deelt hem met de mensen om het team heen.

Het is ook de plek voor het werk dat voor elk werkitem gedaan moet worden, zowel functioneel als niet-functioneel: reviews, tests, documentatie, securitycontroles. In plaats van dat voor elk item opnieuw af te spreken, spreekt het team het één keer af.

{% <example img="/images/DoD.webp" alt="Foto: een met de hand beschreven flip-overvel op een glazen wand, met de titel Definition of Done en een afgevinkt vakje. Erop staat: 1, is door een collega gereviewd; 2, is door de PM goedgekeurd; 3, codedekking, kritieke paden; 4, doorstaat de kwaliteitspoorten van de pipeline; 5, is uitrolbaar naar OCP; 6, uitvoeringsdocumentatie is geschreven; 7, voldoet aan de acceptatiecriteria"> %}
#### Een voorbeeld

De Definition of Done van een team op een flip-over:

1. Is door een collega gereviewd
2. Is door de PM goedgekeurd
3. Codedekking van de kritieke paden
4. Doorstaat de kwaliteitspoorten van de pipeline
5. Is uitrolbaar naar OCP (OpenShift Container Platform)
6. Uitvoeringsdocumentatie is geschreven
7. Voldoet aan de acceptatiecriteria
{% </example> %}

## Waarom?

- **Gedeelde verwachtingen.** Het team en zijn belanghebbenden zijn het eens over wat "af" inhoudt, bijvoorbeeld werk aan kwaliteit, borging en documentatie tijdens het opleveren.
- **Kwaliteit ingebouwd.** Werk aan kwaliteit gebeurt voor elk increment, in plaats van dat het voor het eind wordt bewaard.
- **Geen verborgen werk.** "Af, maar moet nog getest worden" verdwijnt. Af is af.
- **Eerlijke voortgang.** Alleen items die aan de definitie voldoen, tellen als af, dus plannen en grafieken laten zien waar het team echt staat.

{% <example img="/images/definition-of-done-vs-acceptance-criteria.webp" alt="Drie werkitems op plakbriefjes, elk met een eigen aantal acceptatiecriteria als stippen, leiden allemaal naar één klembord met vijf afgevinkte criteria, de Definition of Done. Een pijl leidt verder naar een groot groen vinkje" wide={true}> %}
#### Niet hetzelfde als acceptatiecriteria

Acceptatiecriteria beschrijven wat één bepaald item moet doen, en ze verschillen per item. De Definition of Done geldt voor alle items op dezelfde manier. Een veelvoorkomende regel in de Definition of Done is dat aan de acceptatiecriteria van het item is voldaan. Zo hebben *boeken zoeken*, *een boek reserveren* en *een boete betalen* elk hun eigen acceptatiecriteria, maar alle drie moeten ze door een collega gereviewd zijn, de tests in de pipeline doorstaan, uitrolbaar zijn, bijgewerkte documentatie hebben en aan hun acceptatiecriteria voldoen.

Zijn tegenhanger aan het begin van het werk is de [Definition of Ready](/nl/practice/definition-of-ready/): wat een item nodig heeft voordat het team eraan begint.
{% </example> %}

## In de praktijk

{% <stages> %}
{% <stage img="/images/definition-of-done-brainstorm.webp" label="1 · Brainstormen"> %}
Wat moet er gelden voor elk afgerond item?
{% </stage> %}
{% <stage img="/images/definition-of-done-agree.webp" label="2 · Afspreken"> %}
Controleer of iedereen zich eraan kan verbinden.
{% </stage> %}
{% <stage img="/images/definition-of-done-visible.webp" label="3 · Zichtbaar maken"> %}
Hang hem naast het bord van het team.
{% </stage> %}
{% <stage img="/images/definition-of-done-revisit.webp" label="4 · Herzien"> %}
Verbeter hem naarmate het team leert.
{% </stage> %}
{% </stages> %}

{% <example img="/images/definition-of-done-create.webp" alt="Een vel met zes gekleurde plakbriefjes, de criteria. Er staan vier mensen omheen; drie steken een duim omhoog, één een duim omlaag" wide={true}> %}
#### Stel hem samen op

Het hele team schrijft de criteria op plakbriefjes, groepeert ze en spreekt een korte lijst af. Typische criteria: door een collega gereviewd, tests slagen, uitrolbaar, documentatie bijgewerkt, toegankelijk, securityscan gedaan. Een snelle stemming, zoals Romeins stemmen, laat zien of iedereen zich eraan kan verbinden. Een duim omlaag is een goed moment om te praten, geen veto om te negeren.
{% </example> %}

{% <steps> %}
1. **Breng het hele team bij elkaar,** met de Product Owner, voor ongeveer een kwartier.
2. **Vraag: wat moet er gelden voor elk item voordat we het af noemen?** Iedereen schrijft ideeën op plakbriefjes: reviews, tests, documentatie, uitrol, security, toegankelijkheid.
3. **Groepeer en bespreek** de briefjes, en haal dubbele weg.
4. **Spreek** een korte lijst af waar iedereen zich aan kan verbinden. Controleer dat met Romeins stemmen (iedereen steekt tegelijk een duim omhoog, opzij of omlaag), [Confidence Voting](/nl/practice/confidence-voting/), of een plakbriefje met ieders naam.
5. **Maak hem zichtbaar.** Hang hem naast het bord van het team, of zet hem vast in je digitale tools, en deel hem met belanghebbenden.
6. **Gebruik hem** telkens als iemand een item naar Klaar wil verplaatsen.
7. **Herzie hem** regelmatig, bijvoorbeeld in een [retrospective](/nl/practice/retrospectives/). Naarmate het team beter wordt, kan de definitie strenger worden.
{% </steps> %}

### Tips

- **Begin klein.** Een paar criteria waar het team echt aan voldoet, zijn beter dan een lange lijst die het negeert.
- **Maak de criteria controleerbaar.** "Tests slagen in de pipeline" is duidelijk; "goede kwaliteit" niet.
- **Volg de standaard van je organisatie.** Als je organisatie een Definition of Done heeft, neemt de definitie van je team die als minimum op, zoals de [Scrum Guide](https://scrumguides.org/scrum-guide.html#commitment-definition-of-done) {{ <en /> }} beschrijft.

### Tips voor werken op afstand

- Het is vrij makkelijk om op afstand een Definition of Ready en een Definition of Done af te spreken.
- Eén persoon kan faciliteren en opschrijven wat iedereen inbrengt, of iedereen kan er samen aan schrijven.
- Gebruik een virtueel whiteboard, en technieken als Romeins stemmen of een plakbriefje met je naam toevoegen, om consensus te bereiken. Zie ook de [tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/).

## Links die we aanraden

Met deze links duik je dieper in het toepassen van de Definition of Done met je team, klanten of belanghebbenden.

- [De Definition of Done in de Scrum Guide](https://scrumguides.org/scrum-guide.html#commitment-definition-of-done) {{ <en /> }}
- [Cursus van 5 minuten van Scrum Inc](https://www.scruminc.com/definition-of-done/) {{ <en /> }}
- [Walking through the Definition of Done](https://www.scrum.org/resources/blog/walking-through-definition-done) {{ <en /> }}
- [How to create your team's Definition Of Done](https://agilelearninglabs.com/2018/02/how-to-create-your-teams-definition-of-done/) {{ <en /> }}
- [Definition of Ready](/nl/practice/definition-of-ready/)
- [Tips voor het faciliteren op afstand](/nl/blog/facilitation-tips-for-remote-sessions/)
