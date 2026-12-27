# Zola compared with Eleventy

The Open Practice Library is built with [Zola](https://www.getzola.org/) (pinned to 0.23.6). This note compares Zola with
[Eleventy](https://www.11ty.dev/) (11ty) and looks at what moving would mean for this site.

## In general

| | Zola | Eleventy (v3) |
|---|---|---|
| Written in | Rust, one binary | Node.js, an npm package |
| Install | Download one file, nothing else needed | Node plus `node_modules` |
| Templates | Tera only (like Jinja2) | Nunjucks, Liquid, WebC, JavaScript/JSX, Markdown, Handlebars and more, mixed freely |
| Content model | Fixed: sections, pages, taxonomies, front matter | Free-form: collections, a data cascade, your own JavaScript |
| Built in | Sass, syntax highlighting, search index, image resizing, multiple languages, link checking, feeds, sitemap | Little; you add plugins (image, i18n, RSS, navigation and syntax highlighting are official) |
| Extending it | Not possible: no plugins, only what Tera templates and shortcodes can do | Anything in JavaScript: filters, shortcodes, transforms, build events |
| Build speed | Very fast | Fast for Node, slower than Zola on large sites |
| Defaults | Strong conventions; one obvious way | Almost none; you design the structure |
| Community | Smaller | Larger, especially in front-end development |

## For this site

### Where Zola helps us now

- **Languages:** English, Spanish and Dutch, with page-to-page translation links, are built in. In Eleventy we would
  set this up ourselves with the i18n plugin and our own conventions for directories and keys.
- **Search:** Zola writes `search-index.*.json` itself. In Eleventy we would add a tool such as Pagefind (which also
  works with Zola).
- **Reproducible builds:** one pinned binary gives the same result on every machine and on Netlify. With Eleventy we
  depend on Node and a tree of npm packages that need updating.
- **Speed:** the development server rebuilds all of the practice pages straight away.

### Where Eleventy would help

- **Drawings:** the drawings are made by Python scripts and `render-svg.py` in the separate opl-drawing-tools
  repository. Eleventy could run that step as part of the build, in JavaScript or by calling the scripts.
- **Template logic:** Tera gets awkward for complex logic. The components in `templates/components.html` (videos and
  podcasts that read `data/videos.json` and the language files) would be plain JavaScript functions.
- **CSS:** Tailwind fits more naturally into an Eleventy build.
- **The book:** `scripts/export-book.py` could become a build step, although it works well as a separate script.

## What moving would cost

- Rewriting every Tera template and the components in `templates/components.html`.
- Converting the `{% <example …> %}` and `{% <stage …> %}` syntax in the content files, and the front matter
  conventions such as `jumbotronAlt` and the links between translations.
- Rebuilding language handling, search, redirects and feeds.
- Checking every page again, in three languages.

## Recommendation

Stay on Zola. The Open Practice Library is a content site with a fixed structure, three languages and images made
outside the build. That is what Zola does well, and almost nothing the site needs is missing.

Eleventy pays off only if we want custom logic in the build, such as rendering drawings or generating pages from data,
or if the people who maintain the site mostly work in JavaScript. If one need pushes towards Eleventy, such as better
search or Tailwind, first solve that one need on Zola.
