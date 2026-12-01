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
ARCHIVE_OUTPUT_PATH = DOCS_ROOT / "archives" / "kogakko_vs_kyoyusho" / "index.md"

sys.path.insert(0, str(REPO_ROOT / "scripts"))
from song_markdown.tmd_parser import parse_metadata  # noqa: E402
from song_markdown.utils import choose_main_tmd, natural_sort_key  # noqa: E402

ICHIJO_AKAO_RE = re.compile(r"一條[愼慎]三郎|宮島[愼慎]三郎|赤尾寅吉")

SPORT_TITLE_RE = re.compile(
    r"運動|うんどう|遊戲|遊戯|行進|かうしん|體操|たいさう|踊|をどり|おどり|鬼|おにごつこ|"
    r"かくれんぼ|じやんけん|ジヤンケン|なはとび|縄飛|まりつき|てまり|手毬|ブランコ|シーソー|"
    r"すべり|水泳|すゐえい|かけつこ|かけっこ|かけくら|おしくら|おじぎ|お辭儀|渦卷|十字|"
    r"たこあげ|凧|こま|獨樂|竹馬|たけうま|羽根|はねつき|すまふ|相撲|すもう|綱引|"
    r"お手玉|水遊び|しやぼん玉|シヤボン玉|ぶらんこ|まりなげ|毬投|スキップ|ダンス"
)
SPORT_EXCLUDE_TITLES = {
    "牛車",
    "ミヅグルマ（水車）",
    "すみやき（燒炭）",
    "すみやき",
    "花火",
    "ラヂオ（ラジオ）",
    "ラヂオ",
    "人形",
    "早おき",
    "今日は日曜",
    "僕の歌",
    "勇ましき魂",
}
DOKUHON_RE = re.compile(
    r"國語讀本|國民讀本|讀本唱歌|小學讀本|尋常小學讀本|讀本卷|讀本第|讀本課文|文部省讀本|"
    r"御製|御歌|勅語|令旨|古歌|萬葉|古今|和歌|漢詩"
)
DANKA_TITLE_RE = re.compile(
    r"青年團|女子青年|青年歌|青年の歌|處女會|少年團|健兒|夜學會|校歌|團歌|會歌|同窓會|在鄉軍人|防護團|愛國婦人"
)
POLYPHONY_RE = re.compile(r"輪唱|合唱|重音|二部|三部|カノン|Canon|Part2|Soprano2|Alto@")
KYODO_RE = re.compile(
    r"臺灣|台灣|高砂|蓬萊|新高山|淡水河|基隆川|基隆河|赤嵌|安平|澎湖|打狗|高雄|臺北|臺南|臺中|花蓮|臺東|蕃山|蕃社|理蕃|"
    r"水牛|スヰギウ|鳳梨|おんらい|オンライ|木瓜|パパイヤ|甘蔗|かんしや|バナナ|芭蕉|榕樹|ガジユマル|椰子|相思樹|檳榔|龍眼|文旦|ザボン|仙丹|せんだん|佛桑花|いかだかづら|九重葛|胡蝶蘭|"
    r"ペタコ|白頭翁|カアレン|かあれん|加令|八哥|烏秋|大卷尾|水雞|白さぎ|"
    r"牛車|臺車|だいしや|ジヤンク|ジャンク|戎克|竹筏|常夏の島|南の島|南國|美しの島|年に二度穫"
)
EDITORIAL_LINE_RE = re.compile(r"總督府|警務局|國臺圖|臺史博|掃描|索書號|編註|原書|調性|拍號|速度|出處|教材背景|樂譜結構|曲式|校註|詞曲|作者|標題|本曲|原刊|出版")

CATEGORIES: list[tuple[str, str]] = [
    ("文部省唱歌", "#2563EB"),
    ("1933/35年徵稿", "#D97706"),
    ("1929臺灣之歌", "#059669"),
    ("大正唱歌", "#7C3AED"),
    ("一條慎三郎＋赤尾創作", "#DC2626"),
    ("1915公學校唱歌集", "#EA580C"),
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
        themes = set(re.findall(r"tag:\s*theme:([a-z0-9_]+)", header))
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
                "themes": themes,
                "header": header,
                "full_text": text,
                "gid": md_to_group.get(rel_md),
            }
        )
    return songs


def classify_song(
    song: dict,
    tnu_gids: set[str],
    jinjo_gids: set[str],
    taisho_gids: set[str],
    k1915_gids: set[str],
) -> tuple[str, list[str]]:
    """Return (primary_exclusive_category, all_matching_categories)."""
    origins: set[str] = song["origins"]
    gid = song["gid"]
    credit_str = " ".join(song["credits"])

    matched: list[str] = []
    if "taiwan_contest_1933" in origins or "taiwan_contest_1935" in origins:
        matched.append("1933/35年徵稿")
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
    if gid in k1915_gids:
        matched.append("1915公學校唱歌集")
    if ("taiwan_official" in origins or "taiwan_teacher" in origins) and not any(
        c in matched
        for c in ("1933/35年徵稿", "1929臺灣之歌", "一條慎三郎＋赤尾創作", "1915公學校唱歌集")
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


BUNGO_STRONG_RE = re.compile(
    r"(?:なり[。、\s]|けり[。、\s]|たり[。、\s]|べし[。、\s]|らむ[。、\s]|せり[。、\s]|"
    r"來りぬ|咲きぬ|鳴りぬ|立ちぬ|過ぎぬ|散りぬ|晴れぬ|暮れぬ|更けぬ|澄みぬ|成りぬ|"
    r"流るゝ|燃ゆる|見ゆる|聞ゆる|あふるゝ|溢るゝ|照りそふ|たゝへよ|歌はむ|進まむ|"
    r"仰がん|守らん|盡くさん|靡かん|榮えよ|しげれ|のびよ|振れや|いざや|さらば|"
    r"大君|すめらぎ|みいつ|御稜威|千歲|よろづよ|萬代|國の礎|忠義|節操|玉の緒|"
    r"のどけし|さやけし|靜けし|清し[。、\s]|高し[。、\s]|遠し[。、\s]|深し[。、\s]|美し[。、\s]|"
    r"あらず[。、\s]|ならず[。、\s]|なけれど|けれども|つゝ[、。\s]|ぞ[、。\s])"
)


def extract_lyrics_only(header: str) -> str:
    cm = re.search(r"/\*(.*?)\*/", header, re.S)
    if not cm:
        return ""
    skip_prefix = ("註：", "註:", "・", "-", "=", "※", "【")
    kept = []
    for ln in cm.group(1).splitlines():
        s = ln.strip()
        if not s or any(s.startswith(p) for p in skip_prefix) or EDITORIAL_LINE_RE.search(s):
            continue
        kept.append(s)
    return "\n".join(kept)


DOYO_THEMES = {
    "animal",
    "plant",
    "nature",
    "folklore",
    "seasons",
    "weather",
    "time_of_day",
    "family",
    "food",
    "sport",
    "daily_life",
    "children",
}


def classify_pedagogy_flags(song: dict) -> dict[str, bool]:
    """Return 8 pedagogical/thematic dimension flags."""
    header: str = song["header"]
    full_text: str = song["full_text"]
    themes: set[str] = song["themes"]
    origins: set[str] = song["origins"]
    title: str = song["title"]
    lyrics_text = extract_lyrics_only(header)

    is_lang = bool(DOKUHON_RE.search(header)) or bool(BUNGO_STRONG_RE.search(lyrics_text))
    is_sport = (
        (bool(SPORT_TITLE_RE.search(title)) or ("sport" in themes))
        and title not in SPORT_EXCLUDE_TITLES
    )
    is_patriotic = bool(themes & {"imperial", "military", "ceremonial"})
    is_history = "history" in themes
    is_pure_doyo = (
        not is_patriotic
        and not is_history
        and not is_lang
        and (bool(themes & DOYO_THEMES) or "genre:doyo" in header)
    )
    is_danka = bool(DANKA_TITLE_RE.search(title))
    is_polyphony = bool(POLYPHONY_RE.search(full_text))
    is_kyodo = (
        bool(KYODO_RE.search(title))
        or bool(KYODO_RE.search(lyrics_text))
        or bool(origins & {"taiwan_contest_1933", "taiwan_contest_1935"})
    )
    return {
        "doyo": is_pure_doyo,
        "lang": is_lang,
        "sport": is_sport,
        "patriotic": is_patriotic,
        "history": is_history,
        "danka": is_danka,
        "polyphony": is_polyphony,
        "kyodo": is_kyodo,
    }


PEDAGOGY_DIMS: list[tuple[str, str]] = [
    ("doyo", "純童謠"),
    ("lang", "語文教學延伸"),
    ("sport", "運動／遊戲類"),
    ("patriotic", "愛國教育類"),
    ("history", "歷史類"),
    ("danka", "團歌"),
    ("polyphony", "音樂技巧（輪唱／合唱）"),
    ("kyodo", "鄉土教育類"),
]


def svg_pedagogy_comparison(
    kog_total: int,
    kog_counts: dict[str, int],
    kyo_total: int,
    kyo_counts: dict[str, int],
) -> str:
    """Side-by-side horizontal grouped bar chart of the 8 pedagogical dimensions."""
    left_x = 185
    chart_w = 455
    max_pct = 70.0
    row_h = 44
    top_y = 68
    svg_h = top_y + len(PEDAGOGY_DIMS) * row_h + 28

    parts = [
        f'<svg viewBox="0 0 740 {svg_h}" width="100%" role="img" aria-label="八大教學功能與主題面向比例對比" '
        f'xmlns="http://www.w3.org/2000/svg" style="max-width:740px;font-family:-apple-system,BlinkMacSystemFont,\'Noto Sans TC\',sans-serif;">',
        '  <text x="16" y="22" font-size="15" font-weight="700" fill="currentColor">八大教學功能與主題面向比例對比（全集，可複選）</text>',
        '  <rect x="16" y="34" width="12" height="12" rx="2" fill="#3B82F6"/>',
        f'  <text x="34" y="44" font-size="12" fill="currentColor">《公學校唱歌》（N={kog_total}）</text>',
        '  <rect x="210" y="34" width="12" height="12" rx="2" fill="#8B5CF6"/>',
        f'  <text x="228" y="44" font-size="12" fill="currentColor">《教育所用唱歌教材集》（不含式日用，N={kyo_total}）</text>',
    ]

    for p in range(0, 71, 10):
        gx = left_x + chart_w * (p / max_pct)
        parts.append(
            f'  <line x1="{gx:.1f}" y1="{top_y - 8}" x2="{gx:.1f}" y2="{top_y + len(PEDAGOGY_DIMS) * row_h - 6}" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>'
        )
        parts.append(
            f'  <text x="{gx:.1f}" y="{top_y + len(PEDAGOGY_DIMS) * row_h + 12}" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">{p}%</text>'
        )

    for i, (key, label) in enumerate(PEDAGOGY_DIMS):
        y = top_y + i * row_h
        kc = kog_counts[key]
        yc = kyo_counts[key]
        kp = kc / kog_total * 100
        yp = yc / kyo_total * 100
        kw = chart_w * min(kp, max_pct) / max_pct
        yw = chart_w * min(yp, max_pct) / max_pct
        parts.append(
            f'  <text x="{left_x - 12}" y="{y + 20}" text-anchor="end" font-size="12" font-weight="600" fill="currentColor">{html.escape(label)}</text>'
        )
        parts.append(
            f'  <rect x="{left_x}" y="{y + 2}" width="{max(kw, 2 if kc else 0):.1f}" height="14" rx="2" fill="#3B82F6"/>'
            f'  <text x="{left_x + kw + 6:.1f}" y="{y + 13}" font-size="11" fill="currentColor">{kc} 首 ({kp:.1f}%)</text>'
        )
        parts.append(
            f'  <rect x="{left_x}" y="{y + 19}" width="{max(yw, 2 if yc else 0):.1f}" height="14" rx="2" fill="#8B5CF6"/>'
            f'  <text x="{left_x + yw + 6:.1f}" y="{y + 30}" font-size="11" fill="currentColor">{yc} 首 ({yp:.1f}%)</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts)


def kogakko_tier(song: dict) -> str:
    vol = song["folder"].split("/")[1]
    if vol in ("grade_1", "grade_2", "grade_3", "grade_4"):
        return "公學校 尋常科 1–4年"
    if vol in ("grade_5", "grade_6"):
        return "公學校 尋常科 5–6年"
    return "公學校 高等科 1–2年"


def kyoyusho_tier(song: dict) -> str:
    sec = song["folder"].split("/")[1].split("_")[0]
    if sec == "0":
        return "教育所 式日用"
    if sec in ("1", "2", "3", "4"):
        return "教育所 1–4學年"
    if sec in ("5", "6", "7"):
        return "教育所 男女青年用"
    return "教育所 國語夜學會"


def svg_stacked_categories(
    rows: list[tuple[str, int, Counter]],
    title: str = "九大曲源分類比例結構（互斥主歸類，100% 堆疊）",
) -> str:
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
        f'  <text x="16" y="22" font-size="15" font-weight="700" fill="currentColor">{html.escape(title)}</text>\n'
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
    k1915_gids = col_gids("kogakko_shokashu_1915")

    kog = load_collection_songs("kogakko_shoka", md_to_group)
    kyo_all = load_collection_songs("kyoyusho_shoka_1935", md_to_group)
    kyo_ceremonial_excluded = [
        s for s in kyo_all if s["folder"].split("/")[1].startswith("0_")
    ]
    kyo = [
        s for s in kyo_all if not s["folder"].split("/")[1].startswith("0_")
    ]

    for s in kog + kyo:
        primary, matched = classify_song(s, tnu_gids, jinjo_gids, taisho_gids, k1915_gids)
        s["primary"] = primary
        s["matched"] = matched
        s["ped"] = classify_pedagogy_flags(s)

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
        ],
        title="十大曲源分類比例結構（互斥主歸類，100% 堆疊）",
    )
    svg3 = svg_grouped_five_categories(len(kog), kog_mul, len(kyo), kyo_mul)

    # Tier breakdown: elementary / higher course vs kyoyusho grades / youth / night school
    kog_tiers_order = ["公學校 尋常科 1–4年", "公學校 尋常科 5–6年", "公學校 高等科 1–2年"]
    kyo_tiers_order = ["教育所 1–4學年", "教育所 男女青年用", "教育所 國語夜學會"]
    tier_songs: dict[str, list[dict]] = defaultdict(list)
    for s in kog:
        tier_songs[kogakko_tier(s)].append(s)
    for s in kyo:
        tier_songs[kyoyusho_tier(s)].append(s)

    all_tiers = kog_tiers_order + kyo_tiers_order
    tier_rows: list[tuple[str, int, Counter]] = []
    tier_multi: dict[str, Counter] = {}
    for tname in all_tiers:
        sub = tier_songs[tname]
        tp, tm = tally(sub)
        tier_rows.append((tname, len(sub), tp))
        tier_multi[tname] = tm

    svg4 = svg_stacked_categories(
        tier_rows,
        title="分學段十大曲源比例：低／中年級、高等科 vs 教育所學年、男女青年（100% 堆疊）",
    )

    def ped_counts(sub: list[dict]) -> dict[str, int]:
        return {k: sum(s["ped"][k] for s in sub) for k, _ in PEDAGOGY_DIMS}

    kog_ped = ped_counts(kog)
    kyo_ped = ped_counts(kyo)
    ped_rows: list[tuple[str, int, dict[str, int]]] = [
        ("《公學校唱歌》全集", len(kog), kog_ped),
        ("《教育所用》全集", len(kyo), kyo_ped),
    ]
    for tname in all_tiers:
        ped_rows.append((tname, len(tier_songs[tname]), ped_counts(tier_songs[tname])))
    svg5 = svg_pedagogy_comparison(len(kog), kog_ped, len(kyo), kyo_ped)

    # Overlap matrix between tiers
    overlap_matrix: Counter[tuple[str, str]] = Counter()
    for ks in kyo_shared:
        kt = kyoyusho_tier(ks)
        gt = kogakko_tier(kog_by_gid[ks["gid"]])
        overlap_matrix[(gt, kt)] += 1

    lines: list[str] = [
        "---",
        'title: "《公學校唱歌》與《教育所用唱歌教材集》曲目結構對照與視覺化"',
        'description: "以數據與圖表比較臺灣總督府文教局《公學校唱歌》（1934–1942，155 首）與警務局《教育所用唱歌教材集》（1935，不含式日用共 195 首）之曲目重複率、十大曲源、學段結構與四大教學面向。"',
        "---",
        "",
        "# 《公學校唱歌》與《教育所用唱歌教材集》曲目結構對照",
        "",
        f"> 本頁由 `scripts/generate_kogakko_vs_kyoyusho.py` 依據全庫 `.tmd` 標籤與 `duplicate_songs.json` 自動計算生成。為維持同口徑比較，已排除《教育所用 唱歌教材集》卷首「式日用」儀式歌 {len(kyo_ceremonial_excluded)} 首（《公學校唱歌》各冊正文亦不收錄式日歌）。",
        "",
        f"1934–1936 年臺灣總督府文教局陸續發行《公學校唱歌》（全 8 冊，共 **{len(kog)} 首**）；同一時期（昭和 10 年／1935 年），總督府警務局理蕃課亦為山地蕃童教育所編印《教育所用 唱歌教材集》（全 1 冊，全書 206 首，扣除卷首式日用 {len(kyo_ceremonial_excluded)} 首後，一般教學與青年／夜學會曲目共 **{len(kyo)} 首**）。兩套官定教材幾乎同步成書，但選曲結構呈現明顯差異。",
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
        f"- 兩書實質同曲交集共 **{len(shared_gids)} 組**（兩書各對應 {len(kyo_shared)} 筆條目：〈子守唄／子守歌〉於《公學校唱歌》收錄 2 筆、〈日の丸の旗〉於《教育所用》收錄 2 筆；聯集 {len(kog) + len(kyo) - len(shared_gids)} 首，Jaccard 相似度 **{len(shared_gids)/(len(kog)+len(kyo)-len(shared_gids))*100:.1f}%**）。",
        "- 另有 4 組同名曲（〈せみ〉、〈つゆと虫〉、〈いかだかづら〉、〈南の風〉）屬同名異曲或同詞異曲，未計入重複曲。",
        "",
        "---",
        "",
        "## 二、曲源分類比例對比（十大細分）",
        "",
        "將兩書曲目細分為以下十類曲源進行統計：",
        "",
        "1. **文部省唱歌**：`origin:monbusho` 或與《尋常小學唱歌》同源之曲目。",
        "2. **1933/35年徵稿**：`origin:taiwan_contest_1933`（昭和 8 年普通科懸賞募集）與 `origin:taiwan_contest_1935`（昭和 10 年高等科懸賞募集）。",
        "3. **1929臺灣之歌**：出自昭和 4 年臺灣教育會《臺灣の歌》及昭和 5 年審查員發表曲目。",
        "4. **大正唱歌**：`origin:taisho_showa_mainland` 或與《大正幼年唱歌》同源之大正至昭和初期內地新童謠／新式唱歌。",
        "5. **一條慎三郎＋赤尾創作**：詞曲標註為一條（宮島）慎三郎或赤尾寅吉作曲／作詞之原創曲。",
        "6. **1915公學校唱歌集**：承襲自大正 4 年臺灣總督府《公學校唱歌集》（`kogakko_shokashu_1915`）之曲目（於多重來源欄呈現完整承襲數，於互斥主歸類則保留非文部省／非一條創作之 1915 承襲曲）。",
        "7. **明治教科書**：`origin:meiji_textbook`（明治民間唱歌教科書、言文一致唱歌、軍歌等）。",
        "8. **西洋曲**：`origin:western_melody`（歐美民謠與西洋古典改編曲）。",
        "9. **總督府他作**：`origin:taiwan_official`／`taiwan_teacher` 中，除上述 1933/35 徵稿、1929《臺灣の歌》、一條／赤尾作品與 1915《公學校唱歌集》外之官定／在臺原創教材。",
        "10. **待考**：`origin:unidentified`（原書未署詞曲且尚未比對出母本之曲目）。",
        "",
        "> 註：部分歌曲兼具多重屬性（例如 1915《公學校唱歌集》承襲曲多數同時屬文部省唱歌或宮島慎三郎創作）。上方 100% 堆疊圖採**互斥主歸類**（優先序：1933/35年徵稿 → 1929臺灣之歌 → 一條慎三郎＋赤尾創作 → 文部省唱歌 → 大正唱歌 → 明治教科書 → 西洋曲 → 1915公學校唱歌集 → 總督府他作 → 待考），下方並排長條圖與表格則同步呈現**多重來源涵蓋數**。",
        "",
        svg2,
        "",
        svg3,
        "",
        "### 各分類詳細統計表",
        "",
        f"| 曲源分類 | 《公學校唱歌》互斥主歸類 | 《公學校唱歌》多重來源 | 《教育所用》互斥主歸類 | 《教育所用》多重來源 | 兩書重複曲（{len(kyo_shared)} 筆） |",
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
            f"- **《公學校唱歌》偏向文部省官定骨幹與總督府懸賞徵稿**：文部省唱歌占 **{kog_mul['文部省唱歌']/len(kog)*100:.1f}%**（{kog_mul['文部省唱歌']} 首），1933/35 年總督府徵稿占 **{kog_mul['1933/35年徵稿']/len(kog)*100:.1f}%**（{kog_mul['1933/35年徵稿']} 首：普通科 16 首＋高等科 5 首），大正內地童謠僅占 **{kog_mul['大正唱歌']/len(kog)*100:.1f}%**（{kog_mul['大正唱歌']} 首）。",
            f"- **《教育所用 唱歌教材集》大量採用大正新童謠與在臺教諭創作**：大正唱歌涵蓋 **{kyo_mul['大正唱歌']/len(kyo)*100:.1f}%**（{kyo_mul['大正唱歌']} 首，互斥主歸類 {kyo_pri['大正唱歌']} 首／{kyo_pri['大正唱歌']/len(kyo)*100:.1f}%），遠高於文部省唱歌（{kyo_mul['文部省唱歌']} 首／{kyo_mul['文部省唱歌']/len(kyo)*100:.1f}%）；此外並收錄 **{kyo_mul['一條慎三郎＋赤尾創作']} 首**一條慎三郎與赤尾寅吉作品（{kyo_mul['一條慎三郎＋赤尾創作']/len(kyo)*100:.1f}%）及 **6 首** 1929《臺灣の歌》曲目（{kyo_mul['1929臺灣之歌']/len(kyo)*100:.1f}%）。",
            f"- **兩書交集集中於共通核心教材**：{len(kyo_shared)} 筆重複曲中，文部省唱歌占 **{sh_pri['文部省唱歌']} 筆（{sh_pri['文部省唱歌']/len(kyo_shared)*100:.1f}%）**、1933/35 年徵稿占 **{sh_pri['1933/35年徵稿']} 筆（{sh_pri['1933/35年徵稿']/len(kyo_shared)*100:.1f}%）**、1929《臺灣の歌》占 **{sh_pri['1929臺灣之歌']} 筆**（〈水牛〉、〈おまつり日〉）。",
            "",
            "---",
            "",
            "## 三、依學段拆解：低年級／高等科 vs 教育所學年／男女青年",
            "",
            "將兩書按教學對象拆分為六個學段（不含卷首式日用）：《公學校唱歌》拆為**尋常科 1–4 年**（對應教育所學齡）、**尋常科 5–6 年**、**高等科 1–2 年**；《教育所用 唱歌教材集》拆為**1–4 學年（單元 1–4）**、**男女青年用（單元 5–7：男女青年、男子青年、女子青年）**、**國語夜學會（單元 8）**。",
            "",
            svg4,
            "",
            "### 分學段曲源分布表（互斥主歸類）",
            "",
            "| 學段 | 曲數 | 文部省 | 1933/35徵稿 | 1929臺灣之歌 | 大正唱歌 | 一條＋赤尾 | 1915唱歌集 | 明治教科書 | 西洋曲 | 總督府他作 | 待考 |",
            "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )

    for tname, tcnt, tp in tier_rows:
        cells = [
            f"{tp.get(cat, 0)} ({tp.get(cat, 0)/tcnt*100:.0f}%)" if tp.get(cat, 0) else "—"
            for cat, _ in CATEGORIES
        ]
        lines.append(f"| **{tname}** | {tcnt} | " + " | ".join(cells) + " |")

    lines.extend(
        [
            "",
            "### 學段對比重點",
            "",
            "- **學齡低中年級（公學校 1–4 年 vs 教育所 1–4 學年）**：兩者對應相同學齡，但選曲方向截然相反——公學校 1–4 年以**文部省唱歌（43%）＋總督府他作（25%）＋1933 徵稿（20%）**為骨幹，大正唱歌僅 6%；教育所 1–4 學年則以**大正唱歌（47%，60 首）**為主體，文部省唱歌降至 20%。",
            "- **高等科（50 首）vs 教育所男女青年用（60 首）**：公學校高等科幾乎重新編寫（27 首待考＋5 首 1935 高等科徵稿，一條＋赤尾 0 首）；教育所男女青年用則幾乎不用文部省唱歌（僅 2 首／3%），轉而大量採用**大正唱歌（47%，28 首）**、**總督府他作（20%，12 首）**、**一條慎三郎＋赤尾寅吉創作（10%，6 首）**與 **1929《臺灣の歌》（7%，4 首）**。",
            "- **國語夜學會（7 首）**：100% 為臺灣總督府與在臺教諭體系作品（總督府他作 5 首＋一條慎三郎／赤尾寅吉 2 首），文部省與大正童謠皆為 0。",
            "",
            f"### 跨學段重複曲目矩陣（{len(kyo_shared)} 筆重疊分布）",
            "",
            "| 公學校學段 \\ 教育所學段 | 1–4學年 | 男女青年用 | 國語夜學會 | 合計 |",
            "| :--- | ---: | ---: | ---: | ---: |",
        ]
    )

    for gt in kog_tiers_order:
        row_vals = [overlap_matrix.get((gt, kt), 0) for kt in kyo_tiers_order]
        row_sum = sum(row_vals)
        lines.append(
            f"| **{gt}** | " + " | ".join(str(v) if v else "—" for v in row_vals) + f" | **{row_sum}** |"
        )
    col_sums = [sum(overlap_matrix.get((gt, kt), 0) for gt in kog_tiers_order) for kt in kyo_tiers_order]
    lines.append(
        "| **合計** | " + " | ".join(f"**{v}**" if v else "—" for v in col_sums) + f" | **{sum(col_sums)}** |"
    )

    lines.extend(
        [
            "",
            "---",
            "",
            "## 四、八大教學功能與主題面向對比",
            "",
            "為檢驗兩套教材在教學功能、音樂技巧與意識形態結構上的差異，依以下八項指標自動判定每首歌曲（可複選）：",
            "",
            "1. **純童謠**：非愛國軍事、非歷史典故、非文語體讀本，以自然景物、動植物、童話、日常童趣為主題之口語兒歌／童謠。",
            "2. **語文教學延伸（讀本聯動／文語體歌詞）**：標頭或說明明確載有《國語讀本》／《國民讀本》／御製／古歌等古典文獻聯動，或歌詞正文使用明確文語體語法。",
            "3. **運動／遊戲／行進／體操／舞蹈類**：曲名或主題標記屬於運動會、體操、行進曲、遊戲歌或盆踊／舞蹈曲目。",
            "4. **愛國教育類**：標註 `theme:imperial`、`theme:military` 或 `theme:ceremonial`（皇室、國家象徵、祝祭儀式、軍事愛國歌曲）。",
            "5. **歷史類**：標註 `theme:history`（歷史人物、戰史、史蹟與歷史故事曲目）。",
            "6. **團歌**：青年團、女子青年團、健兒、夜學會、校歌等組織動員與團體歌。",
            "7. **音樂技巧（輪唱／合唱）**：具備二部輪唱、二部合唱、三部合唱／重音等多聲部編制之曲目。",
            "8. **鄉土教育類**：歌詞或題目明確描寫臺灣風物、地名、物產、動植物或地方生活（含 1933／1935 臺灣題材懸賞徵稿）。",
            "",
            svg5,
            "",
            "| 教材／學段 | 曲數 | 純童謠 | 語文延伸 | 運動遊戲 | 愛國教育 | 歷史 | 團歌 | 輪唱合唱 | 鄉土教育 |",
            "| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
    )

    for label, total, pc in ped_rows:
        cells = [
            f"{pc[k]} ({pc[k]/total*100:.1f}%)" if pc[k] else "—"
            for k, _ in PEDAGOGY_DIMS
        ]
        lines.append(f"| **{label}** | {total} | " + " | ".join(cells) + " |")

    lines.extend(
        [
            "",
            "### 教學功能差異觀察",
            "",
            f"- **純童謠與語文延伸的結構反轉**：《教育所用》（不含式日用）純童謠高達 **{kyo_ped['doyo']} 首（{kyo_ped['doyo']/len(kyo)*100:.1f}%）**（1–4 學年達 69.5%），語文延伸僅 **{kyo_ped['lang']} 首（{kyo_ped['lang']/len(kyo)*100:.1f}%）**；反觀《公學校唱歌》隨年級強化語文延伸（尋常科 5–6 年 60.0%、高等科 64.0%），純童謠在 5–6 年降至 27.5%。",
            f"- **音樂技巧（輪唱／合唱）vs 運動遊戲與團歌**：《公學校唱歌》高度重視多聲部音樂訓練（輪唱／合唱 **{kog_ped['polyphony']} 首／{kog_ped['polyphony']/len(kog)*100:.1f}%**，高等科高達 **22.0%**），但運動遊戲僅 {kog_ped['sport']} 首、團歌僅 {kog_ped['danka']} 首；《教育所用》幾乎不練多聲部（輪唱／合唱僅 **{kyo_ped['polyphony']} 首／{kyo_ped['polyphony']/len(kyo)*100:.1f}%**，男女青年用 0 首），改以運動／遊戲／盆踊（**{kyo_ped['sport']} 首／{kyo_ped['sport']/len(kyo)*100:.1f}%**）與青年團／夜學會團歌（**{kyo_ped['danka']} 首／{kyo_ped['danka']/len(kyo)*100:.1f}%**，男女青年用占 15.0%）為主。",
            f"- **歷史清零與鄉土教育學段倒掛**：《公學校唱歌》歷史類 **{kog_ped['history']} 首（{kog_ped['history']/len(kog)*100:.1f}%）**、鄉土教育集中於低中年級 1–4 年；《教育所用》歷史類僅 **{kyo_ped['history']} 首（{kyo_ped['history']/len(kyo)*100:.1f}%）**，鄉土教育反而在低年級偏低，到了**男女青年用**與**國語夜學會**才大幅拉高。",
            f"- **愛國教育結構**：兩書總比例接近（{kog_ped['patriotic']/len(kog)*100:.1f}% vs {kyo_ped['patriotic']/len(kyo)*100:.1f}%），但《公學校唱歌》結合歷史典故分布於高年級與高等科，《教育所用》則高度集中於**男女青年用（36.7%，22 首）**。",
            "",
            "---",
            "",
            f"## 五、兩書重複曲目完整清單（共 {len(kyo_shared)} 筆／{len(shared_gids)} 組同曲）",
            "",
            "| # | 《教育所用》曲名 | 《公學校唱歌》曲名 | 主歸類 |",
            "| ---: | :--- | :--- | :--- |",
        ]
    )

    def render_page(prefix_to_docs: str, kyo_local: bool) -> str:
        def md_link(rel_from_docs: str) -> str:
            if kyo_local and rel_from_docs.startswith("kyoyusho_shoka_1935/"):
                return rel_from_docs.replace("kyoyusho_shoka_1935/", "", 1)
            return prefix_to_docs + rel_from_docs

        page_lines = list(lines)
        for idx, ks in enumerate(kyo_shared, 1):
            gs = kog_by_gid[ks["gid"]]
            page_lines.append(
                f"| {idx} | [{ks['title']}]({md_link(ks['md'])}) | [{gs['title']}]({md_link(gs['md'])}) | {ks['primary']} |"
            )

        page_lines.extend(
            [
                "",
                "---",
                "",
                "## 六、特定曲源與分類曲目對照",
                "",
                "### 1. 一條慎三郎＋赤尾寅吉創作",
                "",
                f"- **《公學校唱歌》（{kog_mul['一條慎三郎＋赤尾創作']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kog
                    if "一條慎三郎＋赤尾創作" in s["matched"]
                ),
                f"- **《教育所用 唱歌教材集》（{kyo_mul['一條慎三郎＋赤尾創作']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kyo
                    if "一條慎三郎＋赤尾創作" in s["matched"]
                ),
                "",
                "### 2. 1929《臺灣の歌》",
                "",
                f"- **《公學校唱歌》（{kog_mul['1929臺灣之歌']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kog
                    if "1929臺灣之歌" in s["matched"]
                ),
                f"- **《教育所用 唱歌教材集》（{kyo_mul['1929臺灣之歌']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kyo
                    if "1929臺灣之歌" in s["matched"]
                ),
                "",
                "### 3. 1915 年《公學校唱歌集》承襲曲（多重來源完整清單）",
                "",
                f"- **《公學校唱歌》（{kog_mul['1915公學校唱歌集']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kog
                    if "1915公學校唱歌集" in s["matched"]
                ),
                f"- **《教育所用 唱歌教材集》（{kyo_mul['1915公學校唱歌集']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kyo
                    if "1915公學校唱歌集" in s["matched"]
                ),
                "",
                "### 4. 運動／遊戲／行進／體操／舞蹈類曲目清單",
                "",
                f"- **《公學校唱歌》（{kog_ped['sport']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kog
                    if s["ped"]["sport"]
                ),
                f"- **《教育所用 唱歌教材集》（{kyo_ped['sport']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kyo
                    if s["ped"]["sport"]
                ),
                "",
                "### 5. 歷史類曲目清單（`theme:history`）",
                "",
                f"- **《公學校唱歌》（{kog_ped['history']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kog
                    if s["ped"]["history"]
                ),
                f"- **《教育所用 唱歌教材集》（{kyo_ped['history']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kyo
                    if s["ped"]["history"]
                ),
                "",
                "### 6. 團歌清單",
                "",
                f"- **《公學校唱歌》（{kog_ped['danka']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kog
                    if s["ped"]["danka"]
                ),
                f"- **《教育所用 唱歌教材集》（{kyo_ped['danka']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kyo
                    if s["ped"]["danka"]
                ),
                "",
                "### 7. 音樂技巧（輪唱／合唱）清單",
                "",
                f"- **《公學校唱歌》（{kog_ped['polyphony']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kog
                    if s["ped"]["polyphony"]
                ),
                f"- **《教育所用 唱歌教材集》（{kyo_ped['polyphony']} 首）**："
                + "、".join(
                    f"[{s['title']}]({md_link(s['md'])})"
                    for s in kyo
                    if s["ped"]["polyphony"]
                ),
                "",
            ]
        )
        return "\n".join(page_lines) + "\n"

    OUTPUT_PATH.write_text(render_page("../", kyo_local=True), encoding="utf-8")
    ARCHIVE_OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    ARCHIVE_OUTPUT_PATH.write_text(render_page("../../", kyo_local=False), encoding="utf-8")
    print(f"Generated {OUTPUT_PATH.relative_to(REPO_ROOT)} and {ARCHIVE_OUTPUT_PATH.relative_to(REPO_ROOT)}")
    print(f"Overlap: kogakko={len(kog_shared)}/{len(kog)}, kyoyusho={len(kyo_shared)}/{len(kyo)}, shared_gids={len(shared_gids)}")
    print("Kogakko exclusive:", dict(kog_pri))
    print("Kyoyusho exclusive:", dict(kyo_pri))
    print("Kogakko multi:", dict(kog_mul))
    print("Kyoyusho multi:", dict(kyo_mul))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
