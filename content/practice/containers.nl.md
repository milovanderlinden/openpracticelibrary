---
title: Container
template: practice.html
lang: nl
date: '2018-09-04T06:19:38.381000+00:00'
updated: '2026-12-25'
extra:
  # the `updated` date of the English page this translation follows (scripts/check-translations.py)
  translated_from: '2026-12-21'
  subtitle: Een softwarepakket dat alles bevat wat de software nodig heeft om te draaien.
  authors:
  - jamesallenred
  - zenigata
  - milovanderlinden
  contributors:
  - author: jamesallenred
    date: '2018-09-04'
  - author: zenigata
    date: '2018-09-04'
  - author: milovanderlinden
    date: '2026-12-25'
  tags: []
  mobiusTag: foundation
  icon: /images/containers-illustration.webp
  jumbotronAlt: Drie containers in oranje, blauw en groen, met de labels App A, App B en App C, elk met hun eigen bibliotheken. Ze staan naast elkaar op één balk met het label Linux kernel, boven op een server
  difficulty: moderate
  participants:
  - Ontwikkelaars
  - Beheer
  - Infrastructuur
  area: foundation-technical
  people: '1'
  time: Doorlopend
---
## Introductie

Een container is een manier om een applicatie of dienst te verpakken met alles wat die nodig heeft om te draaien, en niets meer. Het pakket bevat alleen de bestanden en bibliotheken die de applicatie nodig heeft; de onderliggende onderdelen, zoals de kernel, deelt het met de host. Dat pakket van bestanden en bibliotheken heet een *container-image*. Een draaiende instantie van een image is een *container*.

Technisch gezien is een Linux-container een afgeschermd proces, of een groep processen, geïsoleerd op een [virtuele machine (VM)](https://en.wikipedia.org/wiki/Virtual_machine) {{ <en /> }} of een [bare-metal server](https://en.wikipedia.org/wiki/Bare-metal_server) {{ <en /> }}. De processen worden geïsoleerd met de beproefde mechanismen van Linux namespaces, cgroups en SELinux-contexten.

{% <example img="/images/containers-analogy.webp" alt="Twee scènes naast elkaar. Ervoor: een gemengde lading vaten, kisten, zakken en koffers, stuk voor stuk geladen en gelost. Erna: zes identieke zeecontainers in verschillende kleuren, netjes gestapeld: elke inhoud, overal dezelfde behandeling" wide={true}> %}
#### Net als een zeecontainer

Vóór de zeecontainer was elke lading anders: vaten, kisten en zakken werden stuk voor stuk geladen en gelost, en elke haven deed dat op haar eigen manier. De standaardcontainer veranderde dat. Wat erin zit, maakt voor het schip, de kraan of de vrachtwagen niet meer uit. Softwarecontainers doen hetzelfde voor applicaties: welke taal of welk framework er ook in zit, elke container wordt op dezelfde manier gebouwd, verscheept en gedraaid.
{% </example> %}

## Waarom?

- **Dichtheid.** Containers maken beter gebruik van infrastructuur: veel containers kunnen op één VM of bare-metal server draaien.
- **Overdraagbaarheid.** Een onveranderlijke container-image draait in elke omgeving met de benodigde container-engine: een laptop, een datacenter of een publieke cloud. Dat maakt een hybride cloudstrategie mogelijk.
- **Snelheid.** Een container start heel snel, meestal in minder dan een seconde, vergeleken met minuten of langer voor het opstarten van een traditioneel systeem.
- **Een basis voor DevSecOps.** Ontwikkelaars bouwen alleen de code die specifiek is voor hun applicatie of dienst. Het beveiligingsteam scant de image om te zorgen dat ze aan de eisen voldoet. Het beheerteam draait haar, en hoeft alleen te weten hoe je containers draait, niet hoe elke applicatie werkt.

{% <example img="/images/containers-vm-comparison.webp" alt="Virtuele machines vergeleken met containers. Links drie virtuele machines op een hypervisor en hardware; elke VM bevat een app, de bijbehorende bibliotheken, en een gastbesturingssysteem met een eigen kernel. Rechts vijf containers op een container-engine, een hostbesturingssysteem met de Linux-kernel, en hardware; elke container bevat alleen een app en de bijbehorende bibliotheken" wide={true}> %}
#### Virtuele machines en containers

Elke virtuele machine draait een volledig besturingssysteem, met een eigen kernel, boven op een hypervisor. Containers laten dat weg: ze delen de kernel van de host, en bevatten alleen de applicatie en haar bibliotheken. Daarom kan dezelfde hardware meer containers dan VM's draaien, en daarom starten containers zo snel.
{% </example> %}

## In de praktijk

{% <stages> %}
{% <stage img="/images/containers-build.webp" label="1 · Bouwen"> %}
Beschrijf de image in een Containerfile, en bouw haar.
{% </stage> %}
{% <stage img="/images/containers-scan.webp" label="2 · Scannen"> %}
Controleer de image op kwetsbaarheden en compliance.
{% </stage> %}
{% <stage img="/images/containers-store.webp" label="3 · Opslaan"> %}
Push haar naar een container-registry.
{% </stage> %}
{% <stage img="/images/containers-run.webp" label="4 · Draaien"> %}
Draai overal dezelfde image.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Beschrijf de image.** Schrijf een `Containerfile` (ook bekend als `Dockerfile`): begin bij een vertrouwde basisimage, voeg je applicatie toe en wat die nodig heeft, en geef aan hoe ze start.
2. **Bouw haar.** Een container-engine zoals Podman of Docker maakt van het bestand een image. Geef elke build een versietag.
3. **Scan haar.** Controleer de image op bekende kwetsbaarheden en op compliance, het liefst automatisch, in je [continuous integration](/nl/practice/continuous-integration/)-pipeline.
4. **Sla haar op.** Push de image naar een container-registry, zodat elke omgeving precies dezelfde image kan ophalen.
5. **Draai haar.** Draai de image lokaal, of op een containerplatform zoals Kubernetes of OpenShift. De image verandert niet tussen test en productie; alleen de configuratie verandert.
{% </steps> %}

### Een voorbeeld

Een kleine `Containerfile` voor een Python-webapplicatie:

```dockerfile
FROM registry.access.redhat.com/ubi9/python-311
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
EXPOSE 8080
CMD ["python", "app.py"]
```

Bouw, draai en push haar met Podman:

```bash
podman build -t registry.example.com/team/my-app:1.0 .
podman run -p 8080:8080 registry.example.com/team/my-app:1.0
podman push registry.example.com/team/my-app:1.0
```

### Goede gewoontes

- **Eén taak per container.** Draai één applicatie of dienst in elke container, en verbind containers met elkaar, in plaats van alles in één container te stoppen.
- **Houd images klein.** Minder bestanden betekent snellere builds en downloads, en minder dingen die kwetsbaar kunnen zijn.
- **Bouw opnieuw, patch niet.** Images zijn onveranderlijk. Om iets te veranderen, pas je de `Containerfile` aan, bouw je een nieuwe image, en vervang je de draaiende containers.
- **Houd data en geheimen buiten de image.** Bewaar data in volumes of externe diensten, en geef configuratie en geheimen mee als de container start.

### Verwante praktijken

[Continuous Integration](/nl/practice/continuous-integration/), [Continuous Delivery](/nl/practice/continuous-delivery/), [Everything as Code](/nl/practice/everything-as-code/), [GitOps](/practice/gitops/) {{ <en /> }}, [Autoscaling](/practice/autoscaling/) {{ <en /> }} en [Blue Green Deployments](/nl/practice/blue-green-deployments/) bouwen allemaal op containers.

## Links die we aanraden

Met deze links duik je dieper in het toepassen van Containers met je team, klanten of belanghebbenden.

- [Virtuele machines op Wikipedia](https://en.wikipedia.org/wiki/Virtual_machine) {{ <en /> }}
- [Bare-metal servers op Wikipedia](https://en.wikipedia.org/wiki/Bare-metal_server) {{ <en /> }}
- [Understanding Linux containers](https://www.redhat.com/en/topics/containers) {{ <en /> }}
