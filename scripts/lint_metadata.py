#!/usr/bin/env python3
"""Lint metadata tags, credits, and header conventions across Re:shoka .tmd files."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = REPO_ROOT / "docs"
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from generate_credits_index import parse_credit_value  # noqa: E402
from song_markdown.catalog import COLLECTIONS_ORDER  # noqa: E402
from song_markdown.tmd_parser import CREDIT_RE, TAG_RE, parse_metadata  # noqa: E402

REQUIRED_TAG_NS = (
    "collection",
    "volume",
    "source",
    "source_page",
    "provenance",
    "evidence",
    "version",
    "origin",
    "theme",
)

ALLOWED_COLLECTIONS = {slug for slug, _ in COLLECTIONS_ORDER}

ALLOWED_VALUES: dict[str, set[str]] = {
    "collection": ALLOWED_COLLECTIONS,
    "provenance": {
        "printed_text",
        "manuscript_copy",
        "printed_insertion",
        "printed_sheet",
    },
    "evidence": {
        "scan_verified",
        "editorial",
        "accompaniment",
    },
    "version": {
        "source_transcription",
    },
    "origin": {
        "monbusho",
        "meiji_textbook",
        "western_melody",
        "taisho_showa_mainland",
        "taiwan_official",
        "taiwan_teacher",
        "taiwan_contest_1933",
        "taiwan_contest_1935",
        "traditional_east_asian",
        "unidentified",
    },
    "theme": {
        "nature",
        "animal",
        "plant",
        "seasons",
        "weather",
        "time_of_day",
        "water",
        "landscape",
        "place",
        "travel",
        "folklore",
        "sport",
        "festival",
        "music",
        "history",
        "military",
        "imperial",
        "ceremonial",
        "school_life",
        "family",
        "friendship",
        "community",
        "work",
        "transport",
        "technology",
        "emotion",
        "religion",
        "food",
    },
    "orthography": {
        "historical_kana",
        "katakana",
    },
}

ENGLISH_CREDIT_RE = re.compile(r"^(?:composer|lyricist|arranger)\s*:", re.IGNORECASE)
VOCAL_TRACK_RE = re.compile(r"^\s*[A-Za-z0-9_]+:Vocal@", re.M)


def iter_main_tmds(targets: list[Path]) -> list[Path]:
    files: list[Path] = []
    for t in targets:
        if t.is_file() and t.suffix == ".tmd":
            files.append(t)
        elif t.is_dir():
            for p in sorted(t.rglob("*.tmd")):
                if (
                    p.name.endswith("_piano.tmd")
                    or "recreations" in p.parts
                    or "fun" in p.parts
                ):
                    continue
                files.append(p)
    return files


def lint_file(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    header = text.split("{", 1)[0]
    rel = path.relative_to(REPO_ROOT).as_posix()
    col_dir = path.relative_to(DOCS_ROOT).parts[0] if DOCS_ROOT in path.parents else ""

    tags_by_ns: dict[str, list[str]] = defaultdict(list)
    malformed_tags: list[str] = []

    for line in header.splitlines():
        m = CREDIT_RE.match(line)
        if not m:
            continue
        val = m.group(1).strip()
        if val.startswith("tag:"):
            if not TAG_RE.match(val):
                malformed_tags.append(val)
                continue
            body = val[4:].strip()
            ns, tag_val = body.split(":", 1)
            tags_by_ns[ns].append(tag_val)

    missing_ns = [ns for ns in REQUIRED_TAG_NS if ns not in tags_by_ns]
    invalid_tags: list[str] = []
    for ns, vals in tags_by_ns.items():
        allowed = ALLOWED_VALUES.get(ns)
        if allowed is not None:
            for v in vals:
                if v not in allowed:
                    invalid_tags.append(f"{ns}:{v}")

    _, credits, sources, _ = parse_metadata(text)
    unparsed_credits: list[str] = []
    english_credits: list[str] = []
    for c in credits:
        if ENGLISH_CREDIT_RE.match(c):
            english_credits.append(c)
        if not parse_credit_value(c):
            unparsed_credits.append(c)

    # Check if any source line looks like a credit that slipped past tmd_parser
    suspicious_sources: list[str] = []
    for s in sources:
        if parse_credit_value(s):
            suspicious_sources.append(s)

    uses_vocal_track = bool(VOCAL_TRACK_RE.search(text))

    return {
        "file": rel,
        "collection_dir": col_dir,
        "missing_ns": missing_ns,
        "malformed_tags": malformed_tags,
        "invalid_tags": invalid_tags,
        "unparsed_credits": unparsed_credits,
        "english_credits": english_credits,
        "suspicious_sources": suspicious_sources,
        "uses_vocal_track": uses_vocal_track,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("paths", nargs="*", help="Files or directories to lint (default: docs/)")
    ap.add_argument("--strict", action="store_true", help="Exit non-zero if any issues are found")
    ap.add_argument("--json", action="store_true", help="Output full JSON report")
    ap.add_argument("--samples", type=int, default=10, help="Max sample lines per category")
    args = ap.parse_args()

    targets = [Path(p).resolve() for p in args.paths] if args.paths else [DOCS_ROOT]
    files = iter_main_tmds(targets)
    results = [lint_file(p) for p in files]

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0

    missing_ns_counter: Counter[str] = Counter()
    missing_by_col: dict[str, Counter[str]] = defaultdict(Counter)
    invalid_tag_counter: Counter[str] = Counter()
    invalid_tag_samples: dict[str, list[str]] = defaultdict(list)
    malformed_samples: list[tuple[str, str]] = []
    unparsed_credit_samples: list[tuple[str, str]] = []
    english_credit_files: list[str] = []
    suspicious_source_samples: list[tuple[str, str]] = []
    vocal_track_files: list[str] = []

    clean_count = 0
    for r in results:
        has_issue = False
        f = str(r["file"])
        col = str(r["collection_dir"])
        for ns in r["missing_ns"]:  # type: ignore[union-attr]
            missing_ns_counter[ns] += 1
            missing_by_col[col][ns] += 1
            has_issue = True
        for t in r["invalid_tags"]:  # type: ignore[union-attr]
            invalid_tag_counter[t] += 1
            if len(invalid_tag_samples[t]) < 3:
                invalid_tag_samples[t].append(f)
            has_issue = True
        for mt in r["malformed_tags"]:  # type: ignore[union-attr]
            malformed_samples.append((f, mt))
            has_issue = True
        for uc in r["unparsed_credits"]:  # type: ignore[union-attr]
            unparsed_credit_samples.append((f, uc))
            has_issue = True
        if r["english_credits"]:
            english_credit_files.append(f)
        for ss in r["suspicious_sources"]:  # type: ignore[union-attr]
            suspicious_source_samples.append((f, ss))
            has_issue = True
        if r["uses_vocal_track"]:
            vocal_track_files.append(f)
            has_issue = True
        if not has_issue:
            clean_count += 1

    print(f"=== Re:shoka Metadata Lint Report ({len(files)} main .tmd files) ===")
    print(f"Fully clean (excluding style-only English credits): {clean_count}/{len(files)}\n")

    print("1. Missing required tag namespaces:")
    if missing_ns_counter:
        for ns, cnt in missing_ns_counter.most_common():
            print(f"   - {ns}: {cnt} files")
        print("   By collection (top):")
        for col, cnts in sorted(missing_by_col.items(), key=lambda kv: -sum(kv[1].values())):
            detail = ", ".join(f"{k}={v}" for k, v in cnts.most_common(5))
            print(f"     * {col}: {detail}")
    else:
        print("   (none)")

    print(f"\n2. Invalid / non-whitelisted tag values ({sum(invalid_tag_counter.values())} occurrences, {len(invalid_tag_counter)} distinct):")
    for tag, cnt in invalid_tag_counter.most_common(25):
        ex = ", ".join(invalid_tag_samples[tag])
        print(f"   - {tag} ({cnt}): e.g. {ex}")

    print(f"\n3. Malformed tag lines ({len(malformed_samples)}):")
    for f, mt in malformed_samples[: args.samples]:
        print(f"   - {f}: {mt}")

    print(f"\n4. Credits classified by tmd_parser but UNPARSED by generate_credits_index ({len(unparsed_credit_samples)}):")
    for f, uc in unparsed_credit_samples[: args.samples]:
        print(f"   - {f}: {uc}")

    print(f"\n5. Source lines that look like credits ({len(suspicious_source_samples)}):")
    for f, ss in suspicious_source_samples[: args.samples]:
        print(f"   - {f}: {ss}")

    print(f"\n6. Files using English credit keys (composer:/lyricist:/arranger:): {len(english_credit_files)}")

    print(f"\n7. Files using :Vocal@ track instead of :Piano@: {len(vocal_track_files)}")
    for f in vocal_track_files[: args.samples]:
        print(f"   - {f}")

    total_hard_issues = (
        sum(missing_ns_counter.values())
        + sum(invalid_tag_counter.values())
        + len(malformed_samples)
        + len(unparsed_credit_samples)
        + len(suspicious_source_samples)
        + len(vocal_track_files)
    )
    return 1 if (args.strict and total_hard_issues > 0) else 0


if __name__ == "__main__":
    raise SystemExit(main())
