#!/usr/bin/env python3
"""Generate visual comparison between 公學校唱歌 (1934-1942) and 教育所用唱歌教材集 (1935)."""

from __future__ import annotations

from collections import Counter, defaultdict
import html
import json
from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = REPO_ROOT / "docs"
OUTPUT_PATH = DOCS_ROOT / "kyoyusho_shoka_1935" / "kogakko_comparison.md"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
from song_markdown.tmd_parser import parse_metadata  # noqa: E402
from song_markdown.utils import choose_main_tmd, natural_sort_key  # noqa: E402

ICHIJO_AKAO_RE = re.compile(r"一條[愼慎]三郎|宮島[愼慎]三郎|赤尾寅吉")

CATEGORIES: list[tuple[str, str]] = [
    ("文部省唱歌", "#2563EB"),
    ("1933年徵稿", "#D97706"),
    ("1929臺灣之歌", "#059669"),
    ("大正唱歌", "#7C3AED"),
    ("一條慎三郎＋赤尾創作", "#DC2626"),
    ("明治教科書", "#0891B2"),
    ("西洋曲", "#DB2777"),
    ("總督府他作", "#65A30D"),
    ("待考", "#94A3B8"),
]


def load_duplicate_groups() -> tuple[dict[str, str], dict[str, set[str]]]:
    dup_data = json.loads((DOCS_ROOT / "duplicate_songs.json").read_text(encoding="utf-8"))
    md_to_group: dict[str, str] = {}
    group_to_mds: dict[str, set[str]] = defaultdict(set)
    for g in dup_data.get("duplicate_groups", []):
        gid = str(g["id"])
        for e in g.get("entries", []):
            md = str(e["md_file"])
            md_to_group[md] = gid
            group_to_mds[gid].add(md)
    return md_to_group, group_to_mds


def load_collection_songs(col: str, md_to_group: dict[str, str]) -> list[dict]:
    col_dir = DOCS_ROOT / col
    folders = sorted(
        {
            p.parent
            for p in col_dir.rglob("*.tmd")
            if not p.name.endswith("_piano.tmd") and "recreations" not in p.parts
        },
        key=lambda d: natural_sort_key(str(d)),
    )
    songs: list[dict] = []
    for folder in folders:
        main_tmd = choose_main_tmd(folder)
        text = main_tmd.read_text(encoding="utf-8")
        header = text.split("{", 1)[0]
        title, credits, sources, _ = parse_metadata(text)
        origins = set(re.findall(r"tag:\s*origin:([a-z0-9_]+)", header))
        rel_md = (folder / "index.md").relative_to(DOCS_ROOT).as_posix()
        songs.append(
            {
                "col": col,
                "folder": folder.relative_to(DOCS_ROOT).as_posix(),
                "md": rel_md,
                "title": title,
                "credits": credits,
                "sources": sources,
                "origins": origins,
                "gid": md_to_group.get(rel_md),
            }
        )
    return songs


def classify_song(
    song: dict,
    tnu_gids: set[str],
    jinjo_gids: set[str],
    taisho_gids: set[str],
) -> tuple[str, list[str]]:
    """Return (primary_exclusive_category, all_matching_categories)."""
    origins: set[str] = song["origins"]
    gid = song["gid"]
    credit_str = " ".join(song["credits"])

    matched: list[str] = []
    if "taiwan_contest_1933" in origins:
        matched.append("1933年徵稿")
    if gid in tnu_gids:
        matched.append("1929臺灣之歌")
    if ICHIJO_AKAO_RE.search(credit_str):
        matched.append("一條慎三郎＋赤尾創作")
    if "monbusho" in origins or gid in jinjo_gids:
        matched.append("文部省唱歌")
    if "taisho_showa_mainland" in origins or gid in taisho_gids:
        matched.append("大正唱歌")
    if "meiji_textbook" in origins:
        matched.append("明治教科書")
    if "western_melody" in origins:
        matched.append("西洋曲")
    if ("taiwan_official" in origins or "taiwan_teacher" in origins) and not any(
        c in matched for c in ("1933年徵稿", "1929臺灣之歌", "一條慎三郎＋赤尾創作")
    ):
        matched.append("總督府他作")

    if not matched:
        return "待考", ["待考"]
    return matched[0], matched


def svg_overlap_chart(
    kog_total: int,
    kog_shared: int,
    kyo_total: int,
    kyo_shared: int,
    shared_unique_songs: int,
) -> str:
    kog_uniq = kog_total - kog_shared
    kyo_uniq = kyo_total - kyo_shared
    kog_sp = kog_shared / kog_total * 100
    kog_up = kog_uniq / kog_total * 100
    kyo_sp = kyo_shared / kyo_total * 100
    kyo_up = kyo_uniq / kyo_total * 100

    bar_x = 185
    bar_w = 520
    bar_h = 38

    def bar_row(y: int, label: str, total: int, shared: int, uniq: int, sp: float, up: float, uniq_color: str) -> str:
        sw = bar_w * (shared / total)
        uw = bar_w - sw
        return f"""
  <text x="{bar_x - 14}" y="{y + 16}" text-anchor="end" font-size="13.5" font-weight="600" fill="currentColor">{html.escape(label)}</text>
  <text x="{bar_x - 14}" y="{y + 32}" text-anchor="end" font-size="11.5" fill="currentColor" opacity="0.7">共 {total} 首</text>
  <rect x="{bar_x}" y="{y}" width="{sw:.1f}" height="{bar_h}" rx="4" fill="#0D9488"/>
  <rect x="{bar_x + sw:.1f}" y="{y}" width="{uw:.1f}" height="{bar_h}" rx="4" fill="{uniq_color}"/>
  <text x="{bar_x + sw / 2:.1f}" y="{y + 23}" text-anchor="middle" font-size="12" font-weight="600" fill="#FFFFFF">{shared} ({sp:.1f}%)</text>
  <text x="{bar_x + sw + uw / 2:.1f}" y="{y + 23}" text-anchor="middle" font-size="12.5" font-weight="600" fill="#FFFFFF">獨有 {uniq} 首 ({up:.1f}%)</text>"""

    union_total = kog_total + kyo_total - shared_unique_songs
    jaccard = shared_unique_songs / union_total * 100

    return f"""<svg viewBox="0 0 740 205" width="100%" role="img" aria-label="公學校唱歌與教育所用唱歌教材集重複與不重複歌曲比例圖" xmlns="http://www.w3.org/2000/svg" style="max-width:740px;font-family:-apple-system,BlinkMacSystemFont,'Noto Sans TC',sans-serif;">
  <text x="16" y="24" font-size="15" font-weight="700" fill="currentColor">重複與不重複歌曲比例（以曲目數計）</text>
  <rect x="16" y="38" width="12" height="12" rx="2" fill="#0D9488"/>
  <text x="34" y="48" font-size="12" fill="currentColor">兩書重複曲目</text>
  <rect x="132" y="38" width="12" height="12" rx="2" fill="#3B82F6"/>
  <text x="150" y="48" font-size="12" fill="currentColor">《公學校唱歌》獨有</text>
  <rect x="284" y="38" width="12" height="12" rx="2" fill="#8B5CF6"/>
  <text x="302" y="48" font-size="12" fill="currentColor">《教育所用唱歌教材集》獨有</text>
  {bar_row(66, "公學校唱歌 (1934–42)", kog_total, kog_shared, kog_uniq, kog_sp, kog_up, "#3B82F6")}
  {bar_row(120, "教育所用唱歌 (1935)", kyo_total, kyo_shared, kyo_uniq, kyo_sp, kyo_up, "#8B5CF6")}
  <text x="16" y="188" font-size="12" fill="currentColor" opacity="0.8">兩書合計聯集 {union_total} 首獨特曲目，交集 {shared_unique_songs} 首（Jaccard 相似度 {jaccard:.1f}%）；逾八成曲目各自獨立。</text>
</svg>"""


def svg_stacked_categories(rows: list[tuple[str, int, Counter]]) -> str:
    bar_x = 195
    bar_w = 515
    bar_h = 30
    row_gap = 46
    top_y = 94
    svg_h = top_y + len(rows) * row_gap + 24

    legend_parts: list[str] = []
    lx = 16
    ly = 42
    for idx, (cat, color) in enumerate(CATEGORIES):
        if idx == 5:
            lx = 16
            ly = 62
        legend_parts.append(
            f'  <rect x="{lx}" y="{ly - 10}" width="11" height="11" rx="2" fill="{color}"/>'
            f'<text x="{lx + 16}" y="{ly}" font-size="11.5" fill="currentColor">{html.escape(cat)}</text>'
        )
        lx += 16 + len(cat) * 12.2 + 16

    body_parts: list[str] = []
    for i, (label, total, counts) in enumerate(rows):
        y = top_y + i * row_gap
        body_parts.append(
            f'  <text x="{bar_x - 12}" y="{y + 13}" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">{html.escape(label)}</text>'
            f'<text x="{bar_x - 12}" y="{y + 27}" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = {total}</text>'
        )
        cx = float(bar_x)
        for cat, color in CATEGORIES:
            cnt = counts.get(cat, 0)
            if cnt <= 0:
                continue
            pct = cnt / total * 100
            w = bar_w * (cnt / total)
            body_parts.append(
                f'  <rect x="{cx:.1f}" y="{y}" width="{w:.1f}" height="{bar_h}" fill="{color}">'
                f'<title>{html.escape(label)} — {html.escape(cat)}: {cnt} 首 ({pct:.1f}%)</title></rect>'
            )
            if w >= 40:
                body_parts.append(
                    f'  <text x="{cx + w / 2:.1f}" y="{y + 19}" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">{pct:.1f}%</text>'
                )
            cx += w

    return (
        f'<svg viewBox="0 0 740 {svg_h}" width="100%" role="img" aria-label="五大曲源分類 100% 堆疊比例圖" '
        f'xmlns="http://www.w3.org/2000/svg" style="max-width:740px;font-family:-apple-system,BlinkMacSystemFont,\'Noto Sans TC\',sans-serif;">\n'
        f'  <text x="16" y="22" font-size="15" font-weight="700" fill="currentColor">九大曲源分類比例結構（互斥主歸類，100% 堆疊）</text>\n'
        + "\n".join(legend_parts)
        + "\n"
        + "\n".join(body_parts)
        + "\n</svg>"
    )


def svg_grouped_five_categories(
    kog_total: int,
    kog_multi: Counter,
    kyo_total: int,
    kyo_multi: Counter,
) -> str:
    target_cats = [c for c, _ in CATEGORIES]
    left_x = 175
    chart_w = 480
    max_pct = 50.0
    row_h = 44
    top_y = 68
    svg_h = top_y + len(target_cats) * row_h + 28

    parts = [
        f'<svg viewBox="0 0 740 {svg_h}" width="100%" role="img" aria-label="各曲源分類在兩書中的涵蓋比例對比" '
        f'xmlns="http://www.w3.org/2000/svg" style="max-width:740px;font-family:-apple-system,BlinkMacSystemFont,\'Noto Sans TC\',sans-serif;">',
        '  <text x="16" y="22" font-size="15" font-weight="700" fill="currentColor">各曲源分類在兩書中的涵蓋比例對比（含多重來源）</text>',
        '  <rect x="16" y="34" width="12" height="12" rx="2" fill="#3B82F6"/>',
        f'  <text x="34" y="44" font-size="12" fill="currentColor">《公學校唱歌》（N={kog_total}）</text>',
        '  <rect x="210" y="34" width="12" height="12" rx="2" fill="#8B5CF6"/>',
        f'  <text x="228" y="44" font-size="12" fill="currentColor">《教育所用唱歌教材集》（N={kyo_total}）</text>',
    ]

    # Gridlines 0%, 10%, 20%, 30%, 40%, 50%
    for p in range(0, 51, 10):
        gx = left_x + chart_w * (p / max_pct)
        parts.append(
            f'  <line x1="{gx:.1f}" y1="{top_y - 8}" x2="{gx:.1f}" y2="{top_y + len(target_cats) * row_h - 6}" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>'
        )
        parts.append(
            f'  <text x="{gx:.1f}" y="{top_y + len(target_cats) * row_h + 12}" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">{p}%</text>'
        )

    for i, cat in enumerate(target_cats):
        y = top_y + i * row_h
        kc = kog_multi.get(cat, 0)
        yc = kyo_multi.get(cat, 0)
        kp = kc / kog_total * 100
        yp = yc / kyo_total * 100
        kw = chart_w * min(kp, max_pct) / max_pct
        yw = chart_w * min(yp, max_pct) / max_pct
        parts.append(
            f'  <text x="{left_x - 12}" y="{y + 20}" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">{html.escape(cat)}</text>'
        )
        parts.append(
            f'  <rect x="{left_x}" y="{y + 2}" width="{max(kw, 2):.1f}" height="14" rx="2" fill="#3B82F6"/>'
            f'  <text x="{left_x + kw + 6:.1f}" y="{y + 13}" font-size="11" fill="currentColor">{kc} 首 ({kp:.1f}%)</text>'
        )
        parts.append(
            f'  <rect x="{left_x}" y="{y + 19}" width="{max(yw, 2):.1f}" height="14" rx="2" fill="#8B5CF6"/>'
            f'  <text x="{left_x + yw + 6:.1f}" y="{y + 30}" font-size="11" fill="currentColor">{yc} 首 ({yp:.1f}%)</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts)


def main() -> int:
    md_to_group, group_to_mds = load_duplicate_groups()

    def col_gids(prefix: str) -> set[str]:
        return {
            gid
            for gid, mds in group_to_mds.items()
            if any(m.startswith(prefix + "/") for m in mds)
        }

    tnu_gids = col_gids("taiwan_no_uta") | col_gids("taiwan_no_uta_1930")
    jinjo_gids = col_gids("jinjo_shogaku_shoka")
    taisho_gids = col_gids("taisho_yonen_shoka")

    kog = load_collection_songs("kogakko_shoka", md_to_group)
    kyo = load_collection_songs("kyoyusho_shoka_1935", md_to_group)

    for s in kog + kyo:
        primary, matched = classify_song(s, tnu_gids, jinjo_gids, taisho_gids)
        s["primary"] = primary
        s["matched"] = matched

    kog_by_gid = {s["gid"]: s for s in kog if s["gid"]}
    kyo_by_gid = {s["gid"]: s for s in kyo if s["gid"]}
    shared_gids = set(kog_by_gid) & set(kyo_by_gid)

    kog_shared = [s for s in kog if s["gid"] in shared_gids]
    kog_uniq = [s for s in kog if s["gid"] not in shared_gids]
    kyo_shared = [s for s in kyo if s["gid"] in shared_gids]
    kyo_uniq = [s for s in kyo if s["gid"] not in shared_gids]

    def tally(songs: list[dict]) -> tuple[Counter, Counter]:
        c_pri: Counter = Counter()
        c_mul: Counter = Counter()
        for s in songs:
            c_pri[s["primary"]] += 1
            for m in s["matched"]:
                c_mul[m] += 1
        return c_pri, c_mul

    kog_pri, kog_mul = tally(kog)
    kyo_pri, kyo_mul = tally(kyo)
    sh_pri, sh_mul = tally(kyo_shared)
    kog_u_pri, _ = tally(kog_uniq)
    kyo_u_pri, _ = tally(kyo_uniq)

    svg1 = svg_overlap_chart(len(kog), len(kog_shared), len(kyo), len(kyo_shared), len(shared_gids))
    svg2 = svg_stacked_categories(
        [
            ("《公學校唱歌》全集", len(kog), kog_pri),
            ("《教育所用》全集", len(kyo), kyo_pri),
            ("兩書重複曲", len(kyo_shared), sh_pri),
            ("《公學校唱歌》獨有", len(kog_uniq), kog_u_pri),
            ("《教育所用》獨有", len(kyo_uniq), kyo_u_pri),
        ]
    )
    svg3 = svg_grouped_five_categories(len(kog), kog_mul, len(kyo), kyo_mul)

    lines: list[str] = [
        "---",
        'title: "《公學校唱歌》與《教育所用唱歌教材集》曲目結構對照與視覺化"',
        'description: "以數據與圖表比較臺灣總督府文教局《公學校唱歌》（1934–1942，155 首）與警務局《教育所用唱歌教材集》（1935，206 首）之曲目重複率與五大曲源比例。"',
        "---",
        "",
        "# 《公學校唱歌》與《教育所用唱歌教材集》曲目結構對照",
        "",
        "> 本頁由 `scripts/generate_kogakko_vs_kyoyusho.py` 依據全庫 `.tmd` 標籤與 `duplicate_songs.json` 自動計算生成。",
        "",
        "1934–1936 年臺灣總督府文教局陸續發行《公學校唱歌》（全 8 冊，共 **155 首**）；同一時期（昭和 10 年／1935 年），總督府警務局理蕃課亦為山地蕃童教育所編印《教育所用 唱歌教材集》（全 1 冊，共 **206 首**）。兩套官定教材幾乎同步成書，但選曲結構呈現明顯差異。",
        "",
        "---",
        "",
        "## 一、重複與不重複歌曲比例",
        "",
        svg1,
        "",
        "| 教材 | 總曲數 | 與另一書重複 | 占該書比例 | 該書獨有曲目 | 獨有比例 |",
        "| :--- | ---: | ---: | ---: | ---: | ---: |",
        f"| **《公學校唱歌》（1934–1942）** | {len(kog)} | {len(kog_shared)} | {len(kog_shared)/len(kog)*100:.1f}% | {len(kog_uniq)} | {len(kog_uniq)/len(kog)*100:.1f}% |",
        f"| **《教育所用 唱歌教材集》（1935）** | {len(kyo)} | {len(kyo_shared)} | {len(kyo_shared)/len(kyo)*100:.1f}% | {len(kyo_uniq)} | {len(kyo_uniq)/len(kyo)*100:.1f}% |",
        "",
        f"- 兩書實質同曲交集共 **{len(shared_gids)} 組**（兩書各對應 32 筆條目：〈子守唄／子守歌〉於《公學校唱歌》收錄 2 筆、〈日の丸の旗〉於《教育所用》收錄 2 筆；聯集 {len(kog) + len(kyo) - len(shared_gids)} 首，Jaccard 相似度 **{len(shared_gids)/(len(kog)+len(kyo)-len(shared_gids))*100:.1f}%**）。",
        "- 另有 4 組同名曲（〈せみ〉、〈つゆと虫〉、〈いかだかづら〉、〈南の風〉）屬同名異曲或同詞異曲，未計入重複曲。",
        "",
        "---",
        "",
        "## 二、曲源分類比例對比（九大細分）",
        "",
        "將兩書曲目細分為以下九類曲源進行統計：",
        "",
        "1. **文部省唱歌**：`origin:monbusho` 或與《尋常小學唱歌》同源之曲目。",
        "2. **1933年徵稿**：`origin:taiwan_contest_1933`（昭和 8 年總督府公開懸賞募集入選歌詞譜曲）。",
        "3. **1929臺灣之歌**：出自昭和 4 年臺灣教育會《臺灣の歌》及昭和 5 年審查員發表曲目。",
        "4. **大正唱歌**：`origin:taisho_showa_mainland` 或與《大正幼年唱歌》同源之大正至昭和初期內地新童謠／新式唱歌。",
        "5. **一條慎三郎＋赤尾創作**：詞曲標註為一條（宮島）慎三郎或赤尾寅吉作曲／作詞之原創曲。",
        "6. **明治教科書**：`origin:meiji_textbook`（明治民間唱歌教科書、言文一致唱歌、軍歌等）。",
        "7. **西洋曲**：`origin:western_melody`（歐美民謠與西洋古典改編曲）。",
        "8. **總督府他作**：`origin:taiwan_official`／`taiwan_teacher` 中，除上述 1933 徵稿、1929《臺灣の歌》與一條／赤尾作品外之官定／在臺原創教材。",
        "9. **待考**：`origin:unidentified`（原書未署詞曲且尚未比對出母本之曲目）。",
        "",
        "> 註：部分歌曲兼具多重屬性（例如同時屬「文部省唱歌」又屬「西洋曲」，或同時屬「大正唱歌」與「總督府他作」）。上方 100% 堆疊圖採**互斥主歸類**（優先序：1933年徵稿 → 1929臺灣之歌 → 一條慎三郎＋赤尾創作 → 文部省唱歌 → 大正唱歌 → 明治教科書 → 西洋曲 → 總督府他作 → 待考），下方並排長條圖與表格則同步呈現**多重來源涵蓋數**。",
        "",
        svg2,
        "",
        svg3,
        "",
        "### 各分類詳細統計表",
        "",
        "| 曲源分類 | 《公學校唱歌》互斥主歸類 | 《公學校唱歌》多重來源 | 《教育所用》互斥主歸類 | 《教育所用》多重來源 | 兩書重複曲（32 首） |",
        "| :--- | ---: | ---: | ---: | ---: | ---: |",
    ]

    for cat, _ in CATEGORIES:
        kp = kog_pri.get(cat, 0)
        km = kog_mul.get(cat, 0)
        yp = kyo_pri.get(cat, 0)
        ym = kyo_mul.get(cat, 0)
        sp = sh_pri.get(cat, 0)
        lines.append(
            f"| **{cat}** | {kp} ({kp/len(kog)*100:.1f}%) | {km} ({km/len(kog)*100:.1f}%) | "
            f"{yp} ({yp/len(kyo)*100:.1f}%) | {ym} ({ym/len(kyo)*100:.1f}%) | {sp} ({sp/len(kyo_shared)*100:.1f}%) |"
        )

    lines.extend(
        [
            "",
            "### 數據觀察",
            "",
            f"- **《公學校唱歌》偏向文部省官定骨幹與 1933 年新徵稿**：文部省唱歌占 **{kog_mul['文部省唱歌']/len(kog)*100:.1f}%**（{kog_mul['文部省唱歌']} 首），1933 年總督府徵稿占 **{kog_mul['1933年徵稿']/len(kog)*100:.1f}%**（{kog_mul['1933年徵稿']} 首），大正內地童謠僅占 **{kog_mul['大正唱歌']/len(kog)*100:.1f}%**（{kog_mul['大正唱歌']} 首）。",
            f"- **《教育所用 唱歌教材集》大量採用大正新童謠與在臺教諭創作**：大正唱歌涵蓋 **{kyo_mul['大正唱歌']/len(kyo)*100:.1f}%**（{kyo_mul['大正唱歌']} 首，互斥主歸類 {kyo_pri['大正唱歌']} 首／{kyo_pri['大正唱歌']/len(kyo)*100:.1f}%），明顯高於文部省唱歌（{kyo_mul['文部省唱歌']} 首／{kyo_mul['文部省唱歌']/len(kyo)*100:.1f}%）；此外並收錄 **12 首**一條慎三郎與赤尾寅吉作品（{kyo_mul['一條慎三郎＋赤尾創作']/len(kyo)*100:.1f}%）及 **6 首** 1929《臺灣の歌》曲目（{kyo_mul['1929臺灣之歌']/len(kyo)*100:.1f}%）。",
            f"- **兩書交集集中於共通核心教材**：32 首重複曲中，文部省唱歌占 **{sh_pri['文部省唱歌']} 首（{sh_pri['文部省唱歌']/len(kyo_shared)*100:.1f}%）**、1933 年徵稿占 **{sh_pri['1933年徵稿']} 首（{sh_pri['1933年徵稿']/len(kyo_shared)*100:.1f}%）**、1929《臺灣の歌》占 **{sh_pri['1929臺灣之歌']} 首**（〈水牛〉、〈おまつり日〉）。",
            "",
            "---",
            "",
            "## 三、兩書重複曲目完整清單（共 32 首）",
            "",
            "| # | 《教育所用》曲名 | 《公學校唱歌》曲名 | 主歸類 |",
            "| ---: | :--- | :--- | :--- |",
        ]
    )

    for idx, ks in enumerate(kyo_shared, 1):
        gs = kog_by_gid[ks["gid"]]
        kyo_rel = ks["md"].replace("kyoyusho_shoka_1935/", "")
        kog_rel = "../" + gs["md"]
        lines.append(
            f"| {idx} | [{ks['title']}]({kyo_rel}) | [{gs['title']}]({kog_rel}) | {ks['primary']} |"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 四、特定曲源曲目對照",
            "",
            "### 1. 一條慎三郎＋赤尾寅吉創作",
            "",
            f"- **《公學校唱歌》（{kog_mul['一條慎三郎＋赤尾創作']} 首）**："
            + "、".join(
                f"[{s['title']}](../{s['md']})"
                for s in kog
                if "一條慎三郎＋赤尾創作" in s["matched"]
            ),
            f"- **《教育所用 唱歌教材集》（{kyo_mul['一條慎三郎＋赤尾創作']} 首）**："
            + "、".join(
                f"[{s['title']}]({s['md'].replace('kyoyusho_shoka_1935/', '')})"
                for s in kyo
                if "一條慎三郎＋赤尾創作" in s["matched"]
            ),
            "",
            "### 2. 1929《臺灣の歌》",
            "",
            f"- **《公學校唱歌》（{kog_mul['1929臺灣之歌']} 首）**："
            + "、".join(
                f"[{s['title']}](../{s['md']})"
                for s in kog
                if "1929臺灣之歌" in s["matched"]
            ),
            f"- **《教育所用 唱歌教材集》（{kyo_mul['1929臺灣之歌']} 首）**："
            + "、".join(
                f"[{s['title']}]({s['md'].replace('kyoyusho_shoka_1935/', '')})"
                for s in kyo
                if "1929臺灣之歌" in s["matched"]
            ),
            "",
        ]
    )

    OUTPUT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated {OUTPUT_PATH.relative_to(REPO_ROOT)}")
    print(f"Overlap: kogakko={len(kog_shared)}/{len(kog)}, kyoyusho={len(kyo_shared)}/{len(kyo)}, shared_gids={len(shared_gids)}")
    print("Kogakko exclusive:", dict(kog_pri))
    print("Kyoyusho exclusive:", dict(kyo_pri))
    print("Kogakko multi:", dict(kog_mul))
    print("Kyoyusho multi:", dict(kyo_mul))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
