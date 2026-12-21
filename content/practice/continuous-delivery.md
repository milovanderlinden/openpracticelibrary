---
title: Continuous Delivery
template: practice.html
lang: en
date: '2018-09-04T06:44:12.545000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Automated testing and releasing of software.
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
    date: '2026-12-21'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/continuous-delivery-illustration.webp
  jumbotronAlt: A change moves along a line from Commit through Build, Test and Stage, each with a green tick, and ends as a package marked Release ready, next to a big orange Deploy button. Above it reads Every change is a release candidate
  participants:
  - Team members
  area: foundation-technical
  people: 1+
  time: Minutes
  perspectives:
  - ''
  difficulty: moderate
---

## Introduction

Continuous Delivery (CD) is an engineering practice in which every change could be released to production. It builds on [Continuous Integration](/practice/continuous-integration/): where integration ends with a change that is built and tested, delivery carries on. It packages the change as a release artifact, deploys that artifact to test environments, and runs the [acceptance tests](https://en.wikipedia.org/wiki/Acceptance_testing) there.

A true delivery is more than a file that happens to work. It is properly packaged as an [OCI](https://opencontainers.org/) package: the [container](/practice/containers/) images, the deployment configuration, a software bill of materials and a record of how it was built, all in one versioned package, stored in a registry and signed. Anyone who receives it can check where it came from and that nobody changed it on the way.

What comes out at the end is a release that is ready to go. Whether it goes to production, and when, is a business decision; doing it is a matter of pressing a button.

<div class="practice-example practice-example--wide">
<img src="/images/continuous-delivery-pipeline.webp" alt="A delivery pipeline of seven steps: Commit, Build, Unit tests, Publish a versioned artifact, Deploy to test, Acceptance tests, and Ready to release. A bracket over the first three reads Continuous Integration; a bracket over all seven reads Continuous Delivery. From Ready to release, a person presses a button to go to Production" loading="lazy">
<div>

#### The delivery pipeline

Every change goes through the same steps, automatically. The first steps are Continuous Integration. Continuous Delivery adds the rest: package and sign one versioned artifact, deploy it to a test environment, and run the acceptance tests against it. The same artifact goes on to production; it isn't built again. If any step fails, the change stops there and the team fixes it first.

</div>
</div>

## Why?

- **Less manual work.** Publishing the artifact and writing the release notes are automated. The change notes can be taken from the commit messages in version control.
- **Faster feedback.** Every change can reach users soon after it is made, so the team learns sooner whether it works for them.
- **A full audit trail.** For every release you can show which commit it came from, how it was built, what is inside it, who signed it, and where it was deployed. That answers auditors and helps when something goes wrong.
- **A protected supply chain.** Signed packages, checked before deployment, make it hard to slip a changed or foreign artifact into production. See [software supply chain](https://en.wikipedia.org/wiki/Software_supply_chain) security.
- **Fewer surprises for operations.** What is released has been tested the way it will run in production.
- **Small, boring releases.** Releasing often means each release is small, so there is less to go wrong and less to roll back.
- **Ready for push-button deployments.** The next step is [Continuous Deployment](/practice/continuous-deployment/), where every change that passes goes to production on its own.

<div class="practice-example practice-example--wide">
<img src="/images/continuous-delivery-vs-deployment.webp" alt="Two pipelines compared. Continuous Delivery: a change passes the pipeline, then someone presses a button to send it to production; it could go live any time, people choose when. Continuous Deployment: a change passes the pipeline and goes to production automatically; every change that passes goes live" loading="lazy">
<div>

#### Delivery or deployment?

The two terms are easy to mix up. With Continuous Delivery, every change *could* go live; a person decides when it does. With Continuous Deployment, every change that passes the pipeline *does* go live, without anyone pressing a button. Delivery comes first: a team can only deploy every change once it trusts its pipeline to catch the problems.

</div>
</div>

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/continuous-delivery-commit.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Commit</p>

Every change goes into version control.

</div>
<div class="practice-stage">
<img src="/images/continuous-delivery-test.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Build and test</p>

The pipeline builds and tests it.

</div>
<div class="practice-stage">
<img src="/images/continuous-delivery-publish.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Package and sign</p>

One signed OCI package goes to a registry.

</div>
<div class="practice-stage">
<img src="/images/continuous-delivery-release.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Release</p>

Deploy it with the press of a button.

</div>
</div>

The practice needs automation that runs on a server, such as [Jenkins](https://jenkins.io/) or [Tekton](https://tekton.dev/), or the pipelines built into your code platform.

<div class="practice-steps">

1. **Start from Continuous Integration.** Every change is merged into the main branch often, built, and checked by fast automated tests.
2. **Build once, package it properly.** Package the change as one OCI package with a unique version, add a software bill of materials and a provenance attestation, sign it, and publish it to an OCI registry. Every later step uses this same package. See [Package, sign and attest](#package-sign-and-attest) below.
3. **Verify, then deploy it the same way everywhere.** Check the signature before every deployment, and use the same automated deployment for test, acceptance and production. Only the configuration differs between environments.
4. **Test it like production.** Run the acceptance tests, and other checks you need, such as performance or security, automatically in an environment that resembles production.
5. **Make releasing a button.** Deploying to production is one automated step that anyone on the team can start, at any time, and that can be undone.
6. **Keep the pipeline green.** When a step fails, fixing it comes before new work. A broken pipeline means nothing can be released.

</div>

### Package, sign and attest

<div class="practice-example practice-example--wide">
<img src="/images/continuous-delivery-package.webp" alt="Left: one orange package, labelled registry.example.com/team/my-app:1.4.2, holding container images, deployment config, an SBOM and a provenance attestation, with a green seal reading Signed, cosign. Right: a full audit trail from Commit (who changed what), Build (in the pipeline, from that commit), Package (SBOM and provenance added), Sign (signature in a transparency log), Verify (signature checked before deploy) to Deploy (which version, where, when)" loading="lazy">
<div>

#### What makes a delivery trustworthy

- **One OCI package.** Everything needed to run the release travels together as one [OCI artifact](https://opencontainers.org/) in a registry, addressed by a digest that never changes.
- **A software bill of materials (SBOM).** A list of every component and version inside, so you can tell straight away whether a newly found vulnerability affects you. See [SBOM](https://www.cisa.gov/sbom) at CISA.
- **A provenance attestation.** A signed statement of how, where and from which source the package was built, for example [SLSA provenance](https://slsa.dev/spec/v1.0/provenance) in the [in-toto](https://in-toto.io/) format.
- **A signature.** The package is signed, for example with [Sigstore cosign](https://docs.sigstore.dev/cosign/signing/overview/), and the signature is recorded in a [transparency log](https://docs.sigstore.dev/logging/overview/). The deployment refuses a package whose signature doesn't check out.

</div>
</div>

[Zarf](https://zarf.dev/) is an open-source tool that does all of this for applications on [Kubernetes](https://kubernetes.io/). It bundles the images, charts and manifests into one package, builds an [SBOM into every package](https://docs.zarf.dev/ref/sboms/), signs it, and [publishes it to an OCI registry](https://docs.zarf.dev/tutorials/6-publish-and-deploy/). Because the package holds everything it needs, the same package can also be carried into a disconnected, [air-gapped](https://en.wikipedia.org/wiki/Air_gap_(networking)) environment.

```bash
# Build the package, sign it and publish it to an OCI registry
zarf package create . --signing-key cosign.key -o oci://registry.example.com/team

# Check the signature and checksums
zarf package verify oci://registry.example.com/team/my-app:1.4.2 --key cosign.pub

# Deploy it, refusing it if the signature doesn't match
zarf package deploy oci://registry.example.com/team/my-app:1.4.2 --key cosign.pub --verify=always
```

### Good habits

- **Small changes, often.** The smaller the change, the easier it is to test, review and roll back.
- **Separate deploying from releasing.** With [feature toggles](/practice/feature-toggles/) or [dark launches](/practice/dark-launches/), code can be in production before users see it.
- **Release with care.** [Blue Green Deployments](/practice/blue-green-deployments/) and [Canary Releases](/practice/canary-release/) make releasing safer.
- **Everything in version control.** Keep the pipeline, the infrastructure and the configuration in version control too, as described in [Everything as Code](/practice/everything-as-code/).

## Links we love

Check out these great links which can help you dive a little deeper into running the Continuous Delivery practice with your team, customers or stakeholders.

- [CI/CD Open Practice Podcast Episode](https://anchor.fm/openpracticelibrary/episodes/CICD-w-Tyler-Auerbeck-ejr13l)
- [Jenkins](https://jenkins.io/)
- [Tekton](https://tekton.dev/)
- [Continuous Deployment](/practice/continuous-deployment/)
- [Wikipedia definition of Continuous delivery](https://en.wikipedia.org/wiki/Continuous_delivery)
- [continuousdelivery.com](https://continuousdelivery.com/), by Jez Humble
- [Zarf documentation](https://docs.zarf.dev/)
- [SLSA: Supply-chain Levels for Software Artifacts](https://slsa.dev/)
- [Sigstore](https://www.sigstore.dev/)
- [Verifying attestations with cosign](https://docs.sigstore.dev/cosign/verifying/attestation/)
- [Continuous Delivery](https://martinfowler.com/bliki/ContinuousDelivery.html), by Martin Fowler
