---
title: Everything-as-Code
template: practice.html
lang: en
date: '2018-08-15T09:37:16+00:00'
extra:
  subtitle: Save everything as code - configuration, infrastructure and pipelines
  authors:
  - springdo
  - makentenza
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/everything-as-code.jpeg
  people: ''
  participants: []
  area: foundation-technical
---

## What Is

Everything as Code is the practice of treating all parts of the system as code. This means, storing configuration along with Source Code in a repository such as git or svn. Storing the configuration from bottom to top (communication switches, bare metal servers, operating systems, build configurations, application properties and deployment configurations...) as code means they are tracked and can be recreated at the click of a button.


Everything as Code includes system design, also stored as code. In old world IT, infrastructure required specialised skills and physical hardware and cables to be installed. Systems were precious or were not touched / updated often as the people who created them no longer work for the company. The dawn of cloud computing and cloud native applications has meant it is cheap and easy to spin up virtual infrastructure. By storing the configuration of virtual environments as code, they can be life-cycled and recreated whenever needed.

## Why Do

<ol>
<li><strong>Traceability</strong> - storing your config in `git` implies controls are in place to track who / why a config has changed. Changes can be applied and reverted and are tracked to a single user who made the change.</li>
<li><strong>Repeatable</strong> - moving from one cloud provider to another should be simple in modern application development. Picking a deployment target should be like shopping around for the best price that week. By storing all things as code, systems can be re-created in moments in various providers.</li>
<li><strong>Tested</strong> - Infra and code can be rolled out, validated and promoted into production environments with confidence and assurance it will behave as expected.</li>
<li><strong>Phoenix server</strong> - No more fear of a servers' configuration drifting. If a server needs to be patched or randomly dies, it's OK. Just create it again from the stored configuration.</li>
<li><strong>Shared understanding</strong> - When a cross-functional team is using 'Everything as Code' to describe all the parts of the Product they are developing together, they contribute to increase the shared understanding between Developers and Operations, they speak same language to describe the state of this Product and they use the same frameworks to accomplish their goals.</li>
</ol>

## How To

* [Martin Fowler](https://martinfowler.com/bliki/InfrastructureAsCode.html) on Infra as Code.
* [Terraform](https://www.terraform.io/) is an infrastructure as code platform that can provision to AWS, Azure, Google Cloud, other clouds, or an on-premises datacenter. This infrastructure could include servers, databases, load balancers, caches, firewall settings, SSL certificates, queues, monitoring, subnet configurations, routing rules, and much more.
* [Ansible](https://www.ansible.com/) is an infrastructure automation tool created by Red Hat, the huge enterprise open source technology provider.

## Media

![](/images/everything%20as%20code.jpeg)

## Links we love

Check out these great links which can help you dive a little deeper into running the Everything-as-Code practice with your team, customers or stakeholders.

- [Martin Fowler](https://martinfowler.com/bliki/InfrastructureAsCode.html)
- [Ansible](https://www.ansible.com/)
- [EaC on Hackernoon by Terence Wong](https://hackernoon.com/everything-as-code-eac-what-is-it-and-why-is-it-important)