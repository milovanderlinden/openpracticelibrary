---
title: Five Whys (5 Whys)
template: practice.html
lang: nl
date: '2023-09-12T13:15:03.044000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-22'
  subtitle: Kom voorbij de symptomen van een probleem bij de grondoorzaak
  authors:
  - tenfourty
  - milovanderlinden
  contributors:
  - author: tenfourty
    date: '2023-09-12'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/five-whys-5-whys-illustration.webp
  jumbotronAlt: Een getekende plant met boven de grond één groen en één grijs, verwelkend blad. Onder de grond loopt de wortel omlaag langs vier blauwe vraagtekens naar een oranje roos onderaan
  people: 1+
  difficulty: easy
  participants:
  - Mensen die het probleem kennen
  - Facilitator
---

## Introductie

De Five Whys is een manier om te ontdekken wat een probleem echt veroorzaakt. Je blijft "waarom?" vragen tot je bij de echte reden komt. [Taiichi Ohno](https://en.wikipedia.org/wiki/Taiichi_Ohno) {{ <en /> }} ontwikkelde het bij Toyota, als deel van het Toyota Production System.

Wat je eerst ziet, is meestal een symptoom. Elk "waarom?" brengt je een stap verder in de keten van oorzaak en gevolg, tot je bij een oorzaak komt die je echt kunt oplossen.

### Een voorbeeld: de auto wil niet starten

{% <stages count={5}> %}
{% <stage img="/images/five-whys-5-whys-car.webp" label="Waarom start hij niet?"> %}
De accu is leeg.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-battery.webp" label="Waarom is die leeg?"> %}
De dynamo werkt niet.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-alternator.webp" label="Waarom niet?"> %}
De dynamoriem is gebroken.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-belt.webp" label="Waarom brak die?"> %}
De riem was oud en versleten.
{% </stage> %}
{% <stage img="/images/five-whys-5-whys-maintenance.webp" label="Waarom was die versleten?"> %}
De auto werd niet onderhouden zoals aanbevolen. Dit is de grondoorzaak.
{% </stage> %}
{% </stages> %}

Je kunt vijf keer "waarom?" vragen, of vaker, tot je de echte reden vindt. Gok niet: volg de keten van oorzaak en gevolg tot de wortel. In dit voorbeeld laat het vijfde "waarom?" een proces, of een gewoonte, zien dat moet veranderen.

## Waarom?

- **Los oorzaken op, geen symptomen.** Een nieuwe accu laat de auto vandaag rijden, maar hij valt weer uit. Het onderhoud regelen voorkomt dat het opnieuw gebeurt.
- **Snel en eenvoudig.** Je hebt geen speciale hulpmiddelen of training nodig. Een team doet het in een paar minuten.
- **Dieper begrip.** Door een aantal keer "waarom?" te vragen, komen de factoren die meespelen boven, en dat verrast mensen vaak.
- **Een cultuur van verbeteren.** Door de Five Whys regelmatig te gebruiken, ontstaat de gewoonte om problemen bij de wortel aan te pakken, als deel van continu verbeteren.

{% <example img="/images/five-whys-5-whys-process.webp" alt="Twee kaarten. Links een persoon die met een rode lijn is doorgestreept. Rechts een tandwiel in een groene gestippelde cirkel, met een oranje vergrootglas"> %}
#### Kijk naar het proces, niet naar mensen

Bij de Five Whys gaat het erom een proces te vinden dat niet goed werkt, of dat helemaal niet bestaat. Soms zeggen mensen dat het probleem een gebrek aan tijd, geld of middelen is. Daar heb je vaak geen invloed op, dus vraag liever waarom het proces faalde. En stop niet bij "iemand heeft een fout gemaakt": vraag waarom het proces die fout toeliet. Zie ook [Blameless Postmortem](/practice/blameless-postmortem/) {{ <en /> }}.
{% </example> %}

## In de praktijk

{% <steps> %}
1. **Breng een team bij elkaar.** Nodig mensen uit die het probleem kennen, en iemand die de groep op koers houdt.
2. **Beschrijf het probleem.** Bekijk het probleem en schrijf het op waar iedereen het kan zien.
3. **Vraag de eerste keer "waarom?".** Waarom gebeurt het probleem? Gebruik feiten, geen gissingen.
4. **Blijf "waarom?" vragen.** Vraag bij elk antwoord opnieuw "waarom?", op basis van het laatste antwoord, nog ongeveer vier keer, tot je bij een oorzaak komt waar je iets mee kunt.
5. **Pak de grondoorzaak aan.** Spreek af wat je verandert, en controleer later of het probleem weg is.
{% </steps> %}

{% <example img="/images/five-whys-5-whys-hardware.webp" alt="Vijf witte cirkels op een rij, verbonden door oranje pijlen, met boven de laatste vier een blauw vraagteken: een boor, een bakstenen muur met een gat, een kabel, een wereldbol, en een wifisymbool met een rood kruis. Onder het wifisymbool staat een oranje roos" wide={true}> %}
#### Waarom naar de bouwmarkt?

De vragen kunnen ook de andere kant op gaan, om de echte behoefte achter een verzoek te vinden, zoals in [het voorbeeld van KatteKrab](https://www.kattekrab.net/five-whys) {{ <en /> }}. Iemand wil naar de bouwmarkt. Waarom? Om een boor te kopen. Waarom? Om een gat te maken. Waarom? Om een kabel door de muur te leiden. Waarom? Om verbinding te maken met internet. Waarom? Omdat de wifi slecht is. Het echte probleem is de wifi, en er is misschien een betere oplossing dan een boor.
{% </example> %}

### Tips

- Eén probleem kan meer dan één oorzaak hebben. Als een antwoord zich vertakt, volg dan elke tak apart.
- Vijf is een vuistregel, geen regel. Stop als je bij een oorzaak komt die je kunt oplossen, of dat nu drie keer waarom kost of zeven.
- Schrijf elk antwoord op, zodat de hele keten zichtbaar blijft.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Five Whys (5 Whys) met je team, klanten of belanghebbenden.

- [Wikipedia: Five whys](https://en.wikipedia.org/wiki/Five_whys) {{ <en /> }}
- [KatteKrab: Why go to a hardware store? The Five Whys](https://www.kattekrab.net/five-whys) {{ <en /> }}
- [Blameless Postmortem](/practice/blameless-postmortem/) {{ <en /> }}
- [Abstraction Ladder](/practice/abstraction-ladder/) {{ <en /> }}
