---
title: Contract-First Development
template: practice.html
lang: en
date: '2019-06-20T12:49:38.825000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Get agreement upfront when creating reusable services
  authors:
  - infosec812
  - jameshbarton
  - rmarting
  - milovanderlinden
  contributors:
  - author: infosec812
    date: '2019-06-20'
  - author: jameshbarton
    date: '2019-06-20'
  - author: rmarting
    date: '2019-06-20'
  - author: milovanderlinden
    date: '2026-12-21'
  tags: []
  mobiusTag: delivery
  icon: /images/contract-first-development-illustration.webp
  jumbotronAlt: Two people with an orange laptop, the UI team, and two people with a blue laptop, the service team, on either side of a contract document with a green tick
  participants:
  - DevOps Team
  area: delivery-deliver
  people: 2+
  time: 2+ hours
  perspectives:
  - product-ownership
  difficulty: moderate
---

## Introduction

Contract-First Development is about making your intent clear to your own team members, to other teams and to third-party systems. Before anyone writes the code of an interface, the people who will build it and the people who will use it agree on a *contract*: a precise, machine-readable description of what the interface accepts and returns. When the interface needs to change, the contract changes first, and only then the code.

The contract is written in a standard format. For synchronous interactions, such as HTTP and REST endpoints, that is usually [OpenAPI](https://www.openapis.org/). For asynchronous interactions, such as events and messages, it is [AsyncAPI](https://www.asyncapi.com/).

<div class="practice-example practice-example--wide">
<img src="/images/contract-first-development-outputs.webp" alt="A contract document with a green tick in the middle. Arrows lead from it to six cards: a server stub, client code, a mock server, a flask for contract tests, a document for the documentation, and a clipboard with ticks for the definition of done" loading="lazy">
<div>

#### One contract, many uses

Because the contract is machine-readable, tools can do a lot of work with it:

- **Server stubs and client code,** generated for both sides.
- **A mock server** of the service while it is still being built.
- **Contract tests** in the pipeline, which validate requests and responses.
- **Documentation** that is always current, because it is generated from the contract.
- **A clear definition of done:** the work is finished when it meets the contract.

</div>
</div>

## Why?

So that everyone can be productive in parallel, *and* the resulting applications are sure to work together.

<div class="practice-example practice-example--wide">
<img src="/images/contract-first-development-parallel.webp" alt="Two timelines. Top, without a contract: a blue bar for the service, then a grey wait and an orange bar for the UI, ending in a red exclamation mark. Bottom, contract first: after a small contract, a blue service bar and an orange UI bar run at the same time, both ending with a green tick" loading="lazy">
<div>

#### Build in parallel

Without a contract, the UI developers wait for a working service to code against, and the two sides only find out whether they fit at the end. With a contract, UI and service developers start at the same time: the UI is built against a mock generated from the contract, and both sides test against the same contract.

</div>
</div>

- **No waiting.** Teams that depend on each other can work at the same time.
- **Fewer surprises at integration.** Both sides built to the same contract, so they fit.
- **A clearer definition of done.** When you define the contract first, it gives the work a clear [Definition of Done](/practice/definition-of-done/) and clear acceptance criteria.
- **Better conversations.** Agreeing on the contract makes people talk about what the interface is *for*, before they get caught up in how it's built.

## In practice

<div class="practice-stages">
<div class="practice-stage">
<img src="/images/contract-first-development-agree.webp" alt="" loading="lazy">
<p class="practice-stage__label">1 · Agree</p>

Providers and consumers agree what the interface does.

</div>
<div class="practice-stage">
<img src="/images/contract-first-development-write.webp" alt="" loading="lazy">
<p class="practice-stage__label">2 · Write</p>

Write it down as an OpenAPI or AsyncAPI file.

</div>
<div class="practice-stage">
<img src="/images/contract-first-development-mock.webp" alt="" loading="lazy">
<p class="practice-stage__label">3 · Mock and generate</p>

Generate a mock, stubs and documentation.

</div>
<div class="practice-stage">
<img src="/images/contract-first-development-build.webp" alt="" loading="lazy">
<p class="practice-stage__label">4 · Build</p>

Both sides build in parallel and test against it.

</div>
</div>

<div class="practice-steps">

1. **Bring providers and consumers together.** Get the people who will build the interface and the people who will use it in one room, or one call. Start from what the consumer needs to do, not from the data the provider happens to have.
2. **Write the contract.** Describe the endpoints or channels, the messages, the data types and the errors in an OpenAPI or AsyncAPI file. Keep it in version control, next to the code.
3. **Review it like code.** Changes to the contract go through a merge request that both sides review.
4. **Generate what you can.** Generate a mock server, client code, server stubs and documentation from the contract.
5. **Build in parallel.** Consumers build against the mock; the provider builds the real service.
6. **Test against the contract.** Check in the [continuous integration](/practice/continuous-integration/) pipeline that the service still matches the contract, so the two can't drift apart.
7. **Change the contract first.** When the interface needs to change, update and agree the contract before the code. Version it, and avoid breaking changes for consumers who are already using it.

</div>

### Synchronous: OpenAPI

<div class="practice-example practice-example--wide">
<img src="/images/contract-first-development-openapi.webp" alt="On the left, a dark code file with coloured lines, the OpenAPI contract. An arrow leads to the documentation generated from it: four operations, each with a coloured method badge" loading="lazy">
<div>

#### From contract to documentation

An OpenAPI file describes every path, the operations on it, and what they accept and return. Tools turn the same file into readable documentation, a mock to develop against, and client and server code.

</div>
</div>

Part of a contract for one operation, with the data type it returns:

```yaml
openapi: 3.1.0
info:
  title: Library API
  version: 1.0.0
paths:
  /books/{id}:
    get:
      summary: Find a book
      parameters:
        - name: id
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          description: The book
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Book'
        '404':
          description: No book with this id
components:
  schemas:
    Book:
      type: object
      required: [id, title]
      properties:
        id:
          type: string
        title:
          type: string
        author:
          type: string
```

Start a mock server with [Prism](https://stoplight.io/open-source/prism), and generate a client with [OpenAPI Generator](https://openapi-generator.tech/):

```bash
npx @stoplight/prism-cli mock openapi.yaml
npx @openapitools/openapi-generator-cli generate -i openapi.yaml -g typescript-fetch -o ./client
```

### Asynchronous: AsyncAPI

<div class="practice-example practice-example--wide">
<img src="/images/contract-first-development-asyncapi.webp" alt="An order service, a package, publishes to a channel, a dark blue pill. Below the channel, a card with the message payload. Three subscribers receive from the channel: invoicing, a document; the warehouse, a box; and notifications, a bell" loading="lazy">
<div>

#### Events have contracts too

In [event-driven architectures](https://en.wikipedia.org/wiki/Event-driven_architecture) and messaging systems, the producer often doesn't know who listens. An AsyncAPI contract describes the channels, the operations on them and the messages they carry, so every consumer knows what to expect, and the producer knows what it must keep stable.

In the drawing, an order service publishes to the channel `orders/created`, and invoicing, the warehouse and notifications subscribe to it. The contract below describes that channel and its message: an order ID and a total.

</div>
</div>

```yaml
asyncapi: 3.0.0
info:
  title: Order events
  version: 1.0.0
channels:
  orderCreated:
    address: orders/created
    messages:
      orderCreated:
        payload:
          type: object
          properties:
            orderId:
              type: string
            total:
              type: number
operations:
  sendOrderCreated:
    action: send
    channel:
      $ref: '#/channels/orderCreated'
```

The [AsyncAPI Generator](https://www.asyncapi.com/tools/generator) turns this into documentation and code.

## Media

{{ <youtube id="zQncznMLrt4" title="What is Contract First API Development, by Pete George" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Contract-First Development practice with your team, customers or stakeholders.

- [OpenAPI Initiative](https://www.openapis.org/)
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)
- [OpenAPI basics, on swagger.io](https://swagger.io/docs/specification/about/)
- [OpenAPI Tools](https://openapi.tools/)
- [OpenAPI Generator](https://openapi-generator.tech/)
- [AsyncAPI](https://www.asyncapi.com/)
- [Getting started with AsyncAPI](https://www.asyncapi.com/docs/getting-started)
- [AsyncAPI Specification](https://www.asyncapi.com/docs/reference/specification/latest)
- [AsyncAPI Generator](https://www.asyncapi.com/tools/generator)
- [Microcks](https://microcks.io/), for mocking and testing both OpenAPI and AsyncAPI contracts
- [Pact](https://pact.io/), for consumer-driven contract testing
- [Definition Of Done](/practice/definition-of-done/)
