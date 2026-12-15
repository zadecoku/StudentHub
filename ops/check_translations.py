"""Fail when an interface translation is missing or fuzzy (NFR-I18N-01).

Usage: python ops/check_translations.py [path/to/django.po ...]
Run `python manage.py makemessages -l sq` first so new strings are included.
"""

import re
import sys
from pathlib import Path

DEFAULT_CATALOGUES = [Path("locale/sq/LC_MESSAGES/django.po")]
_ENTRY = re.compile(r'^msgid ((?:".*"\n)+)^msgstr ((?:".*"\n)+)', re.MULTILINE)
_QUOTED = re.compile(r'"((?:[^"\\]|\\.)*)"')


def _joined(lines: str) -> str:
    return "".join(_QUOTED.findall(lines))


def find_problems(catalogue: Path) -> list[str]:
    problems: list[str] = []
    for block in catalogue.read_text(encoding="utf-8").split("\n\n"):
        match = _ENTRY.search(block + "\n")
        if not match:
            continue
        msgid = _joined(match.group(1))
        if msgid == "":
            continue
        if "#, fuzzy" in block:
            problems.append(f"fuzzy: {msgid}")
        elif _joined(match.group(2)) == "":
            problems.append(f"untranslated: {msgid}")
    return problems


def main(paths: list[str]) -> int:
    catalogues = [Path(p) for p in paths] or DEFAULT_CATALOGUES
    failures = 0
    for catalogue in catalogues:
        for problem in find_problems(catalogue):
            print(f"{catalogue}: {problem}")
            failures += 1
    if failures:
        print(f"{failures} translation problem(s) found.")
        return 1
    print("All interface text is translated.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
