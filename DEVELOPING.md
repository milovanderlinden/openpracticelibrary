# Developing

## How we work together

We're using the "optimistic merging" strategy to make contributing simple and enjoyable.

1. To propose a change, log an issue.
2. Seek consensus on the value of that change.
   - Give the community a day or two to provide feedback on your issue.
   - If the feedback is mostly positive, move forward.
   - If you don't get any feedback after a day or two, move forward.
3. Create a pull request to make the change described in the issue.
4. The maintainers review the PR to determine whether it is a "correct patch". That means the PR:
  - Solves one "identified and agreed problem"
  - Clearly explains the problem and the proposed solution
  - Builds without errors, warnings, or test failures
  - Does not break our Code of Conduct  
5. If the PR is a "correct patch", the maintainer merges the PR. If not, the maintainer provides feedback.

If the person reviewing the PR has feedback on a change that is a "correct patch", they will merge the PR and include that feedback in a new issue.

To learn more, see [Why Optimistic Merging Works Better](http://hintjens.com/blog:106) and [Collective Code Construction Contract (C4)](https://rfc.zeromq.org/spec:42/C4/) from Pieter Hintjens, who coined the term "optimistic merging". The Open Practice Library community has discussed this way of working in #208.

This workflow can and will be refined and improved. If you have feedback, feel free to raise an issue here in GitHub.

## Running the site locally

Open Practice Library is built with [Zola](https://www.getzola.org/) and [Tailwind CSS](https://tailwindcss.com/).

### Quick start

1. [Install Node.js 22+](https://nodejs.org/en/download/) (Node 24 recommended; see Netlify CI).
2. [Install Zola](https://www.getzola.org/documentation/getting-started/installation/) 0.23.6 (or let the build script download it on Netlify).
3. Check out this repo.
4. Run `npm install` in the repo root (optional; only needed if you change Tailwind styles).
5. Run `npm run build` to build the site to `public/`.
6. Run `npm run serve` and open http://127.0.0.1:1111

(Zola 0.23.6 is auto-downloaded to `.bin/` on first build if a system-wide install is missing or a different version. The version is pinned in `scripts/ensure-zola.sh`.)

Practice embeds (YouTube videos, content circles) are [Tera components](https://keats.github.io/tera/#components) defined in `templates/components.html`, used in markdown like `{{ <youtube id="VIDEO_ID" title="Title" /> }}`. Any other `{{`, `{%` or `{#` in content is treated as Tera syntax, so wrap literal examples in `{% raw %}...{% endraw %}`.

### Without internet access

You only need Zola and Python with PyYAML. Put the `zola` binary in `.bin/` (or use `ZOLA_URL` to download it from an internal mirror) and run `SKIP_CSS=1 ./scripts/build.sh`. Then build the image with `docker/Dockerfile.prebuilt`, with an internal nginx image as `NGINX_IMAGE`.

Links in the site contain no host name, so a new address only needs a change in the ingress or proxy.

### Kubernetes

`deploy/k8s` (the site) and `deploy/argocd` (the Argo CD application) each have a Kustomize base and a `dev` overlay. Everything that differs per environment is in the overlays only: namespaces, registry, image version, address, repository and cluster. For another environment, copy both `overlays/dev` folders and change the values, including `path` in `patch-application.yaml`.

1. Build the image, tag it and push it to the registry named in `deploy/k8s/overlays/dev/kustomization.yaml`.
2. Set that tag as `newTag` in the same file and push the change; Argo CD does the rest. Register the application once with `kubectl apply -k deploy/argocd/overlays/dev`. Without Argo CD: `kubectl apply -k deploy/k8s/overlays/dev`.

The address is set in `deploy/k8s/overlays/dev/ingress.yaml`. Local videos are on the volume `opl-videos`; see [Videos](#videos).

### Images

`uv run python scripts/optimize-images.py` converts new images in `static/images/` to small WebP files without metadata and updates the references to them. Run it after adding images.

### Videos

A video is shown as a card with its title, channel and duration, so pages also work without internet access. If a local copy is registered, the page plays that instead.

- After adding a `<youtube>` component, run `python3 scripts/update-videos.py` to add the details to `data/videos.json` (needs [yt-dlp](https://github.com/yt-dlp/yt-dlp) and internet access).
- Most videos have the standard YouTube license, so a local copy needs permission from the maker. Record it in `data/videos.json` as `"permission": "who, when"`.
- Put local copies in a folder outside this repo as `<id>.mp4` (H.264) with optional captions in `<id>.<language>.vtt`, and register them with `python3 scripts/update-videos.py --videos DIR`.
- Serve that folder at `/videos`, for example `docker run -v DIR:/videos:ro ...`.
- On Kubernetes, build and deploy the image with the changed `data/videos.json`, then copy the files to the volume from inside that folder: `tar cf - * | kubectl -n NAMESPACE exec -i deploy/opl -- tar xmf - -C /videos`. They stay there when the image is updated. Without a file, the page shows the card.

### House style

Colors and font are set in `tailwind.config.js`. The dark theme is off; `dark_mode` in `config.toml` turns it on.

### Content workflow

1. Edit markdown in `content/practice/`, `content/blog/`, or `content/page/`
2. Edit author profiles in `data/authors/` as JSON files
3. Run `npm run build` after editing content (or `npm run develop` to build and serve)

Mobius loop descriptions and license text live in `content/mobius/`. UI strings live in `data/i18n/en.toml` (copied to `i18n/` during build for Zola templates).

### Translations

The library is in English. A practice can have translations:

1. Save the translation next to the practice as `<slug>.<lang>.md`, for example `content/practice/meditation-to-generate-positive-emotions-for-the-team.es.md`. Keep the same slug, so Zola links the two as `page.translations`, and set `lang:` in the front matter.
2. The translation is served at `/<lang>/practice/<slug>/`. Both pages get a language switch in the hero and `hreflang` links. Only the English page is listed in the library and the search index.
3. For a new language, add it to `config.toml` (`[languages.<lang>]` and `extra.language_names`), add `content/_index.<lang>.md` and `content/practice/_index.<lang>.md` (both `render: false`, as for Spanish), and add `data/i18n/<lang>.toml` with the same keys as `en.toml`.
4. If the translation used to be a practice of its own, keep its old address working with `aliases:` in the front matter.

### Site structure

- `config.toml` — site configuration
- `content/` — practices, blog posts, pages, tags, and author index pages
- `data/authors/` — author profile JSON (source of truth)
- `data/i18n/` — UI string translations
- `templates/` — Tera HTML templates with Tailwind classes
- `static/` — CSS, JS, images, favicon, Netlify redirects, and search index
- `scripts/build.sh` — production build pipeline
- `scripts/generate-search-index.py` — builds practice search index

## Deploying

When changes are merged to main, the `npm run build` script will run, and the site will be deployed to https://openpracticelibrary.com. The [build log](https://app.netlify.com/sites/openpracticelibrary/deploys?filter=main) shows the status of each build.
