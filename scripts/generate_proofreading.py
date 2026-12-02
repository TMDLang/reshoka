#!/usr/bin/env python3
"""Update docs/proofreading.md across all collections while preserving manual checkmarks & notes."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import re
import subprocess
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = REPO_ROOT / "docs"
PROOFREADING_MD = DOCS_ROOT / "proofreading.md"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
from song_markdown.catalog import (  # noqa: E402
    COLLECTIONS_ORDER,
    COLLECTION_TITLES,
    get_volume_nav_title,
    get_volume_title,
    resolve_col_and_vol,
)
from song_markdown.site_nav import _format_song_nav_prefix  # noqa: E402
from song_markdown.tmd_parser import parse_metadata  # noqa: E402
from song_markdown.utils import choose_main_tmd, natural_sort_key  # noqa: E402

EXISTING_LINE_RE = re.compile(
    r"^- \[(x| )\] \*\*.*?\*\*.*?\[單曲頁\]\(([^)]+)\)(.*)$"
)


def parse_existing_proofreading(path: Path) -> dict[str, tuple[bool, str]]:
    """Return md_rel_path -> (was_checked, trailing_note_after_links)."""
    if not path.exists():
        return {}
    preserved: dict[str, tuple[bool, str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = EXISTING_LINE_RE.match(line.strip())
        if not m:
            continue
        checked = m.group(1) == "x"
        md_rel = m.group(2).strip()
        tail = m.group(3)
        # Extract any manual note after the last `)` (e.g., " — 已修正（`9db580a7`）")
        note = ""
        last_paren = tail.rfind(")")
        after_links = tail[last_paren + 1 :] if last_paren >= 0 else tail
        after_links = after_links.strip()
        if after_links.startswith("—"):
            note = after_links.lstrip("—").strip()
        preserved[md_rel] = (checked, note)
    return preserved


def find_ai_proofread_commit(col: str, vol: str, main_tmd: Path) -> str | None:
    """Return short commit SHA if this .tmd has a post-creation musical/lyric proofread edit."""
    if col == "shokacho" and vol == "vol_10":
        return "983c4f2ac"
    rel = main_tmd.relative_to(REPO_ROOT).as_posix()
    commits = subprocess.check_output(
        ["git", "log", "--format=%h %s", "--", rel],
        cwd=REPO_ROOT,
        text=True,
    ).strip().splitlines()
    if len(commits) <= 1:
        return None
    later = [
        c
        for c in commits[:-1]
        if not any(
            skip in c.lower()
            for skip in ("normalize tags", "complete metadata tags", "modernize piano tmd")
        )
    ]
    for c in later:
        sha = c.split()[0]
        diff = subprocess.check_output(
            ["git", "show", "--format=", sha, "--", rel],
            cwd=REPO_ROOT,
            text=True,
        )
        if any(
            (ln.startswith("+") or ln.startswith("-"))
            and not ln.startswith("+++")
            and not ln.startswith("---")
            and ("|" in ln or "?=" in ln or "!=" in ln or "<" in ln)
            for ln in diff.splitlines()
        ):
            return sha
    return None


def main() -> int:
    existing = parse_existing_proofreading(PROOFREADING_MD)

    # Discover all song folders grouped by (col, vol)
    by_col_vol: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for p in sorted(DOCS_ROOT.rglob("*.tmd"), key=lambda x: natural_sort_key(str(x))):
        if p.name.endswith("_piano.tmd") or "recreations" in p.parts or "fun" in p.parts:
            continue
        folder = p.parent
        if choose_main_tmd(folder) != p:
            continue
        col, vol = resolve_col_and_vol(folder)
        text = p.read_text(encoding="utf-8")
        title, _, _, score_info = parse_metadata(text)
        md_rel = (folder / "index.md").relative_to(DOCS_ROOT).as_posix()
        main_rel = p.relative_to(DOCS_ROOT).as_posix()
        pianos = sorted(folder.glob("*_piano.tmd"))
        piano_rel = pianos[0].relative_to(DOCS_ROOT).as_posix() if pianos else ""

        scan_verified = "evidence:scan_verified" in text
        prev_checked, prev_note = existing.get(md_rel, (False, ""))
        checked = prev_checked or scan_verified
        note = prev_note
        if not checked:
            ai_sha = find_ai_proofread_commit(col, vol, p)
            if ai_sha:
                checked = True
                if not note:
                    note = f"AI 複核（`{ai_sha}`）"
        elif not note and scan_verified and not prev_checked:
            note = "scan_verified"

        by_col_vol[(col, vol)].append(
            {
                "folder_name": folder.name,
                "prefix": _format_song_nav_prefix(col, folder.name),
                "title": title,
                "key": score_info.get("key", "?"),
                "meter": score_info.get("meter", "?"),
                "md_rel": md_rel,
                "main_rel": main_rel,
                "piano_rel": piano_rel,
                "checked": checked,
                "note": note,
            }
        )

    # Order collections & volumes using COLLECTIONS_ORDER
    ordered_col_vols: list[tuple[str, str]] = []
    seen_cols: set[str] = set()
    for col, _ in COLLECTIONS_ORDER:
        vols = sorted(
            [v for (c, v) in by_col_vol if c == col],
            key=natural_sort_key,
        )
        for v in vols:
            ordered_col_vols.append((col, v))
        if vols:
            seen_cols.add(col)
    # Include any collection not yet in COLLECTIONS_ORDER
    for col, v in sorted(by_col_vol.keys(), key=lambda kv: (kv[0], natural_sort_key(kv[1]))):
        if col not in seen_cols:
            ordered_col_vols.append((col, v))

    total_vols = len(ordered_col_vols)
    total_songs = sum(len(by_col_vol[k]) for k in ordered_col_vols)
    total_checked = sum(
        sum(1 for s in by_col_vol[k] if s["checked"]) for k in ordered_col_vols
    )
    overall_pct = (total_checked / total_songs * 100) if total_songs else 0.0

    lines: list[str] = [
        "# 人工校對進度紀錄（Proofreading Checklist）",
        "",
        f"本頁追蹤全站 **{total_vols} 冊、{total_songs:,} 首**歷史曲目之校對進度（目前已校對 **{total_checked:,} / {total_songs:,}** 首，完成率 **{overall_pct:.1f}%**；由 `scripts/generate_proofreading.py` 同步 `.tmd` `evidence:scan_verified` 與既有人工紀錄產生）。",
        "",
        "## 校對檢核要點",
        "",
        "每首曲目完成校對並勾選 `- [x]` 前，建議確認以下項目：",
        "",
        "1. **調號、拍號與速度**：核對原書掃描頁的調號（`?=`）、拍號（`<...>`）與速度標示（`!=`）。",
        "2. **主旋律音高與節奏時值**：對照原書簡譜／五線譜與頁面渲染出的 ABC 五線譜，確認有無音高誤判、附點遺漏、連音線或休止符時值錯誤。",
        "3. **小節數與結構**：透過 `tmd check` 與 `audit_score.py` 確認小節數、弱起拍（Pickup）及反覆記號與原譜一致。",
        "4. **歌詞與歷史假名**：確認日文片假名／平假名／漢字與歷史假名遣轉錄無誤。",
        "5. **鋼琴伴奏與音訊試聽**：確認 `*_piano.tmd` 伴奏聲部與主旋律和聲協調、無多餘重複播放或拍數錯位，並更新 `.abc` 與 `.mp3`。",
        "",
        "## 各冊校對進度總表",
        "",
        "| 叢書 | 冊別 | 已校對 | 總曲數 | 進度 |",
        "| :--- | :--- | ---: | ---: | ---: |",
    ]

    for col, vol in ordered_col_vols:
        songs = by_col_vol[(col, vol)]
        done = sum(1 for s in songs if s["checked"])
        pct = round(done / len(songs) * 100) if songs else 0
        col_title = COLLECTION_TITLES.get(col, col)
        vol_nav = get_volume_nav_title(col, vol)
        anchor = f"{col}_{vol}" if vol != col else col
        lines.append(
            f"| {col_title} | [{vol_nav}](#{anchor}) | {done} | {len(songs)} | {pct}% |"
        )

    lines.append(
        f"| **合計** | **全 {total_vols} 冊** | **{total_checked:,}** | **{total_songs:,}** | **{overall_pct:.1f}%** |"
    )
    lines.extend(["", "---", ""])

    current_col: str | None = None
    for col, vol in ordered_col_vols:
        songs = by_col_vol[(col, vol)]
        done = sum(1 for s in songs if s["checked"])
        col_title = COLLECTION_TITLES.get(col, col)
        if col != current_col:
            lines.extend([f"## {col_title}", ""])
            current_col = col
        vol_title = get_volume_title(col, vol)
        anchor = f"{col}_{vol}" if vol != col else col
        lines.extend([f"### {vol_title}（{done} / {len(songs)} 首） {{#{anchor}}}", ""])
        for s in songs:
            mark = "x" if s["checked"] else " "
            links = [
                f"[單曲頁]({s['md_rel']})",
                f"[主譜 TMD]({s['main_rel']})",
            ]
            if s["piano_rel"]:
                links.append(f"[伴奏 TMD]({s['piano_rel']})")
            note_suffix = f" — {s['note']}" if s["note"] else ""
            lines.append(
                f"- [{mark}] **{s['prefix']} {s['title']}**（`{s['key']}` / `{s['meter']}`）— "
                + " · ".join(links)
                + note_suffix
            )
        lines.append("")

    PROOFREADING_MD.write_text("\n".join(lines), encoding="utf-8")
    print(
        f"Updated {PROOFREADING_MD.relative_to(REPO_ROOT)}: "
        f"{total_vols} volumes, {total_checked}/{total_songs} songs ({overall_pct:.1f}%)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
