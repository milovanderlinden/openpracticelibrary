---
title: Everything-as-Code
template: practice.html
lang: en
date: '2018-08-15T09:37:16+00:00'
updated: '2026-12-22'
extra:
  subtitle: Save everything as code - configuration, infrastructure and pipelines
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
    date: '2026-12-22'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/everything-as-code-illustration.webp
  jumbotronAlt: A drawn code file with three arrows coming out of it, to a cloud, a server rack and a gear
  participants: []
  area: foundation-technical
---

## Introduction

Everything as Code is the practice of treating every part of a system as code. You store the configuration in a version control system such as git, next to the source code of the application.

<div class="practice-example practice-example--wide">
<img src="/images/everything-as-code-stack.webp" alt="Six coloured layers stacked on top of each other: network switches, servers, an operating system, build tools, application settings shown as toggles, and deployment shown with a rocket. Each layer is linked by a dashed line to its own code file, and all files are on one timeline of commits" loading="lazy">
<div>

#### From the bottom to the top

Store the configuration of every layer as code: network switches, bare metal servers, operating systems, build configuration, application properties and deployment configuration. Then every layer is tracked, and you can recreate it at the click of a button.

The design of the system is stored as code too.

</div>
</div>

In the old world of IT, infrastructure needed specialist skills, physical hardware and cables. Systems were precious and rarely touched or updated, often because the people who built them had left the company. Cloud computing and cloud native applications made virtual infrastructure cheap and easy to create. If you store the configuration of those environments as code, you can manage their whole life cycle and recreate them whenever you need to.

## Why?

<div class="practice-stages practice-stages--five">
<div class="practice-stage">
<img src="/images/everything-as-code-trace.webp" alt="" loading="lazy">
<p class="practice-stage__label">Traceable</p>

Git records who changed what, and why. Every change can be applied and reverted.

</div>
<div class="practice-stage">
<img src="/images/everything-as-code-repeat.webp" alt="" loading="lazy">
<p class="practice-stage__label">Repeatable</p>

The same code creates the same system, with any provider.

</div>
<div class="practice-stage">
<img src="/images/everything-as-code-tested.webp" alt="" loading="lazy">
<p class="practice-stage__label">Tested</p>

Infrastructure and code are validated before they reach production.

</div>
<div class="practice-stage">
<img src="/images/everything-as-code-phoenix-step.webp" alt="" loading="lazy">
<p class="practice-stage__label">Phoenix servers</p>

A broken server is simply created again.

</div>
<div class="practice-stage">
<img src="/images/everything-as-code-shared.webp" alt="" loading="lazy">
<p class="practice-stage__label">Shared understanding</p>

Developers and operations describe the product in the same language.

</div>
</div>

- **Traceability.** With your configuration in git, you know who changed it and why. Changes can be applied and reverted, and each change is traced to the person who made it.
- **Repeatability.** Moving from one cloud provider to another should be simple. Choosing where to deploy should be like shopping around for the best price that week. With everything stored as code, you can recreate a system in moments, with different providers.
- **Testing.** Infrastructure and code can be rolled out, validated and promoted to production with confidence that they will behave as expected.
- **Phoenix servers.** No more fear that a server's configuration drifts away. If a server needs a patch or dies, that's fine: create it again from the stored configuration.
- **Shared understanding.** When a cross-functional team uses Everything as Code to describe all parts of its product, developers and operations speak the same language about the state of the product and use the same tools to reach their goals.

<div class="practice-example">
<img src="/images/everything-as-code-phoenix.webp" alt="A grey server rack with a red cross, a dashed line to a code file, and an arrow from the code file to a new blue server rack with a green tick" loading="lazy">
<div>

#### The phoenix server

A server that is built by hand and changed by hand slowly becomes unique: nobody knows exactly how it was set up. Martin Fowler calls this a snowflake server. A [phoenix server](https://martinfowler.com/bliki/PhoenixServer.html) is the opposite: it is regularly destroyed and created again, from scratch, from the code. If one dies, nothing is lost.

</div>
</div>

## In practice

<div class="practice-steps">

1. **Start with one repository.** Put the configuration in version control next to the application, or in a repository of its own.
2. **Describe the infrastructure.** Use a tool for infrastructure as code, such as [Terraform](https://developer.hashicorp.com/terraform) or its open source fork [OpenTofu](https://opentofu.org/), to create servers, databases, load balancers, firewall rules, certificates, queues, monitoring and network settings on any cloud or in your own data centre.
3. **Describe the configuration.** Use a tool such as [Ansible](https://docs.ansible.com/) to install and configure the operating system and the applications.
4. **Put the pipeline in code too.** Store the build and deployment pipelines as code, so they are versioned and reviewed like everything else.
5. **Review changes like code.** Every change goes through a pull request, a review and automatic tests.
6. **Stop changing things by hand.** Every change goes through the code. Approaches such as [GitOps](/practice/gitops/) apply the state in git to the running system automatically.

</div>

<div class="practice-example">
<img src="/images/everything-as-code-repeatable.webp" alt="A code file with four arrows: to three clouds in different colours, each with a server inside, and to an office building" loading="lazy">
<div>

#### One code base, any place

Because the whole environment is described in code, you can create the same environment again with another cloud provider or in your own data centre, for example to test, to recover from a disaster, or to move.

</div>
</div>

The same idea applies to documentation: see [Docs As Code](/practice/docs-as-code/). It works well with [Continuous Integration](/practice/continuous-integration/) and [Continuous Deployment](/practice/continuous-deployment/).

## Links we love

Check out these great links which can help you dive a little deeper into running the Everything-as-Code practice with your team, customers or stakeholders.

- [Martin Fowler: Infrastructure As Code](https://martinfowler.com/bliki/InfrastructureAsCode.html)
- [Martin Fowler: Phoenix Server](https://martinfowler.com/bliki/PhoenixServer.html)
- [Terraform](https://developer.hashicorp.com/terraform)
- [OpenTofu](https://opentofu.org/)
- [Ansible documentation](https://docs.ansible.com/)
- [Terence Wong: Everything as Code (EaC), what is it and why is it important?](https://hackernoon.com/everything-as-code-eac-what-is-it-and-why-is-it-important)
- [GitOps](/practice/gitops/)
- [Docs As Code](/practice/docs-as-code/)
