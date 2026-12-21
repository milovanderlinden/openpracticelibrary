---
title: Autoscaling
template: practice.html
lang: en
date: '2018-08-31T15:58:12.992000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Cloud native applications reacting to demand.
  authors:
  - syvanen
  - zenigata
  - milovanderlinden
  contributors:
  - author: syvanen
    date: '2018-08-31'
  - author: zenigata
    date: '2018-08-31'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - measure
  mobiusTag: delivery
  icon: /images/autoscaling-illustration.webp
  jumbotronAlt: A chart in which the number of running instances rises and falls with the demand, shown as an orange line, with arrows for scaling up and down
  participants: []
  area: foundation-technical
---

## Introduction

Demand is rarely constant. A web shop is quiet at night and busy at lunchtime; a batch job has thousands of tasks one hour and none the next. Autoscaling changes the amount of computing resources automatically, based on the measured load of the application: more instances when demand rises, fewer when it falls.

The trigger can be any measurable metric:

- **CPU or memory** use of the running instances;
- **network** traffic, or the number of requests;
- the **number of items in a message queue**;
- the **number of tasks waiting** in your business process.

Autoscaling works for active backends, and for temporary workloads such as batch jobs.

<div class="practice-example practice-example--wide">
<img src="/images/autoscaling-group-size.webp" alt="An autoscaling group of five instance slots. Three are running, two are empty. The minimum is two instances that always run; the desired capacity is three, what the load needs now; the two empty slots are for scaling out as needed, up to the maximum of five" loading="lazy">
<div>

#### Minimum, desired, maximum

An autoscaling group runs a number of identical instances of your application. A *minimum* always runs, so the application stays available. The *desired* number is what the current load needs, and it moves up and down with the metric. The *maximum* is the upper limit, which protects you from runaway costs.

</div>
</div>

Load balancing is closely linked to autoscaling: new instances must be added to the load balancer as they start, and removed before they stop.

## Why?

- **Pay for what you use.** The application only consumes resources when they are needed. This matters most in cloud environments, where operational costs are based on usage.
- **Handle the unexpected.** When an unexpected amount of traffic comes in, autoscaling reacts and brings more instances online.
- **Process work on demand.** Worker nodes can be spun up to process batch jobs based on the tasks in a queue, which handles the work much better than a static application.
- **Better uptime and availability.** Together with health checks, autoscaling replaces instances that crash, for example in certain corner cases.
- **It enables other practices.** Autoscaling applications must be stateless, or able to synchronise all instances automatically. That makes rolling upgrades and easy rollbacks possible too.

<div class="practice-example practice-example--wide">
<img src="/images/autoscaling-self-healing.webp" alt="Self-healing with health checks in three steps: the health check of one of three instances fails; the failed instance is removed; a new instance replaces it" loading="lazy">
<div>

#### Self-healing

Autoscaling also works as automatic recovery. When an instance fails its health check, the autoscaler removes the non-operational instance and replaces it with a new, working one, without anyone being paged at night.

</div>
</div>

## In practice

Autoscaling is an implementation of the dynamic scaling feature of cloud computing. More and more cloud service providers and platforms offer it, because demand for cloud capabilities is unpredictable. Examples are [AWS Auto Scaling](https://aws.amazon.com/autoscaling/) and the pod autoscaler in Kubernetes and [OpenShift](https://docs.openshift.com/container-platform/3.10/dev_guide/pod_autoscaling.html).

<div class="practice-steps">

1. **Make the application ready.** Instances must be stateless, or able to synchronise automatically, so any instance can handle any request and can be stopped at any time.
2. **Add health checks.** Let the platform check that each instance is alive and ready to receive traffic.
3. **Choose the metric and the target.** For example: keep the average CPU use around 70%, or keep fewer than 100 messages waiting per worker.
4. **Set the limits.** Decide the minimum number of instances for availability, and the maximum to control costs.
5. **Test it.** Put the application under load and watch it scale out, and back in. Check how long a new instance takes to become ready.
6. **Keep watching.** Monitor the scaling events and the costs, and tune the metric, the target and the limits.

</div>

## Media

{{ <youtube id="RoQ-ZjzABFY" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Autoscaling practice with your team, customers or stakeholders.

- [Wikipedia definition of Autoscaling](https://en.wikipedia.org/wiki/Autoscaling)
- [AWS Auto scaling](https://aws.amazon.com/autoscaling/)
- [OpenShift Pod Autoscaling](https://docs.openshift.com/container-platform/3.10/dev_guide/pod_autoscaling.html)
