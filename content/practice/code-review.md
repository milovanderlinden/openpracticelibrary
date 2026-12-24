---
title: Code Review
template: practice.html
lang: en
date: '2020-08-12T20:44:12.964000+00:00'
updated: '2026-12-21'
extra:
  subtitle: Improve quality and knowledge sharing through collaboration and peer review.
  authors:
  - mabulgu
  - milovanderlinden
  contributors:
  - author: mabulgu
    date: '2020-08-12'
  - author: milovanderlinden
    date: '2026-12-21'
  tags:
  - learn
  mobiusTag: delivery
  icon: /images/code-review-illustration.webp
  jumbotronAlt: A code change in an editor window, with removed lines in orange and added lines in green. Two review comments point at the changed lines, two reviewers stand next to it, and a green check mark approves the change
  people: 2+
  time: 10-60 mins
  difficulty: easy
  participants:
  - Developers
---

## Introduction

Code review is a software quality assurance activity in which someone other than the author checks a piece of code before it becomes part of the product. The reviewer reads the change, asks questions, and suggests improvements; the author answers, and improves the code. Together they make sure the code is clean, does what it should, and can be understood by the next developer who comes across it.

Code review comes in many forms: from a ten-minute look at a bug fix, to a pull request on GitHub or GitLab, to a meeting in which the team walks through the code together. [Pair programming](/practice/pair-programming/) and [mob programming](/practice/mob-programming/) are forms of code review too, in which the code is reviewed while it is written.

## Why?

- **Collective code ownership.** The most important benefit of code review is [collective code ownership](https://wiki.c2.com/?CollectiveCodeOwnership), an [eXtreme Programming (XP)](http://www.extremeprogramming.org/) idea: the [code](https://martinfowler.com/bliki/CodeOwnership.html) belongs to nobody individually, but to the team. Everyone can access and change all of it, because more than one person knows every part.
- **Catch problems early.** A problem found in review is cheaper to fix than one found in testing, or by a user. In his book [Code Complete](https://learning.oreilly.com/library/view/code-complete-second/0735619670/), Steve McConnell puts it like this:

  > One part of managing a software-engineering process is catching problems at the "lowest-value" stage—that is, at the time at which the least investment has been made and at which problems cost the least to correct. To achieve such a goal, developers use "quality gates," periodic tests or reviews that determine whether the quality of the product at one stage is sufficient to support moving on to the next.

- **Ego-less programming.** When reviewing is normal, mistakes are normal too, and easier to accept and fix. As Jeff Atwood says, ["no matter how much 'karate' you know, someone else will always know more"](https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/). And when the reviewer knows less than the author, the review asks for deference and patience instead.
- **Share knowledge.** Reviews spread knowledge of the code and the system through the team, and are a natural way to mentor newer engineers.
- **And more.** Better code, fewer defects, motivated committers, and, in the long run, better estimates.

## In practice

### What to look for

{% <steps> %}
- **Clean code:** Is the code [clean](https://learning.oreilly.com/library/view/clean-code/9780136083238/)?
- **Design:** Is the code well designed, and appropriate for your system?
- **Functionality:** Does the code behave as the developer intended? Is it the right behaviour for users? Looking at the requirements, are all cases fully implemented?
- **Complexity:** Could the code be simpler? Would another developer easily understand and use this code when they come across it in the future? As Martin Fowler writes in [Refactoring: Improving the Design of Existing Code](https://learning.oreilly.com/library/view/refactoring-improving-the/9780134757681/):

  > Any fool can write code that a computer can understand. Good programmers write code that humans can understand.

- **Tests:** Does the code have correct, well-designed automated tests? Are the new tests sufficient for the new code? Do existing tests need to change because of the change in the code?
- **Naming:** Did the developer choose clear names for variables, classes, methods and so on?
- **Comments:** Are the comments clear and useful?
- **Style:** Does the code follow the existing style guides?
- **Documentation:** Did the developer also update the relevant documentation?
{% </steps> %}

### Kinds of review

Code reviews can be divided into three kinds, by how long they take and what they are for.

{% <stages count={3}> %}
{% <stage img="/images/code-review-inspection.webp" label="Inspection"> %}
A long review of about an hour, with a moderator.
{% </stage> %}
{% <stage img="/images/code-review-walkthrough.webp" label="Walkthrough"> %}
A working meeting to explain and teach.
{% </stage> %}
{% <stage img="/images/code-review-short.webp" label="Short review"> %}
About ten minutes, for a small change.
{% </stage> %}
{% </stages> %}

- **Inspections** are long reviews of about an hour. A third person can join as the moderator, to guide the review. Keep an eye on the clock: after an hour, attention to detail tends to drop off.
- **Walkthroughs** take much less time, and often turn into a working meeting. They are a good opportunity for senior developers to explain concepts to newer programmers.
- **Short reviews** take around ten minutes, for small changes such as bug fixes and release fixes.

### Reviewing a pull request

The most common way to review code today is the pull request (called a merge request in GitLab).

{% <stages> %}
{% <stage img="/images/code-review-open.webp" label="1 · Open"> %}
Propose the change from a branch.
{% </stage> %}
{% <stage img="/images/code-review-review.webp" label="2 · Review"> %}
Comment on the lines that matter.
{% </stage> %}
{% <stage img="/images/code-review-discuss.webp" label="3 · Discuss"> %}
Answer, improve, and push again.
{% </stage> %}
{% <stage img="/images/code-review-merge.webp" label="4 · Merge"> %}
Approve, and merge into the main line.
{% </stage> %}
{% </stages> %}

{% <steps> %}
1. **Open the pull request.** The author describes what the change does and why, and asks one or more reviewers to look at it. Keep the change small: a small pull request gets a better review, and gets it sooner.
2. **Review.** The reviewers read the change with the questions above in mind, and comment on specific lines. They can also run the code, or check the results of the automated tests.
3. **Discuss.** The author answers the comments, and improves the code where needed. If the discussion goes back and forth too many times, talk instead of typing.
4. **Approve and merge.** When the reviewers are satisfied, they approve the change, and it is merged into the main line.
{% </steps> %}

{% <example img="/images/code-review-comment.webp" alt="An example review comment. A function with three nested if statements is highlighted. The reviewer writes: Suggestion: could we return early here? With three nested ifs, each error message ends up far from the check it belongs to, which makes it easy to miss a case. The author answers: Good point, changed it. That also makes it easier to add the username check we still need. A green check mark approves the change" wide={true}> %}
#### A comment that helps

An example of a review comment on a pull request. The reviewer is specific, explains *why* the change would help, and phrases it as a suggestion. The comment is about the code, not about the person who wrote it.
{% </example> %}

### Ego-less reviews

A review only works when people feel safe to have their code reviewed. As Jeff Atwood writes in [The Ten Commandments of Ego-less Programming](https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/):

> **You are not your code.** Remember that the entire point of a review is to find problems, and problems will be found. Don't take it personally when one is uncovered.

- **As a reviewer,** comment on the code, not on the author. Ask questions rather than give orders, explain your reasoning, and mention what is good, too.
- **As an author,** don't take it personally. Every comment is a chance to learn, and the reviewer is on your side.

### Which technique?

{% <example img="/images/code-review-efficiency.webp" alt="Code review techniques ranked from higher to lower efficiency: mob programming and pair programming, where code is reviewed as you write it; then pull requests, the most efficient technique after writing; then code review sessions, over the shoulder, code buddy, and via review tools"> %}
#### From higher to lower efficiency

[Mob programming](/practice/mob-programming/), [pair programming](/practice/pair-programming/) and variations such as [ping-pong programming](/practice/ping-pong-programming/) give you the benefits of code review too. The difference is that the reviewer sits next to you, and reviews your code as you write it. That makes them the most efficient techniques.

Of the techniques in which code is reviewed after it is written, pull requests are the most efficient. That is why they are so widely used on platforms such as GitHub and GitLab.

<p class="practice-credit">Based on <a href="https://speakerdeck.com/lemiorhan/10-faulty-behaviors-of-code-review?slide=7">10 Faulty Behaviors of Code Review</a> by Lemi Orhan Ergin</p>
{% </example> %}

## Media

{{ <youtube id="1Ge__2Yx_XQ" /> }}

## Links we love

Check out these great links which can help you dive a little deeper into running the Code Review practice with your team, customers or stakeholders.

- [Wikiwand: Code Review](https://www.wikiwand.com/en/Code_review)
- [10 Faulty Behaviors of Code Review](https://speakerdeck.com/lemiorhan/10-faulty-behaviors-of-code-review)
- [Crafting Better Code Reviews](https://dev.to/vaidehijoshi/crafting-better-code-reviews)
- [Google Engineering Practices: Code Review](https://google.github.io/eng-practices/review/)
- [Atlassian's Code Reviews](https://www.atlassian.com/agile/software-development/code-reviews)
- [9 Best Practices for Code Review](https://www.perforce.com/blog/qac/9-best-practices-for-code-review)
- [Code Review Best Practices](https://medium.com/palantir/code-review-best-practices-19e02780015f)
- [The Ten Commandments of Ego-less Programming](https://blog.codinghorror.com/the-ten-commandments-of-egoless-programming/)
