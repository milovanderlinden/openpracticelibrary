---
title: Continuous Integration
template: practice.html
lang: en
date: '2018-08-10T12:22:43+00:00'
extra:
  subtitle: Submit small, frequent changes instead of large, infrequent changes
  authors:
  - tdbeattie
  - rdebeasi
  - mtakane
  - springdo
  - zenigata
  - rmarting
  - itblaked
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/continuousintegration_original.webp
  difficulty: moderate
  participants:
  - Team Members
  area: foundation-technical
  people: 1+
  time: Minutes
  jumbotronAlt: example pipeline
---

## What Is

With Continuous Integration (CI), developers submit small, frequent changes instead of large, infrequent changes. When another developer accepts the changes, automated tests and build steps run to ensure that the code works as expected. This action is completed frequently, many times a day with automation running each time thus insuring the code base can _Continuously Integrate._

## Why Do

* Automated testing reduces busy work and improves software quality. 
* Small, regular code commits reduce the number of integration problems. 
* Rapid feedback loops make it easier for new contributors to get started. 
* It's fun! Shipping of functional software in small increments is more enjoyable than waiting for someone to manually test a giant code change.

## How To

The tests and build steps are typically run in an automation server such as  [Jenkins](https://jenkins.io/) or [Travis](https://travis-ci.org/). There are also cloud native/kubernetes solutions such as [Tekton](https://tekton.dev/).

## Media

![](/images/continuous-integration-1.webp)

## Links we love

Check out these great links which can help you dive a little deeper into running the Continuous Integration practice with your team, customers or stakeholders.

- [CI/CD Open Practice Podcast Episode](https://anchor.fm/openpracticelibrary/episodes/CICD-w-Tyler-Auerbeck-ejr13l)
- [Jenkins](https://jenkins.io/)
- [Travis CI](https://travis-ci.org/)
- [Tekton](https://tekton.dev/)
- [GitLab CI/CD Documentation](https://docs.gitlab.com/ee/ci/)
