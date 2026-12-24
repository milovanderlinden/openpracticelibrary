---
title: Continuous Delivery
template: practice.html
lang: nl
date: '2018-09-04T06:44:12.545000+00:00'
updated: '2026-12-24'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Software automatisch testen en releasen.
  authors:
  - syvanen
  - zenigata
  - rmarting
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2018-09-04'
  - author: zenigata
    date: '2018-09-04'
  - author: rmarting
    date: '2018-09-04'
  - author: milovanderlinden
    date: '2026-12-24'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/continuous-delivery-illustration.webp
  jumbotronAlt: Een commitlijn leidt naar een tandwiel voor de build, een kolf voor de tests en een oranje pakket, elk met een groen vinkje, en verder naar een grote oranje releaseknop
  participants:
  - Teamleden
  area: foundation-technical
  people: 1+
  time: Minuten
  perspectives:
  - ''
  difficulty: moderate
---

## Introductie

Continuous Delivery (CD) is een engineeringpraktijk waarin elke wijziging naar productie zou kunnen. Het bouwt voort op [Continuous Integration](/practice/continuous-integration/) {{ <en /> }}: waar integratie eindigt met een wijziging die gebouwd en getest is, gaat delivery verder. Het verpakt de wijziging als release-artefact, zet dat artefact uit in testomgevingen, en voert daar de [acceptatietests](https://en.wikipedia.org/wiki/Acceptance_testing) {{ <en /> }} uit.

Een echte delivery is meer dan een bestand dat toevallig werkt. Het is netjes verpakt als [OCI](https://opencontainers.org/) {{ <en /> }}-pakket: de [container](/practice/containers/) {{ <en /> }}-images, de deploymentconfiguratie, een software bill of materials en een verslag van hoe het gebouwd is, allemaal in één pakket met een versie, opgeslagen in een registry en ondertekend. Iedereen die het ontvangt, kan controleren waar het vandaan komt en dat niemand het onderweg veranderd heeft.

Wat er aan het eind uitkomt, is een release die klaar is om te gaan. Of die naar productie gaat, en wanneer, is een zakelijke beslissing; het doen is een kwestie van op een knop drukken.

{% <example img="/images/continuous-delivery-pipeline.webp" alt="Een pipeline van zeven kaarten in twee rijen. In blauw: een commitlijn, een tandwiel voor de build en een kolf voor de unittests. In oranje: een ondertekend pakket, een testserver en een klembord met vinkjes voor de acceptatietests. In groen: een releaseknop, die iemand indrukt om de wijziging naar een productieserver te sturen" wide={true}> %}
#### De delivery-pipeline

Elke wijziging doorloopt automatisch dezelfde stappen:

1. Commit de wijziging naar de main branch.
2. Bouw haar.
3. Voer de unittests uit.
4. Verpak en onderteken één artefact met een versie.
5. Zet het uit in een testomgeving.
6. Voer de acceptatietests erop uit.
7. Het is klaar voor release: iemand drukt op de knop.

De blauwe stappen zijn Continuous Integration; Continuous Delivery voegt de oranje toe. Hetzelfde artefact gaat door naar productie; het wordt niet opnieuw gebouwd. Als een stap mislukt, stopt de wijziging daar en lost het team dat eerst op.
{% </example> %}

## Waarom?

- **Minder handwerk.** Het publiceren van het artefact en het schrijven van de releasenotes zijn geautomatiseerd. De wijzigingsnotities kunnen uit de commitberichten in versiebeheer komen.
- **Snellere feedback.** Elke wijziging kan kort nadat ze gemaakt is bij gebruikers komen, zodat het team eerder leert of ze voor hen werkt.
- **Een volledig audittrail.** Voor elke release kun je laten zien uit welke commit ze komt, hoe ze gebouwd is, wat erin zit, wie haar ondertekend heeft en waar ze is uitgerold. Dat beantwoordt de vragen van auditors en helpt als er iets misgaat.
- **Een beschermde supply chain.** Ondertekende pakketten, die vóór de deployment gecontroleerd worden, maken het moeilijk om een gewijzigd of vreemd artefact in productie te krijgen. Zie de beveiliging van de [software supply chain](https://en.wikipedia.org/wiki/Software_supply_chain) {{ <en /> }}.
- **Minder verrassingen voor beheer.** Wat er gereleased wordt, is getest zoals het in productie zal draaien.
- **Kleine, saaie releases.** Vaak releasen betekent dat elke release klein is, dus er kan minder misgaan en er hoeft minder teruggedraaid te worden.
- **Klaar voor deployments met één druk op de knop.** De volgende stap is [Continuous Deployment](/practice/continuous-deployment/) {{ <en /> }}, waarbij elke wijziging die slaagt vanzelf naar productie gaat.

{% <example img="/images/continuous-delivery-vs-deployment.webp" alt="Twee pipelines. Boven: een commit gaat door de pipeline, daarna drukt iemand op een knop om hem naar productie te sturen. Onder: een commit gaat door de pipeline, en een groen tandwiel stuurt hem automatisch naar productie" wide={true}> %}
#### Delivery of deployment?

De twee termen haal je makkelijk door elkaar. Bij Continuous Delivery *zou* elke wijziging live kunnen gaan; een mens beslist wanneer dat gebeurt. Bij Continuous Deployment *gaat* elke wijziging die door de pipeline komt live, zonder dat iemand op een knop drukt. Delivery komt eerst: een team kan pas elke wijziging uitrollen als het erop vertrouwt dat de pipeline de problemen opvangt.
{% </example> %}

## In de praktijk

{% <stages> %}
{% <stage img="/images/continuous-delivery-commit.webp" label="1 · Commit"> %}
Elke wijziging gaat in versiebeheer.
{% </stage> %}
{% <stage img="/images/continuous-delivery-test.webp" label="2 · Bouwen en testen"> %}
De pipeline bouwt en test haar.
{% </stage> %}
{% <stage img="/images/continuous-delivery-publish.webp" label="3 · Verpakken en ondertekenen"> %}
Eén ondertekend OCI-pakket gaat naar een registry.
{% </stage> %}
{% <stage img="/images/continuous-delivery-release.webp" label="4 · Release"> %}
Rol het uit met één druk op de knop.
{% </stage> %}
{% </stages> %}

De praktijk vraagt om automatisering die op een server draait, zoals [Jenkins](https://jenkins.io/) {{ <en /> }} of [Tekton](https://tekton.dev/) {{ <en /> }}, of de pipelines die in je codeplatform zitten.

{% <steps> %}
1. **Begin bij Continuous Integration.** Elke wijziging wordt vaak in de main branch samengevoegd, gebouwd en gecontroleerd door snelle geautomatiseerde tests.
2. **Bouw één keer, en verpak het netjes.** Verpak de wijziging als één OCI-pakket met een unieke versie, voeg een software bill of materials en een provenance-attestatie toe, onderteken het en publiceer het in een OCI-registry. Elke latere stap gebruikt ditzelfde pakket. Zie [Verpakken, ondertekenen en attesteren](#verpakken-ondertekenen-en-attesteren) hieronder.
3. **Controleer, en rol het overal op dezelfde manier uit.** Controleer de handtekening vóór elke deployment, en gebruik dezelfde geautomatiseerde deployment voor test, acceptatie en productie. Alleen de configuratie verschilt per omgeving.
4. **Test het zoals productie.** Voer de acceptatietests, en andere controles die je nodig hebt, zoals performance of beveiliging, automatisch uit in een omgeving die op productie lijkt.
5. **Maak van releasen een knop.** Uitrollen naar productie is één geautomatiseerde stap die iedereen in het team op elk moment kan starten, en die ongedaan gemaakt kan worden.
6. **Houd de pipeline groen.** Als een stap mislukt, gaat het oplossen daarvan vóór nieuw werk. Een kapotte pipeline betekent dat er niets gereleased kan worden.
{% </steps> %}

### Verpakken, ondertekenen en attesteren

{% <example img="/images/continuous-delivery-package.webp" alt="Links: één oranje pakket met een groen zegel, met daarin container-images, een deploymentdocument, een stuklijst met vinkjes, en tandwielen voor de herkomst. Rechts: een tijdlijn van zes stappen: commit, build, verpakken, ondertekenen, controleren en uitrollen" wide={true}> %}
#### Wat een delivery betrouwbaar maakt

- **Eén OCI-pakket.** Alles wat nodig is om de release te draaien, reist samen als één [OCI-artefact](https://opencontainers.org/) {{ <en /> }} in een registry, aangeduid met een digest die nooit verandert.
- **Een software bill of materials (SBOM).** Een lijst van elk onderdeel en elke versie erin, zodat je meteen kunt zien of een nieuw gevonden kwetsbaarheid jou raakt. Zie [SBOM](https://www.cisa.gov/sbom) {{ <en /> }} bij CISA.
- **Een provenance-attestatie.** Een ondertekende verklaring van hoe, waar en uit welke bron het pakket gebouwd is, bijvoorbeeld [SLSA provenance](https://slsa.dev/spec/v1.0/provenance) {{ <en /> }} in het [in-toto](https://in-toto.io/) {{ <en /> }}-formaat.
- **Een handtekening.** Het pakket wordt ondertekend, bijvoorbeeld met [Sigstore cosign](https://docs.sigstore.dev/cosign/signing/overview/) {{ <en /> }}, en de handtekening wordt vastgelegd in een [transparency log](https://docs.sigstore.dev/logging/overview/) {{ <en /> }}. De deployment weigert een pakket waarvan de handtekening niet klopt.

Samen geven ze een volledig audittrail, zoals rechts in de tekening: wie wat gecommit heeft, hoe het gebouwd is, wat er in het pakket ging, wie het ondertekend heeft, dat de handtekening gecontroleerd is, en welke versie waar en wanneer is uitgerold.
{% </example> %}

[Zarf](https://zarf.dev/) {{ <en /> }} is een open-sourcetool die dit allemaal doet voor applicaties op [Kubernetes](https://kubernetes.io/) {{ <en /> }}. Het bundelt de images, charts en manifests in één pakket, bouwt een [SBOM in elk pakket](https://docs.zarf.dev/ref/sboms/) {{ <en /> }}, ondertekent het en [publiceert het in een OCI-registry](https://docs.zarf.dev/tutorials/6-publish-and-deploy/) {{ <en /> }}. Omdat het pakket alles bevat wat het nodig heeft, kan hetzelfde pakket ook meegenomen worden naar een afgesloten, [air-gapped](https://en.wikipedia.org/wiki/Air_gap_(networking)) {{ <en /> }} omgeving.

```bash
# Bouw het pakket, onderteken het en publiceer het in een OCI-registry
zarf package create . --signing-key cosign.key -o oci://registry.example.com/team

# Controleer de handtekening en de checksums
zarf package verify oci://registry.example.com/team/my-app:1.4.2 --key cosign.pub

# Rol het uit, en weiger het als de handtekening niet klopt
zarf package deploy oci://registry.example.com/team/my-app:1.4.2 --key cosign.pub --verify=always
```

### Goede gewoontes

- **Kleine wijzigingen, vaak.** Hoe kleiner de wijziging, hoe makkelijker ze te testen, te reviewen en terug te draaien is.
- **Scheid uitrollen van releasen.** Met [feature toggles](/nl/practice/feature-toggles/) of [dark launches](/nl/practice/dark-launches/) kan code in productie staan voordat gebruikers haar zien.
- **Release met zorg.** [Blue Green Deployments](/nl/practice/blue-green-deployments/) en [Canary Releases](/nl/practice/canary-release/) maken releasen veiliger.
- **Alles in versiebeheer.** Bewaar ook de pipeline, de infrastructuur en de configuratie in versiebeheer, zoals beschreven in [Everything as Code](/practice/everything-as-code/) {{ <en /> }}.

## Media

{{ <podcast url="https://anchor.fm/openpracticelibrary/episodes/CICD-w-Tyler-Auerbeck-ejr13l" title="CI/CD with Tyler Auerbeck" show="Open Practice Podcast" lang="nl" /> }}

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Continuous Delivery met je team, klanten of belanghebbenden.

- [Jenkins](https://jenkins.io/) {{ <en /> }}
- [Tekton](https://tekton.dev/) {{ <en /> }}
- [Continuous Deployment](/practice/continuous-deployment/) {{ <en /> }}
- [Continuous delivery op Wikipedia](https://en.wikipedia.org/wiki/Continuous_delivery) {{ <en /> }}
- [continuousdelivery.com](https://continuousdelivery.com/) {{ <en /> }}, van Jez Humble
- [Documentatie van Zarf](https://docs.zarf.dev/) {{ <en /> }}
- [SLSA: Supply-chain Levels for Software Artifacts](https://slsa.dev/) {{ <en /> }}
- [Sigstore](https://www.sigstore.dev/) {{ <en /> }}
- [Verifying attestations with cosign](https://docs.sigstore.dev/cosign/verifying/attestation/) {{ <en /> }}
- [Continuous Delivery](https://martinfowler.com/bliki/ContinuousDelivery.html) {{ <en /> }}, van Martin Fowler
