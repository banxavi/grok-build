# Grok Build guide series

English guides for using Grok Build in the desktop app or the terminal.

## Publish folder

The static site is `site/`. Open `site/index.html`.

To rebuild it from the article sources:

```text
cd folder_v2
python build-preview.py
python build-site.py
```

## Deploy

Serve the `site/` folder as a static website, with `site/index.html` as the home page.

Article sources live in `folder_v2/`. The Vietnam first-person drafts at the repository root are a separate earlier set and are not the publish copy.
