import html
import pathlib
import re

import markdown

ROOT = pathlib.Path(r"C:\Users\ASUS\Desktop\local\seo-content\grok-build\folder_v2")
PREVIEW = ROOT / "preview"
PREVIEW.mkdir(exist_ok=True)

ARTICLES = [
    ("how-i-use-grok-build.md", "Pillar"),
    ("install-grok-build.md", "C1"),
    ("grok-build-plan-mode.md", "C2"),
    ("grok-build-subagents.md", "C3"),
    ("grok-build-headless-ci.md", "C4"),
    ("build-landing-page-with-grok-build.md", "C5"),
    ("grok-build-for-business.md", "C6"),
]

SLUGS = [name.replace(".md", "") for name, _ in ARTICLES]

CSS = """
:root {
  --bg: #f6f3ee;
  --paper: #fffdf9;
  --ink: #1c1917;
  --muted: #57534e;
  --line: #e7e0d6;
  --accent: #1d4ed8;
  --accent-soft: #dbeafe;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: Georgia, "Times New Roman", serif;
  background: var(--bg);
  color: var(--ink);
  line-height: 1.65;
}
a { color: var(--accent); }
.wrap { max-width: 860px; margin: 0 auto; padding: 32px 20px 64px; }
.topbar {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  align-items: center;
  margin-bottom: 24px;
  font-family: "Segoe UI", sans-serif;
  font-size: 14px;
}
.paper {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 36px 40px;
  box-shadow: 0 10px 30px rgba(28, 25, 23, 0.05);
}
.kicker {
  font-family: "Segoe UI", sans-serif;
  font-size: 12px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
  margin: 0 0 8px;
}
h1, h2, h3 { line-height: 1.25; }
h1 { font-size: 2.1rem; margin-top: 0; }
h2 { margin-top: 2rem; font-size: 1.45rem; }
h3 { margin-top: 1.4rem; font-size: 1.15rem; }
p, li { font-size: 1.05rem; }
img {
  display: block;
  width: 100%;
  height: auto;
  border: 1px solid var(--line);
  border-radius: 12px;
  margin: 12px 0 8px;
  background: #0b1220;
}
.caption, p:has(+ img), figcaption { color: var(--muted); }
code {
  font-family: Consolas, "Courier New", monospace;
  font-size: 0.92em;
  background: #f3efe8;
  padding: 0.1em 0.35em;
  border-radius: 4px;
}
.note {
  font-family: "Segoe UI", sans-serif;
  font-size: 13px;
  color: var(--muted);
  background: var(--accent-soft);
  border-radius: 10px;
  padding: 10px 12px;
  margin-bottom: 20px;
}
.card-list { list-style: none; padding: 0; margin: 0; }
.card-list li {
  border: 1px solid var(--line);
  border-radius: 12px;
  padding: 16px 18px;
  margin: 0 0 12px;
  background: white;
}
.card-list a { text-decoration: none; font-weight: 700; }
.meta { color: var(--muted); font-family: "Segoe UI", sans-serif; font-size: 14px; }
"""


def field(text, name):
    match = re.search(rf"\| {re.escape(name)} \| (.+) \|", text)
    return match.group(1).strip() if match else ""


def prepare_copy(copy):
    copy = re.sub(r"`?<Insert image here: [^>]+>`?\n*", "", copy)
    copy = copy.replace("](images/", "](../images/")
    for slug in SLUGS:
        copy = copy.replace(f"]({slug})", f"]({slug}.html)")
    return copy


def page(title, description, body, current_slug=None):
    nav = ['<a href="index.html">All articles</a>']
    if current_slug:
        nav.append(f"<span>{html.escape(current_slug)}</span>")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <style>{CSS}</style>
</head>
<body>
  <div class="wrap">
    <div class="topbar">{' · '.join(nav)}</div>
    <article class="paper">
      <p class="note">Preview only. Figures are labeled illustrations, not live product screenshots.</p>
      {body}
    </article>
  </div>
</body>
</html>
"""


cards = []
for filename, label in ARTICLES:
    text = (ROOT / filename).read_text(encoding="utf-8")
    title = field(text, "SEO title") or field(text, "H1")
    description = field(text, "Meta description")
    h1 = field(text, "H1")
    slug = filename.replace(".md", "")
    copy = re.search(r"<!-- COPY START -->(.*)<!-- COPY END -->", text, re.S).group(1)
    copy = prepare_copy(copy)
    body = markdown.markdown(copy, extensions=["extra", "sane_lists"])
    (PREVIEW / f"{slug}.html").write_text(
        page(title, description, body, slug), encoding="utf-8"
    )
    cards.append(
        f'<li><div class="kicker">{html.escape(label)}</div>'
        f'<a href="{slug}.html">{html.escape(h1)}</a>'
        f'<p class="meta">{html.escape(description)}</p></li>'
    )

index_body = (
    "<p class='kicker'>SEO preview</p>"
    "<h1>Grok Build guide series</h1>"
    "<p>Second-person guide drafts from <code>folder_v2</code>. "
    "Open any article to review layout, links, and illustrations.</p>"
    f"<ul class='card-list'>{''.join(cards)}</ul>"
)
(PREVIEW / "index.html").write_text(
    page("Grok Build guide preview", "Preview of the Grok Build SEO guide series.", index_body),
    encoding="utf-8",
)
print(PREVIEW / "index.html")
