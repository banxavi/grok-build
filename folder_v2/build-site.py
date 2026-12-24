"""Copy the HTML preview and images into site/ and the repo root for GitHub Pages."""

from __future__ import annotations

import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent
PREVIEW = ROOT / "preview"
IMAGES = ROOT / "images"
SITE = REPO / "site"
PAGES_IMAGES = REPO / "images"


def publish_html(destination: pathlib.Path) -> None:
    destination.mkdir(exist_ok=True)
    for html_file in PREVIEW.glob("*.html"):
        text = html_file.read_text(encoding="utf-8")
        text = text.replace('src="../images/', 'src="images/')
        text = text.replace('href="/preview/', 'href="')
        (destination / html_file.name).write_text(text, encoding="utf-8")


def copy_images(destination: pathlib.Path) -> None:
    destination.mkdir(exist_ok=True)
    for image in IMAGES.glob("*.webp"):
        shutil.copy2(image, destination / image.name)


def main() -> None:
    publish_html(SITE)
    copy_images(SITE / "images")

    publish_html(REPO)
    copy_images(PAGES_IMAGES)
    (REPO / ".nojekyll").write_text("", encoding="utf-8")

    print(SITE)
    print(REPO)


if __name__ == "__main__":
    main()
