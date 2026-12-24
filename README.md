# Grok Build guide series

English guides for using Grok Build in the desktop app or the terminal.

Live site: https://banxavi.github.io/grok-build/

## Publish folder

The static site is `site/`. GitHub Pages publishes the same HTML from the repository root on `main` (`index.html` plus the article pages and `images/`). Open `index.html` or `site/index.html`.

To rebuild it from the article sources:

```text
cd folder_v2
python build-preview.py
python build-site.py
```

`build-site.py` writes `site/` and also copies the HTML files to the repository root so Pages can serve them.

## Deploy

GitHub Pages is set to branch `main`, folder `/` (root). The root `.nojekyll` file keeps Pages from running Jekyll on the Markdown drafts.

Article sources live in `folder_v2/`. The Vietnam first-person drafts at the repository root are a separate earlier set and are not the publish copy.
