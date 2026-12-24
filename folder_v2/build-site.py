"""Copy the HTML preview and images into a self-contained site/ folder."""

from __future__ import annotations

import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent
PREVIEW = ROOT / "preview"
IMAGES = ROOT / "images"
SITE = REPO / "site"


def main() -> None:
    SITE.mkdir(exist_ok=True)
    (SITE / "images").mkdir(exist_ok=True)

    for html_file in PREVIEW.glob("*.html"):
        text = html_file.read_text(encoding="utf-8")
        text = text.replace('src="../images/', 'src="images/')
        text = text.replace('href="/preview/', 'href="')
        (SITE / html_file.name).write_text(text, encoding="utf-8")

    for image in IMAGES.glob("*.webp"):
        shutil.copy2(image, SITE / "images" / image.name)

    print(SITE)


if __name__ == "__main__":
    main()
