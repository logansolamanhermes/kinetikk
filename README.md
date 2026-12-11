# KINETIKK® Brand Identity Guidelines

Static documentation framework for the KINETIKK® identity system — plain HTML, CSS and Markdown. No framework, no bundler, no build step required to view it.

Modelled on the information architecture of the Nextra docs template (header + numbered sidebar + article column + on-this-page TOC + page footer + ⌘K search), rebuilt so that content is just Markdown files.

Live: https://logansolamanhermes.github.io/kinetikk/

## Structure

```
index.html              00 Overview & Contents
01-brand-mission.html   01 Brand Mission & Behavior
02-logo-k.html      02 Logo & The K-Portal
03-graphic-ingredients.html  03 Graphic Ingredients
04-typography.html      04 Typography & Hierarchy
05-color-volume.html    05 Color & Brand Volume
06-photography.html     06 Photography & Art Direction
07-motion-broadcast.html 07 Motion & Broadcast
08-apparel-labeling.html 08 Apparel & Labeling
09-digital-social.html  09 Digital, Social & Co-Branding

content/                Markdown — the source of truth
  _config.json          title, mantra, nav order, groups, links
  _search.json          generated search index
assets/css/kinetikk.css     design tokens + layout
assets/js/kinetikk.js       theme, drawer, search, TOC highlight (content is baked in at build time; no runtime renderer)
assets/img/             drop artwork here — slots pick it up automatically
tools/build_pages.py    renders content/*.md into pure static .html pages (no runtime fetch)
tools/build_search.py   regenerates content/_search.json
```

## Adding or editing a page

1. Edit or add `content/<slug>.md`. Front matter is optional:
   ```
   ---
   title: Section Title
   updated: v1.1
   file: 04-typography.md
   ---
   ```
2. Register it in `content/_config.json` under `nav` (`num`, `title`, `slug`, `href`, `group`).
3. Add an `.html` shell for a new slug — copy an existing one and change
   `data-page` on `<body>`, or re-run `python3 tools/build_pages.py`.
4. Run `python3 tools/build_search.py` so the ⌘K index includes it.

## Adding artwork

Every figure in the Markdown uses an empty slot that names the exact file it expects:

```html
<div class="figslot" data-asset="k-lockup.svg" data-ref="Fig 02.1" data-size="1600 × 500">
  K-portal + wordmark, primary horizontal lockup
</div>
```

Save the file as `assets/img/<data-asset>` and re-run `python3 tools/build_pages.py` — the build swaps the placeholder for the image. While the file is absent, the slot renders as a labelled placeholder with its reference number, filename and target size.

## Local preview

Browsers block `fetch()` on `file://`, so serve the folder:

```bash
python3 -m http.server 8000
# http://localhost:8000
```

## Deployment

`.github/workflows/deploy.yml` publishes to GitHub Pages on every push to `main`
(Settings → Pages → Source: GitHub Actions).

## Design tokens

| Token | Value | Role |
| --- | --- | --- |
| Carbon | `#141414` | the only black |
| Paper | `#F4F4F2` | the only ground |
| Volt Yellow | `#DFFF00` | measurement, boundary, alert |
| Titanium | `#8E9299` | secondary text and annotation only |
| Display | Archivo / Neue Haas Grotesk | ALL-CAPS, −3% tracking |
| Technical | IBM Plex Mono | timestamps, care specs, footnotes |

Typographic doctrine, colour volume tiers and device specs are governed by the document itself — start at `00 Overview & Contents`.
