#!/usr/bin/env python3
"""Gives each cask and formula its newest version and the hashes of its files.

    ./update.py

Their addresses tell where to look: `/releases/download/canary/` is the release with the tag `canary`, and
`/releases/download/v#{version}/` the one that GitHub marks as the latest. Needs gh.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

URL = re.compile(r'^ *url "https://github\.com/(jolteditor/[^/]+)/releases/download/([^/]+)/([^"]+)"', re.M)
VERSION = re.compile(r'^( *version ")([^"]+)(")', re.M)
HASH = re.compile(r'^( *sha256 ")([^"]+)(")', re.M)


def files_of(repository, tag):
    """The files of a release with their hashes, or None if there is no such release."""
    path = f"repos/{repository}/releases/" + ("latest" if "#{version}" in tag else f"tags/{tag}")
    found = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if found.returncode:
        if "HTTP 404" in found.stderr:
            return None
        sys.exit(f"{path}: {found.stderr}")
    pages = subprocess.run(["gh", "api", "--paginate", f"repos/{repository}/releases/{json.loads(found.stdout)['id']}/assets?per_page=100",
                            "--jq", '.[] | select(.state == "uploaded") | [.name, .digest] | @json'],
                           check=True, capture_output=True, text=True).stdout
    return dict(json.loads(line) for line in pages.splitlines())


def versions(files, name):
    """The versions that there are of a file whose name has `#{version}` in it."""
    before, after = name.split("#{version}")
    pattern = re.compile(re.escape(before) + r"(\d+\.\d+\.\d+(?:-canary\.\d+)?)" + re.escape(after))
    return {match[1] for file in files if (match := pattern.fullmatch(file))}


def order(version):
    # One without a number of canary's comes after those that have one.
    numbers = [int(number) for number in re.findall(r"\d+", version)]
    return numbers if len(numbers) == 4 else [*numbers, sys.maxsize]


def update(text, files_of):
    """The text of a cask or formula with the newest version that has all of its files."""
    urls = URL.findall(text)
    if not urls or len(urls) != len(HASH.findall(text)) or len(VERSION.findall(text)) != 1:
        raise ValueError("it needs one version, and as many hashes as addresses")
    found = [files_of(repository, tag) or {} for repository, tag, _ in urls]
    common = set.intersection(*(versions(files, name) for files, (_, _, name) in zip(found, urls)))
    if not common:
        raise ValueError("no version has all of its files")
    newest = max(common, key=order)
    hashes = iter(files[name.replace("#{version}", newest)].removeprefix("sha256:") for files, (_, _, name) in zip(found, urls))
    text = VERSION.sub(lambda match: match[1] + newest + match[3], text)
    return HASH.sub(lambda match: match[1] + next(hashes) + match[3], text), newest


def main():
    here = Path(__file__).resolve().parent
    failed = False
    for path in sorted([*here.glob("Casks/*.rb"), *here.glob("Formula/*.rb")]):
        try:
            old = path.read_text()
            text, version = update(old, files_of)
        except ValueError as error:
            print(f"{path.stem}: {error}", file=sys.stderr)
            failed = True
            continue
        path.write_text(text)
        print(f"{path.stem}: {version}" + ("" if text == old else ", which is new"))
    sys.exit(failed)


if __name__ == "__main__":
    main()
