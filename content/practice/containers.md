---
title: Container
template: practice.html
lang: en
date: '2018-09-04T06:19:38.381000+00:00'
extra:
  subtitle: 'A software package that contains everything the software needs to run. '
  authors:
  - jamesallenred
  - zenigata
  tags: []
  mobiusTag: foundation
  icon: /images/containers-png.webp
  difficulty: moderate
  participants:
  - Developers
  - Operations
  - Infrastructure
  area: foundation-technical
  people: '1'
  time: Ongoing
---

## What Is

A technical description of a Linux container is a sandboxed process or processes isolated on a [VM](https://en.wikipedia.org/wiki/Virtual_machine) or [bare-metal server](https://en.wikipedia.org/wiki/Bare-metal_server).

These processes are isolated using the tried and tested mechanisms of Linux Namespacing, CGroups, and SELinux contexts. A good way of imagining a container is a way of packaging up applications or services. The container will only contain the files and libraries required for that application or service and will share the underlying components such as the kernel. The package of files and libraries is known as a container image.

## Why Do

* **Density** – Containers allow greater utilisation of infrastructure with multiple containers able to run on singular VMs or bare-metal servers.
* **Portability** – The immutable container image can run in any environment that has the required container engine. This enables a hybrid cloud strategy.
* **Speed** – A container image starts up very quickly, in most cases less than a second, as opposed to multiple minutes if not longer for a traditional system to boot up.
* **DevSecOps Enabler** – Building an immutable container image allows for developers to develop only the application/service specific code while having the security team scan the image to ensure its compliance. Then the container image can be run by the operations team who will only require knowledge on running containers rather than application specific knowledge, thus enabling DevSecOps practices.

## How To

* [Understanding Linux containers](https://www.redhat.com/en/topics/containers) by Red Hat.

## Media

![](/images/containers.webp)

## Links we love

Check out these great links which can help you dive a little deeper into running the Container practice with your team, customers or stakeholders.

- [Wikipedia entry for Virtual Machines](https://en.wikipedia.org/wiki/Virtual_machine)
- [Wikipedia entry for Bare Metal Server](https://en.wikipedia.org/wiki/Bare-metal_server)
- [Understanding Linux containers](https://www.redhat.com/en/topics/containers)
