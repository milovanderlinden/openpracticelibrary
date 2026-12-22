---
title: GitOps
template: practice.html
lang: en
date: '2021-04-20T22:55:04.468000+00:00'
updated: '2026-12-22'
extra:
  subtitle: If it’s not in Git, it’s not real.
  authors:
  - ckavili
  - milovanderlinden
  contributors:
  - author: ckavili
    date: '2021-04-20'
  - author: milovanderlinden
    date: '2026-12-22'
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/gitops-illustration.webp
  jumbotronAlt: A drawn Git repository, an arrow to a gear inside two green sync arrows, and lines from there to three hexagons that stand for clusters
  people: 2+
  difficulty: moderate
  participants:
  - Development team
  - Platform or operations team
---

## Introduction

GitOps is a way to manage the flow of work from development to production through Git. Its motto: *if it's not in Git, it's not real.*

- **Git is the source of truth.** Applications, infrastructure and configuration are all described as code ([Everything-as-Code](/practice/everything-as-code/)) and stored in Git.
- **Every change goes through Git.** Deployments, tests and rollbacks happen through Git operations, such as a commit or a pull request.
- **No manual changes.** Nobody changes the platform by hand. An agent watches the repository and makes the platform match it.

<div class="practice-example">
<img src="/images/gitops-loops.webp" alt="Two loops joined in the middle by a dark Git repository. The orange loop on the left has cards with code brackets, a gear and a tick. The light blue loop on the right has cards with a hexagon, a chart and a gear" loading="lazy">
<div>

#### Git in the middle

On the left is the development loop of continuous integration: write code, build and test. On the right is the deployment loop: deploy to clusters, observe with monitoring, tracing and logs, and operate.

Git joins the two. Developers push to Git, and the platform is updated from Git. The best-known GitOps tools are [Argo CD](https://argoproj.github.io/argo-cd/) and [Flux](https://fluxcd.io/).

</div>
</div>

## Why?

GitOps answers one question: how do I make my platform reflect what is in Git? People no longer change the platform directly: they work with Git repositories instead. That brings more than tidy automation, especially for organisations that want to adopt DevOps culture and practices.

- **Declarative and versioned.** Developers already keep application code in Git. With GitOps, everything else the application needs is stored there too. The line between application code and infrastructure code fades.
- **Faster delivery.** Declarative descriptions are deployed automatically, which shortens the lead time.
- **Traceability and security.** No change happens without a trace in Git. Compliance rules written as manifests are applied the same way as everything else.
- **Self-documenting.** You can see what runs on the platform by looking at the repositories.
- **Quick recovery.** A rollback is a return to an earlier commit, which lowers the mean time to recovery.

<div class="practice-example">
<img src="/images/gitops-drift.webp" alt="Two cards with green sync arrows between them. The left card has a Git repository and three green blocks. The right card has a cluster hexagon and three blocks, the middle one orange and circled, with a red bell above" loading="lazy">
<div>

#### Less drift

When someone changes the platform by hand, it no longer matches Git: the configuration has drifted. GitOps tools notice the difference, warn you, and can put the platform back the way Git describes it.

</div>
</div>

GitOps is not only about Git hashes and pull requests. It also gives visibility into products and teams. When environments and tooling are described in Git, new teams can get a repeatable setup quickly, and existing applications are easier to migrate. That makes it easier to respond to changes in the market.

## In practice

GitOps rests on four principles, described by the [OpenGitOps](https://opengitops.dev/) project:

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/gitops-declarative.webp" alt="" loading="lazy">
<p class="practice-stage__label">1. Declarative</p>

Describe the desired state, not the steps to get there.

</div>
<div class="practice-stage">
<img src="/images/gitops-versioned.webp" alt="" loading="lazy">
<p class="practice-stage__label">2. Versioned and immutable</p>

Keep the desired state in Git, with its full history.

</div>
<div class="practice-stage">
<img src="/images/gitops-pulled.webp" alt="" loading="lazy">
<p class="practice-stage__label">3. Pulled automatically</p>

An agent pulls the desired state from Git.

</div>
<div class="practice-stage">
<img src="/images/gitops-reconciled.webp" alt="" loading="lazy">
<p class="practice-stage__label">4. Continuously reconciled</p>

The agent keeps making the platform match Git.

</div>
</div>

In cloud-native continuous delivery, every commit can go to production without manual steps. GitOps is a natural fit for that.

As a team, discuss and agree on what GitOps means for you. Decide how to structure your repositories and where each configuration file lives. Then choose the tools that fit your needs. There are many ways to set up repositories. A common one keeps the application source code and the deployment configuration in separate repositories.

<div class="practice-example practice-example--wide">
<img src="/images/gitops-flow.webp" alt="A flow. A person, an arrow to an orange Git repository, an arrow to a card with an orange gear, an arrow to an orange package. A dashed line runs from the package down to a dark Git repository. From there, an arrow to a gear inside green sync arrows, and arrows to two cluster hexagons, each with a green tick" loading="lazy">
<div>

#### An example flow

1. A developer pushes code to the application repository.
2. A CI pipeline builds and tests it.
3. The pipeline packages the result, for example as a container image and a Helm chart, and stores it in a registry.
4. The pipeline updates the version in the configuration repository.
5. A GitOps agent, such as Argo CD, sees the change and syncs it to the test cluster.
6. After the system tests pass, the change is promoted to staging, again through a change in Git.

</div>
</div>

The earlier version of the Open Practice Library worked this way. Its microservices and front end were defined as manifests in [Git repositories](https://github.com/openpracticelibrary/opl-cd). GitHub Actions updated the manifests for each release, and Argo CD updated the apps on Red Hat OpenShift.

## Links we love

Check out these great links which can help you dive a little deeper into running the GitOps practice with your team, customers or stakeholders.

- [OpenGitOps: the GitOps principles](https://opengitops.dev/)
- [Ubiquitous Journey: an implementation of GitOps](https://github.com/rht-labs/ubiquitous-journey)
- [Announcing Red Hat OpenShift GitOps](https://www.redhat.com/en/blog/announcing-openshift-gitops)
- [Argo CD: a popular GitOps tool](https://argoproj.github.io/argo-cd/)
- [Flux: a GitOps toolkit](https://fluxcd.io/)
