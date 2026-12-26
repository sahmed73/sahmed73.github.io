# Shihab Ahmed — research website

Personal research portfolio built with Jekyll and hosted by GitHub Pages.

## Local preview

With Ruby and Bundler installed:

```sh
bundle install
bundle exec jekyll serve
```

Open `http://localhost:4000`. The theme supplies the page layout, HTML head,
SEO tags, and feed; local layouts and CSS provide the portfolio and review design.

## Check before publishing

```sh
bundle exec jekyll build
python3 scripts/check_site.py _site
```

The check verifies local destinations, in-page anchors, review listings,
reference coverage, page headings, and image alt attributes. Review the homepage
and an article at desktop and mobile widths as well. Push the reviewed changes
to the repository's publishing branch to update GitHub Pages.

## Molecule viewer

The [molecule viewer](https://shihabahmed.com/molecule-viewer/) lives in its own
repository, [sahmed73/molecule-viewer](https://github.com/sahmed73/molecule-viewer).
GitHub Pages publishes that repository at `/molecule-viewer/` on this site, so pushing
to it updates the viewer without any change here. This repository only provides:

- the navigation link (`header_pages` in `_config.yml`);
- `assets/site-chrome.json`, the site's header and footer, which the viewer page loads
  so it matches the rest of the site (it also uses `/assets/main.css`);
- the RDKit SMILES service in `rdkit-api/`, deployed on Render from `render.yaml`. Its
  allowed origins are in `rdkit-api/app.py`.

`scripts/check_site.py` skips links to `/molecule-viewer/`, since that page is not part
of this build.

## Update content

Most updates are edits to data files; the pages render from them.

- `_data/news.yml`: dated news items, newest first (Markdown allowed).
- `_data/publications.yml`: journal articles with abstract, PDF, DOI, and BibTeX.
- `_data/talks.yml`: talks and posters.
- `_config.yml`: set `google_scholar` (profile URL) or `cv` (e.g.
  `/assets/Shihab_Ahmed_CV.pdf`) to show those links; leave empty to hide them.

## Search engines

- `description` should stay under 160 characters. `seo_title` (optional) replaces `title`
  in the browser tab and search results only; `_includes/title.html` builds the title.
- Single digest posts are `noindex` and left out of the sitemap (defaults in `_config.yml`).
- `_includes/publications-jsonld.html` describes the journal articles from
  `_data/publications.yml`; give new articles an `authors_full` list.
- The viewer has its own sitemap in its repository, listed in `robots.txt`.

## CV

`assets/Shihab_Ahmed_CV.pdf` is rebuilt from the Overleaf project `Shihab_CV_Updated`
by `.github/workflows/update-cv.yml`. The workflow runs daily at 13:00 UTC and on
demand (Actions tab → *Update CV from Overleaf* → *Run workflow*). It clones the
Overleaf project with the `OVERLEAF_GIT_TOKEN` repository secret, compiles `main.tex`
with TeX Live, and commits the PDF only when the Overleaf project has changed (the
last built Overleaf commit is stored in `.github/cv-source-commit`).

Overleaf Git tokens expire after a year. When the workflow fails with an
authentication error, create a new token in Overleaf (Account settings → Git
integration) and run `gh secret set OVERLEAF_GIT_TOKEN --repo sahmed73/sahmed73.github.io`.

## Publish a review

Create `_posts/YYYY-MM-DD-title.md` using an existing review as a template:

```yaml
---
layout: post
title: "A clear research question"
description: "A short description for the article and preview card."
permalink: /perspectives/clear-research-question/
date: YYYY-MM-DD 08:00:00 -0700
category: Short reviews
topic: Molecular science
reading_time: 6
---
```

Add linked inline
citations and a References section with matching `ref-1`, `ref-2`, etc. IDs.
Separate published findings from proposed applications. Reading time is an
editorial estimate; update it when revising the article.

Every post shows a note under the byline saying the article was created using
AI. For a post written without AI, add `ai_note: false` to its front matter.

## AI and search discovery

- `llms.txt` (served at `/llms.txt`, not linked from any page) is a plain-text
  summary of the site for AI assistants: bio, projects, skills, publications,
  talks, code, and profile links. Publications, talks, and blog posts fill in
  from the data files; edit the project and repository lines by hand when they
  change. `scripts/check_site.py` checks its links.
- The homepage carries schema.org `Person` data (`_includes/person-jsonld.html`)
  that ties the GitHub, LinkedIn, X, ORCID, Web of Science, and Scholar profiles
  to this site.
- `jekyll-sitemap` builds `/sitemap.xml`; `robots.txt` allows all crawlers and
  points to it. Add `sitemap: false` to a page's front matter to leave it out.

## Site icon

`favicon.svg` is the browser-tab icon for pages. `python3 scripts/make_favicon.py`
redraws `favicon.ico` (used for robots.txt, llms.txt, PDFs, and older browsers)
and `apple-touch-icon.png` (iPhone home screen) from the same design.

## Visit summary

`python3 scripts/visit_summary.py --days 30` prints visits, page views, top
pages, referrers, countries, and devices from Cloudflare Web Analytics (up to
180 days). It reads `CF_ACCOUNT_ID` and a read-only `CF_API_TOKEN`
("Account Analytics: Read") from `~/.config/cloudflare/analytics.env`, which
stays outside the repository.

## Private stats dashboard

Visitor counts are in GoatCounter (https://shihabahmed.goatcounter.com, private login);
`assets/analytics.js` loads it and Cloudflare Web Analytics on every page, including the molecule viewer.

https://shihabahmed.com/stats/ is a password-protected, live version of the
visit summary. The page is public but shows only a password box; after the
password is entered it loads numbers from the Cloudflare Worker in
`workers/site-stats/`, which checks the password and holds the API token. The
page is not linked anywhere, is marked `noindex`, and does not load the
analytics beacon, so checking stats does not count as a visit.
The stats page also has a browser-only opt-out for future site visits; it does not remove past counts.

The Worker's secrets (`CF_ACCOUNT_ID`, `CF_API_TOKEN`, `DASH_PASSWORD`) live in
Cloudflare, not in this repository. To change the Worker, edit `src/index.js`
and run `npx wrangler deploy` from that folder; to change the password, run
`npx wrangler secret put DASH_PASSWORD`. If the Worker URL changes, update
`stats_api` in `_config.yml`.
