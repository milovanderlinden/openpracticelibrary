---
title: Contributing Content
template: additional-page.html
lang: en
date: '2017-10-19T21:03:59+00:00'
extra:
  authors:
  - rdebeasi
  - springdo
---

Content is stored as markdown files in the GitHub repository. To add or update a practice, blog post, or page, submit a pull request.

## Adding or updating a practice

<ol>
<li><a href="https://github.com/openpracticelibrary/openpracticelibrary/fork">Fork the repository</a> on GitHub.</li>
<li>Add or edit a file under `content/practice/` (for example, `my-practice.md`).</li>
<li>Follow the <a href="/page/editorial/">Editorial Style</a> guide for structure and tone.</li>
<li>Add your GitHub username to the `authors` field in the front matter.</li>
<li>Open a pull request describing your change.</li>
</ol>

Practice files use YAML front matter for metadata (title, subtitle, mobiusTag, tags, authors, and so on) followed by markdown body content.

## Adding an author profile

Author profiles live in `data/authors/` as JSON files. Include your name and GitHub username in your first practice PR, or add a separate PR with a new author file.

## For moderators

When a contributor opens a pull request:

<ol>
<li>Review the changes on the <a href="https://github.com/openpracticelibrary/openpracticelibrary/pulls">Pull Requests page</a>.</li>
<li>Use the "Files changed" tab to inspect the diff.</li>
<li>Request changes via PR comments if needed, or merge when the content looks good.</li>
<li>Merged changes to `main` are deployed automatically to <a href="/">openpracticelibrary.com</a>.</li>
</ol>

See [DEVELOPING.md](https://github.com/openpracticelibrary/openpracticelibrary/blob/main/DEVELOPING.md) for local development setup.