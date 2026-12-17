---
title: Contract-First Development
template: practice.html
lang: en
date: '2019-06-20T12:49:38.825000+00:00'
extra:
  subtitle: Get agreement upfront when creating reusable services
  authors:
  - infosec812
  - jameshbarton
  - rmarting
  tags: []
  mobiusTag: delivery
  icon: /images/contract-first-api-development.webp
  participants:
  - DevOps Team
  jumbotron: /images/contract-first-api-development.webp
  area: delivery-deliver
  people: 2+
  time: 2+ hours
  perspectives:
  - product-ownership
  difficulty: moderate
---

## What Is

Contract-First Development is about making your intent clear across team members, external teams or 3-party systems. By using tools like [OpenAPI](https://swagger.io/docs/specification/about/) (for synchronous interactions) or [AsyncAPI](https://www.asyncapi.com/) (for asynchronous interactions), we can define our programming API clearly at the outset. We also update the "contract" before we implement changes to the code. Further benefits include:

* Code generation for both clients and servers
* Automated testing and validation tools
* Simple mocking of the service under development
* More relevant and current documentation

## Why Do

So that everyone can be productive in parallel AND we can have strong guarantees of the resulting applications working together properly. Instead of UI development being blocked awaiting a working service to code against, UI and Service developers can work in parallel. Also, if you define the contract first when developing or changing API interfaces, you have a clearer "Definition of Done" and "Acceptance Criteria" for the work.

## How To

In case of synchronous interactions, basically HTTP and REST endpoints, OpenAPI provides many references:

* [OpenAPI](https://swagger.io/docs/specification/about/)
* [OpenAPI Generator](https://openapi-generator.tech/)
* [OpenAPI Tools](https://openapi.tools/)

In case of asynchronous interactions, very typical in Event-Driven Architectures or Messaging systems, AsyncAPI provides many references:

* [AsynAPI WebSite](https://www.asyncapi.com/)
* [AsyncAPI Generators](https://www.asyncapi.com/generator)
* [AsyncAPI Documentation](https://www.asyncapi.com/docs/specifications/v2.1.0)

## Media

![](/images/contract-first-api-development.webp)

![](/images/async-api-spec.webp)

{{ <youtube id="zQncznMLrt4" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Contract-First Development practice with your team, customers or stakeholders.

- [OpenAPI](https://swagger.io/docs/specification/about/)
- [OpenAPI Tools](https://openapi.tools/)
- [OpenAPI Generator](https://openapi-generator.tech/)
- [AsyncAPI Spec](https://www.asyncapi.com/)
- [Getting started with AsyncAPI](https://www.asyncapi.com/docs/getting-started)
- [Definition Of Done](/practice/definition-of-done/)
