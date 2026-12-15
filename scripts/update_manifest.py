#!/usr/bin/env python3
"""Auto-update bucket/bsdtar.json from the latest GitHub Release.

Data source (no GitHub API, so no rate-limit dependency):
  * latest tag  -> redirect of /releases/latest
  * asset names -> expanded_assets/<tag> HTML fragment

Safety:
  * Only `version` and `architecture.64bit.hash` are rewritten. The `url`
    and `extract_dir` fields keep Scoop's `$version` template.
  * The expected asset is `bsdtar-<tag>-win64.zip` (ASSET_TEMPLATE). If it is
    absent from the release, the script exits 1 WITHOUT writing anything, so a
    renamed/missing asset can never produce a wrong manifest.

Usage:
  python3 scripts/update_manifest.py            # use latest non-prerelease release
  python3 scripts/update_manifest.py 3.9.0.0    # force a specific tag (manual/test)
"""

import hashlib
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

OWNER = "kulkutie"
REPO = "bsdtar-win64-precompiled"
MANIFEST = Path(__file__).resolve().parent.parent / "bucket" / "bsdtar.json"
ASSET_TEMPLATE = "bsdtar-{tag}-win64.zip"
UA = "scoop-bucket-auto-update/1.0"
TAG_RE = re.compile(r"[A-Za-z0-9._-]+")


def http_get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()


def latest_tag() -> str:
    req = urllib.request.Request(
        f"https://github.com/{OWNER}/{REPO}/releases/latest",
        headers={"User-Agent": UA},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        final_url = resp.geturl()
    m = re.search(r"/releases/tag/([^/?#]+)", final_url)
    if not m:
        raise RuntimeError(f"cannot parse latest tag from {final_url}")
    return urllib.parse.unquote(m.group(1))


def release_assets(tag: str) -> list[str]:
    html = http_get(
        f"https://github.com/{OWNER}/{REPO}/releases/expanded_assets/{tag}"
    ).decode("utf-8", "replace")
    found = re.findall(
        r"/releases/download/" + re.escape(tag) + r"/([^\"#?]+)", html
    )
    assets: list[str] = []
    for name in found:
        name = urllib.parse.unquote(name)
        if name not in assets:
            assets.append(name)
    return assets


def sha256_of(url: str) -> str:
    digest = hashlib.sha256()
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=300) as resp:
        while True:
            chunk = resp.read(1 << 20)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    tag = sys.argv[1].strip() if len(sys.argv) > 1 else latest_tag()
    if not TAG_RE.fullmatch(tag):
        print(f"invalid tag: {tag!r}", file=sys.stderr)
        return 2

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    current = str(data.get("version", ""))
    print(f"manifest version : {current}")
    print(f"target tag       : {tag}")

    if tag == current:
        print("already up to date; no change.")
        return 0

    expected = ASSET_TEMPLATE.format(tag=tag)
    assets = release_assets(tag)
    print(f"assets in release: {assets}")

    if expected not in assets:
        print(
            f"ERROR: expected asset {expected!r} not found in release {tag}.\n"
            f"Found assets: {assets}\n"
            f"Refusing to guess. Update ASSET_TEMPLATE in "
            f"scripts/update_manifest.py if the naming convention changed.",
            file=sys.stderr,
        )
        return 1

    url = (
        f"https://github.com/{OWNER}/{REPO}/releases/download/{tag}/{expected}"
    )
    print(f"downloading      : {url}")
    digest = sha256_of(url)
    print(f"sha256           : {digest}")

    data["version"] = tag
    data["architecture"]["64bit"]["hash"] = f"sha256:{digest}"

    MANIFEST.write_text(
        json.dumps(data, indent=4, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"updated {MANIFEST}: {current} -> {tag}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
