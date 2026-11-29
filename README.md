# e9digital-website

Website for E9 Digital, served at https://www.e9digital.co.uk as an Azure Static Web App.
Every push to `main` deploys to the live site through the GitHub Action in `.github/workflows`.

## Pages

- `index.html`: homepage
- `workshop/index.html`, `builder/index.html`, `private-ai/index.html`: service pages
- `styles.css` and `site.js`: shared by all pages
- `og-image.png`: link preview image for LinkedIn and other sites
- `sitemap.xml`, `robots.txt`: for search engines
- `staticwebapp.config.json`: Azure settings (stops `/_build/`, `/README.md` and `/CLAUDE.md` being served)

## Regenerating the pages

The four HTML pages are generated from `_build/gen.py`, which holds all page copy and the shared
head, header, enquiry form and footer. Change the copy there, not in the HTML, then run from the repo root:

```
python _build/gen.py
```

This overwrites the four `index.html` files. Check the result with `git diff`.
`styles.css` and `site.js` are edited directly.

## Viewing locally

The pages load `/styles.css` and `/site.js` from the site root, so open them through a local server
rather than by double-clicking the files:

```
python -m http.server 8090
```

Then open http://localhost:8090.

## Other tools in `_build`

- `screenshot.mjs`: desktop and mobile screenshots of pages served locally (needs Node and Chrome).
- `og-image.html` and `render-og-image.mjs`: the source for `og-image.png` and the script that renders it.
