#!/usr/bin/env python3
"""Check required catalog fields and duplicate URLs without evaluating entries."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
CATEGORIES = ROOT / "categories"
REQUIRED = (
    "**What it is:**",
    "**Agent task:**",
    "**Interface:**",
    "**Environment:**",
    "**Success check:**",
    "**Reset:**",
    "**Requirements:**",
    "**License:**",
    "**Links:**",
    "**Last checked:**",
)
URL_RE = re.compile(r"https?://[^\s)>]+")
DATE_RE = re.compile(r"\*\*Last checked:\*\* \d{4}-\d{2}-\d{2}\.")


def main() -> int:
    errors = []
    seen_urls = {}
    files = sorted(CATEGORIES.glob("*.md"))

    for path in files:
        text = path.read_text(encoding="utf-8")
        for line_number, line in enumerate(text.splitlines(), start=1):
            for raw_url in URL_RE.findall(line):
                url = raw_url.rstrip(".,;:")
                if url in seen_urls:
                    errors.append(
                        f"{path.relative_to(ROOT)}:{line_number}: duplicate URL "
                        f"{url} (first used in {seen_urls[url]})"
                    )
                else:
                    seen_urls[url] = f"{path.relative_to(ROOT)}:{line_number}"

        lines = text.splitlines()
        headings = [
            index for index, line in enumerate(lines) if line.startswith("### ")
        ]
        for position, start in enumerate(headings):
            end = headings[position + 1] if position + 1 < len(headings) else len(lines)
            block = "\n".join(lines[start:end])
            name = lines[start][4:].strip()
            missing = [field for field in REQUIRED if field not in block]
            if missing:
                errors.append(
                    f"{path.relative_to(ROOT)}: entry '{name}' is missing "
                    + ", ".join(missing)
                )
            if not DATE_RE.search(block):
                errors.append(
                    f"{path.relative_to(ROOT)}: entry '{name}' needs "
                    "'**Last checked:** YYYY-MM-DD.'"
                )

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Catalog checks passed for {len(files)} category file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
