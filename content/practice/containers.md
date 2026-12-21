---
title: Container
template: practice.html
lang: en
date: '2018-09-04T06:19:38.381000+00:00'
updated: '2026-12-21'
extra:
  subtitle: A software package that contains everything the software needs to run.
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
    date: '2026-12-21'
  tags: []
  mobiusTag: foundation
  icon: /images/containers-illustration.webp
  jumbotronAlt: Three containers in orange, blue and green, labelled App A, App B and App C, each holding its own libraries. They stand side by side on one bar labelled Linux kernel, on top of a server
  difficulty: moderate
  participants:
  - Developers
  - Operations
  - Infrastructure
  area: foundation-technical
  people: '1'
  time: Ongoing
---

## Introduction

A container is a way of packaging an application or service with everything it needs to run, and nothing more. The package contains only the files and libraries the application needs; it shares the underlying components, such as the kernel, with the host. That package of files and libraries is called a *container image*. A running instance of an image is a *container*.

Technically, a Linux container is a sandboxed process, or group of processes, isolated on a [virtual machine (VM)](https://en.wikipedia.org/wiki/Virtual_machine) or a [bare-metal server](https://en.wikipedia.org/wiki/Bare-metal_server). The processes are isolated with the tried and tested mechanisms of Linux namespaces, cgroups and SELinux contexts.

<div class="practice-example practice-example--wide">
<img src="/images/containers-analogy.webp" alt="Two scenes side by side. Before: a mixed load of barrels, crates, sacks and cases, loaded and unloaded piece by piece. After: six identical shipping containers in different colours, stacked neatly: any content, the same handling everywhere" loading="lazy">
<div>

#### Like a shipping container

Before the shipping container, every load was different: barrels, crates and sacks were loaded and unloaded piece by piece, and every port handled them its own way. The standard container changed that. What's inside no longer matters to the ship, the crane or the truck. Software containers do the same for applications: whatever the language or framework inside, every container is built, shipped and run the same way.

</div>
</div>

## Why?

- **Density.** Containers make better use of infrastructure: many containers can run on a single VM or bare-metal server.
- **Portability.** An immutable container image runs in any environment that has the required container engine: a laptop, a data centre or a public cloud. This enables a hybrid cloud strategy.
- **Speed.** A container starts very quickly, in most cases in less than a second, compared to minutes or longer for a traditional system to boot.
- **An enabler for DevSecOps.** Developers only build the code that is specific to their application or service. The security team scans the image to ensure it is compliant. The operations team runs it, and only needs to know how to run containers, not how each application works.

<div class="practice-example practice-example--wide">
<img src="/images/containers-vm-comparison.webp" alt="Virtual machines compared to containers. On the left, three virtual machines on a hypervisor and hardware; each VM holds an app, its libraries, and a guest operating system with its own kernel. On the right, five containers on a container engine, a host operating system with the Linux kernel, and hardware; each container holds only an app and its libraries" loading="lazy">
<div>

#### Virtual machines and containers

Each virtual machine runs a complete operating system, with its own kernel, on top of a hypervisor. Containers leave that out: they share the kernel of the host, and only contain the application and its libraries. That is why the same hardware can run more containers than VMs, and why containers start so fast.

</div>
</div>

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/containers-build.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Build</p>

Describe the image in a Containerfile, and build it.

</div>
<div class="practice-stage">
<img src="/images/containers-scan.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Scan</p>

Check the image for vulnerabilities and compliance.

</div>
<div class="practice-stage">
<img src="/images/containers-store.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Store</p>

Push it to a container registry.

</div>
<div class="practice-stage">
<img src="/images/containers-run.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Run</p>

Run the same image anywhere.

</div>
</div>

<div class="practice-steps">

1. **Describe the image.** Write a `Containerfile` (also known as a `Dockerfile`): start from a trusted base image, add your application and what it needs, and say how to start it.
2. **Build it.** A container engine such as Podman or Docker turns the file into an image. Give every build a version tag.
3. **Scan it.** Check the image for known vulnerabilities and for compliance, preferably automatically, in your [continuous integration](/practice/continuous-integration/) pipeline.
4. **Store it.** Push the image to a container registry, so every environment can pull the exact same image.
5. **Run it.** Run the image locally, or on a container platform such as Kubernetes or OpenShift. The image doesn't change between test and production; only the configuration does.

</div>

### An example

A small `Containerfile` for a Python web application:

```dockerfile
FROM registry.access.redhat.com/ubi9/python-311
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
EXPOSE 8080
CMD ["python", "app.py"]
```

Build, run and push it with Podman:

```bash
podman build -t registry.example.com/team/my-app:1.0 .
podman run -p 8080:8080 registry.example.com/team/my-app:1.0
podman push registry.example.com/team/my-app:1.0
```

### Good habits

- **One concern per container.** Run one application or service in each container, and connect containers to each other, instead of putting everything in one.
- **Keep images small.** Fewer files mean faster builds and downloads, and fewer things that can be vulnerable.
- **Rebuild, don't patch.** Images are immutable. To change something, change the `Containerfile`, build a new image, and replace the running containers.
- **Keep data and secrets out of the image.** Store data in volumes or external services, and pass configuration and secrets in when the container starts.

### Related practices

[Continuous Integration](/practice/continuous-integration/), [Continuous Delivery](/practice/continuous-delivery/), [Everything as Code](/practice/everything-as-code/), [GitOps](/practice/gitops/), [Autoscaling](/practice/autoscaling/) and [Blue Green Deployments](/practice/blue-green-deployments/) all build on containers.

## Links we love

Check out these great links which can help you dive a little deeper into running the Container practice with your team, customers or stakeholders.

- [Wikipedia entry for Virtual Machines](https://en.wikipedia.org/wiki/Virtual_machine)
- [Wikipedia entry for Bare Metal Server](https://en.wikipedia.org/wiki/Bare-metal_server)
- [Understanding Linux containers](https://www.redhat.com/en/topics/containers)
