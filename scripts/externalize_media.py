#!/usr/bin/env python3
"""Rewrite built HTML media references to an external object-storage URL."""

from __future__ import annotations

import argparse
import posixpath
import re
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, urlunsplit


DEFAULT_SITE_URL = "https://tmdlang.github.io/reshoka/"
MEDIA_EXTENSIONS = {".jpg", ".jpeg", ".png", ".mp3", ".wav", ".mid", ".pdf"}
ATTRIBUTE_RE = re.compile(
    r"(?P<prefix>\b(?:src|href|content)\s*=\s*[\"'])(?P<url>[^\"']+)(?P<suffix>[\"'])",
    re.IGNORECASE,
)
JSON_MEDIA_RE = re.compile(
    r'(?P<prefix>"(?:contentUrl|image)"\s*:\s*")(?P<url>[^"]+)(?P<suffix>")',
    re.IGNORECASE,
)


def resolve_media_relative(url: str, html_directory: str, site_url: str) -> str | None:
    parsed = urlsplit(url)
    if not parsed.path:
        return None
    if Path(unquote(parsed.path)).suffix.lower() not in MEDIA_EXTENSIONS:
        return None

    if parsed.scheme or parsed.netloc:
        site_parsed = urlsplit(site_url)
        if (
            parsed.scheme.lower() != site_parsed.scheme.lower()
            or parsed.netloc.lower() != site_parsed.netloc.lower()
        ):
            return None
        site_prefix = site_parsed.path.rstrip("/") + "/"
        if not parsed.path.startswith(site_prefix):
            return None
        decoded_path = unquote(parsed.path[len(site_prefix) :])
        return posixpath.normpath(decoded_path).lstrip("/")

    decoded_path = unquote(parsed.path)
    normalized = posixpath.normpath(posixpath.join(html_directory, decoded_path)).lstrip("/")
    if normalized in {"", "."} or normalized.startswith("../") or normalized == "..":
        return None
    return normalized


def rewrite_html(
    html_path: Path,
    site_root: Path,
    media_root: Path | None,
    base_url: str,
    site_url: str = DEFAULT_SITE_URL,
) -> bool:
    html_relative = html_path.relative_to(site_root).as_posix()
    html_directory = posixpath.dirname(html_relative)
    changed = False

    def replace(match: re.Match[str]) -> str:
        nonlocal changed
        original_url = match.group("url")
        media_relative = resolve_media_relative(original_url, html_directory, site_url)
        if not media_relative:
            return match.group(0)

        rel_path = Path(*media_relative.split("/"))
        if media_root is not None:
            if not (media_root / rel_path).is_file():
                return match.group(0)
        elif (site_root / rel_path).is_file():
            # Keep media files actually bundled into the built site (e.g. theme favicon.png).
            return match.group(0)

        parsed = urlsplit(original_url)
        external_path = "/".join(
            quote(part, safe="-._~") for part in media_relative.split("/")
        )
        external_url = f"{base_url.rstrip('/')}/{external_path}"
        external_url = urlunsplit(
            ("", "", external_url, parsed.query, parsed.fragment)
        )
        changed = True
        return f"{match.group('prefix')}{external_url}{match.group('suffix')}"

    original = html_path.read_text(encoding="utf-8")
    rewritten = ATTRIBUTE_RE.sub(replace, original)
    rewritten = JSON_MEDIA_RE.sub(replace, rewritten)
    if changed:
        html_path.write_text(rewritten, encoding="utf-8")
    return changed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--media-root", type=Path, default=None)
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--site-url", default=DEFAULT_SITE_URL)
    args = parser.parse_args()

    rewritten_count = 0
    for html_path in args.site.rglob("*.html"):
        if rewrite_html(
            html_path, args.site, args.media_root, args.base_url, args.site_url
        ):
            rewritten_count += 1

    print(f"Externalized media references in {rewritten_count} HTML files")


if __name__ == "__main__":
    main()
