---
title: Test Automation
template: practice.html
lang: en
date: '2021-04-13T00:30:23.187000+00:00'
extra:
  subtitle: Shortening the feedback loop and increasing the quality of code.
  authors:
  - syvanen
  - zenigata
  - itblaked
  - rmarting
  tags:
  - methods
  mobiusTag: foundation
  icon: /images/testautomation_original.webp
  people: 1+
  difficulty: moderate
  participants:
  - Team members
  area: foundation-technical
---

## What Is

Test Automation allows teams to remove the slow and manual testing cycles related to software development. Test Automation can include such things as:

* Static code analysis
* Linting
* Unit tests
* End-to-end tests
* Configurations and policy checks
* Security tests (dependencies, vulnerabilities, and pen tests)

## Why Do

* ﻿Improved quality: Applying patterns like Test-Driven Development or Behavior-Driven Development drives up shared understanding Increase code quality.
* Deliver reliably at speed: As features are produced, you can confidently release without a large manual registration each time.﻿ 
* Fewer bottlenecks: Without automated tests, queues form in front of testers.
* Faster feedback: Identifying earlier any potential failure before promote changes into production environments.
* Standardise approach to testing: Defining a way of working where testing is another goal and benefit for the product team.

## How To

T﻿hese tests are steps of the Continuous Integration (CI) and Continuous Delivery pipeline, such other main steps of the software delivery life cycle.

Easy and quick tests can be executed right after building (compiling) an application or when code is pushed or merged in source control. End-to-End and Security tests usually are executed one the software is deployed in some non-production environment.

Many of these tests can be run in parallel, decreasing the overall time taken to run a collection of tests.

Tools such as [Tekton](https://tekton.dev/), [Jenkins](https://jenkins.io/) or [TravisCI](https://www.travis-ci.com/) could be used to execute these tests.

P﻿ublishing and visualizing the execution reports of the test is another key aspect of the Test Automation, as these reports provide a rapid visualization about the status of the quality, and results of all these steps along the life cycle of the software.

T﻿ools such as [SonarQube](https://www.sonarsource.com/products/sonarqube/), [OWASP ZAP](https://www.zaproxy.org/) provide test reporting dashboards.

## Media

![](/images/test%20automation.webp)

![](/images/testing-pyramid.webp)

![](/images/measuring-test.webp)

## Links we love

Check out these great links which can help you dive a little deeper into running the Test Automation practice with your team, customers or stakeholders.

- [Test-Driven Development](/practice/test-driven-development/)
- [Behavior-Driven Development](/practice/behavior-driven-development/)
- [Wikipedia Article - Test automation](https://en.wikipedia.org/wiki/Test_automation)
- [Tekton - Cloud Native CI/CD](https://tekton.dev/)
- [Jenkins](https://jenkins.io/)
- [TravisCI](https://www.travis-ci.com/)
