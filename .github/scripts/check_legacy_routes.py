"""Verify the historical entry points in a static GitHub Pages root."""

from argparse import ArgumentParser
from html.parser import HTMLParser
from pathlib import Path


ROUTES = {
    "/": "Historical site.",
    "/hermes/": "Historical site.",
    "/voxelbox-org/": "Historical snapshot (July 2026).",
}
DESTINATIONS = ("https://voxelbox.org/", "https://voxelbox.org/servers")


class LegacyNotice(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_notice = False
        self.text = []
        self.links = set()

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "p" and "legacy-notice" in (attrs.get("class") or "").split():
            self.in_notice = True
        if self.in_notice and tag == "a":
            self.links.add(attrs.get("href"))

    def handle_data(self, data):
        if self.in_notice:
            self.text.append(data)

    def handle_endtag(self, tag):
        if tag == "p":
            self.in_notice = False


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("site_root", type=Path, help="the root directory published by Pages")
    root = parser.parse_args().site_root

    errors = []
    if not (root / ".nojekyll").is_file():
        errors.append("Pages root is missing .nojekyll")

    for route, label in ROUTES.items():
        entry_point = root / route.strip("/") / "index.html"
        try:
            html = entry_point.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            errors.append(f"{route}: cannot read its index.html ({error})")
            continue

        notice = LegacyNotice()
        notice.feed(html)
        notice.close()
        if not " ".join("".join(notice.text).split()).startswith(label):
            errors.append(f"{route}: missing notice label {label!r}")
        for destination in DESTINATIONS:
            if destination not in notice.links:
                errors.append(f"{route}: notice is missing a link to {destination}")

    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    print("Verified /, /hermes/, and /voxelbox-org/ with both current-site links.")


if __name__ == "__main__":
    main()
