#!/usr/bin/env python3
"""Generate docs/taiwan_themed_songs.md: a comprehensive site-wide special feature
on Taiwan-themed songs across all Re:shoka collections (1910-1944).
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = REPO_ROOT / "docs"
OUT_PATH = DOCS_ROOT / "taiwan_themed_songs.md"
sys.path.insert(0, str(REPO_ROOT))

from scripts.song_markdown.catalog import (
    COLLECTIONS_ORDER,
    COLLECTION_TITLES,
    get_volume_nav_title,
    resolve_col_and_vol,
)
from scripts.song_markdown.tmd_parser import parse_metadata
from scripts.song_markdown.utils import choose_main_tmd

# Collections where EVERY song is inherently Taiwan-themed
DEDICATED_TW_COLS: set[str] = {
    "taiwan_shuyu_shoka",
    "taiwan_no_uta",
    "taiwan_no_uta_1930",
    "taiwan_seinen_ka_1930",
    "taiwan_keisatsuka",
    "taipei_shiminka",
    "togu_gyokei_1923",
    "kitashirakawanomiya_hogei_1926",
    "banjin_no_ongaku",
    "taiwan_banzoku_no_uta_1935",
    "sayon_no_kane_1942",
    "kayocho_taiwan_angya",
    "tomin_kayo",
    "shinkensetsu_1943_1944",
    "koka",
    "taihoku_koko_kashu_1940",
}

JAPAN_COLS: set[str] = {
    "shogaku_shokashu",
    "chuto_shokashu",
    "izawa_shogaku_shoka",
    "kyoeki_shoka",
    "kyoka_togo_chugaku_shoka",
    "jinjo_shogaku_shoka",
    "shintei_jinjo_shoka",
    "taisho_yonen_shoka",
    "koto_shogaku_shoka",
}

# Explicit false positives to exclude (e.g., classical Japanese "花蓮" = lotus flower,
# or classical Noh "高砂" longevity motif in Meiji/Taisho songs)
EXCLUDE_RELS: set[str] = {
    "jinjo_shogaku_shoka/grade_6_4078/7_hasuike",
    "shintei_jinjo_shoka/grade_6_4082/11_hasuike",
    "shoka_kyozai_shu_1923/grade_5_6/48_hasuike",
    "kogakko_shokashu_1915/4_05_kiku_no_hana",
    "shokacho/vol_03/p063_rengeso",
    "shokacho/vol_03/p056_ginkonshiki_hoshuku_koshinka",
    "shintei_jido_shoka/grade_4_2020.006.0847.0004/2_07_arai_hakuseki",
}

# Explicit Taiwan-themed songs in general collections whose lyrics may use subtle local
# motifs (e.g., 阿里山神木, 綠繡眼, 西北雨, 赤嵌城, 睡蓮, 臺灣島總動員)
EXPLICIT_INCLUDE_RELS: dict[str, str] = {
    "kogakko_shoka/grade_1/3_mejiro_no_ko": "臺灣風物（綠繡眼・1933 懸賞）",
    "kogakko_shoka/grade_1/4_yudachi_yanda": "臺灣風物（午後雷陣雨・1933 懸賞）",
    "kogakko_shoka/grade_1/13_kosuzume": "臺灣風物（榕樹・1933 懸賞）",
    "kogakko_shoka/grade_2/4_takenoko": "臺灣風物（竹筍・1933 懸賞）",
    "kogakko_shoka/grade_3/2_daisha": "臺灣交通（臺車／輕便鐵道・1933 懸賞）",
    "kogakko_shoka/grade_3/4_gyusha": "臺灣交通（牛車・1933 懸賞）",
    "kogakko_shoka/grade_3/7_suiren": "臺灣風物（睡蓮・1933 懸賞）",
    "kogakko_shoka/grade_3/15_shirasagi": "臺灣風物（白鷺・1933 懸賞）",
    "kogakko_shoka/grade_5/4_shinboku": "臺灣勝景（阿里山神木）",
    "kogakko_shoka/grade_5/12_sekikanjo": "臺灣史蹟（赤嵌城／赤嵌樓・1933 懸賞）",
    "kogakko_shoka/grade_6/3_kochoran": "臺灣植物（胡蝶蘭・1933 懸賞）",
    "kogakko_shoka/grade_6/18_sendan_namiki": "臺灣植物（苦楝並木・1933 懸賞）",
    "kogakko_shoka/koto_1/6_nichinichiso": "臺灣植物（日日草・1935 懸賞）",
    "kogakko_shoka/koto_1/10_takane_no_tsuki": "臺灣勝景（臺灣高山月夜）",
    "kogakko_shoka/koto_2/3_onrai_no_oka": "臺灣風物（鳳梨丘・1935 懸賞）",
    "shintei_jido_shoka/grade_5_2020.006.0847.0005/1_05_shinboku": "臺灣勝景（阿里山神木）",
    "kyoyusho_shoka_1935/1_27_mejiro_no_ko": "臺灣風物（綠繡眼・1933 懸賞）",
    "kyoyusho_shoka_1935/2_23_kosuzume": "臺灣風物（榕樹・1933 懸賞）",
    "seinen_shokashu_1939/06_shima_no_sodoin": "戰時臺灣動員（島之總動員）",
}

TW_LYRIC_RE = re.compile(
    r"臺灣|台灣|タイワン|たいわん|高砂|タカサゴ|たかさご|"
    r"臺北|台北|臺中|台中|臺南|台南|高雄|基隆|キイルン|淡水|タンスイ|新竹|嘉義|花蓮港|臺東|台東|屏東|宜蘭|澎湖|"
    r"阿里山|新高山|ニヒタカ|にひたか|玉山|次高山|大屯|日月潭|水社|濁水溪|淡水河|基隆川|鵝鑾鼻|鵞鑾鼻|赤嵌|赤崁|安平|鹿港|大稻埕|芝山巖|圓山|霧社|太魯閣|"
    r"鄭成功|國姓爺|吳鳳|六氏先生|北白川宮|能久親王|臺灣神社|台灣神社|始政[紀記]念|にぎみたま|サヨン|"
    r"水牛|スヰギウ|すゐぎう|カアレン|かあれん|カーレン|ペタコ|ぺたこ|"
    r"佛桑花|ぶっさうげ|いかだかづら|ざぼん|おんらい|オンライ|ようじゅ|ガジュマル|あこう|榕樹|"
    r"ジヤンク|ジャンク|だいしゃ|臺車|牛車|胡蝶蘭|せんだん並木|林投|常夏|トコナツ|南の島|島民"
)

COL_SHORT_NAMES: dict[str, str] = {
    "jinjo_shogaku_shoka": "尋常小學唱歌",
    "taiwan_shuyu_shoka": "臺灣周遊唱歌",
    "kogakko_shokashu_1915": "公學校唱歌集(1915)",
    "banjin_no_ongaku": "蕃人ノ音樂",
    "shoka_kyozai_shu_1923": "新編唱歌教材集(1923)",
    "togu_gyokei_1923": "臺灣行啓奉迎歌(1923)",
    "shokacho": "楊金土唱歌帖",
    "kitashirakawanomiya_hogei_1926": "北白川宮大妃奉迎歌(1926)",
    "hyojun_shoka_gakushucho": "標準唱歌學習帖(1927)",
    "taiwan_keisatsuka": "臺灣警察歌(1929)",
    "taiwan_no_uta": "臺灣の歌(1929)",
    "taiwan_no_uta_1930": "臺灣の歌 審査員作曲(1930)",
    "taiwan_seinen_ka_1930": "新作臺灣青年歌(1930)",
    "shintei_jido_shoka": "新定兒童唱歌(1930)",
    "kogakko_shoka": "公學校唱歌(1934–42)",
    "kyoyusho_shoka_1935": "教育所用唱歌教材集(1935)",
    "taiwan_banzoku_no_uta_1935": "台灣蕃族の歌(1935)",
    "kayocho_taiwan_angya": "歌謠調臺灣行腳(1938)",
    "taipei_shiminka": "臺北市民歌",
    "seinen_shokashu_1939": "青年唱歌集(1939)",
    "taihoku_koko_kashu_1940": "臺北高等學校歌曲集(1940)",
    "tomin_kayo": "島民歌謠(1940–41)",
    "sayon_no_kane_1942": "サヨンの鐘(1942)",
    "utanohon": "うたのほん下卷(1943)",
    "shinkensetsu_1943_1944": "新建設 選定歌(1943–44)",
    "koka": "臺灣各校校歌",
}

COL_YEARS: dict[str, int] = {
    "taiwan_shuyu_shoka": 1910,
    "jinjo_shogaku_shoka": 1914,
    "kogakko_shokashu_1915": 1915,
    "taipei_shiminka": 1920,
    "banjin_no_ongaku": 1922,
    "shoka_kyozai_shu_1923": 1923,
    "togu_gyokei_1923": 1923,
    "shokacho": 1925,
    "kitashirakawanomiya_hogei_1926": 1926,
    "hyojun_shoka_gakushucho": 1927,
    "taiwan_keisatsuka": 1929,
    "taiwan_no_uta": 1929,
    "taiwan_no_uta_1930": 1930,
    "taiwan_seinen_ka_1930": 1930,
    "shintei_jido_shoka": 1930,
    "kogakko_shoka": 1936,
    "kyoyusho_shoka_1935": 1935,
    "taiwan_banzoku_no_uta_1935": 1935,
    "kayocho_taiwan_angya": 1938,
    "seinen_shokashu_1939": 1939,
    "taihoku_koko_kashu_1940": 1940,
    "tomin_kayo": 1940,
    "sayon_no_kane_1942": 1942,
    "utanohon": 1943,
    "shinkensetsu_1943_1944": 1943,
    "koka": 1925,
}

CATEGORY_META = [
    ("landscape", "一、山川地誌與臺灣讚歌", "山川地誌", "詠唱臺灣山海風光、新高山、阿里山神木、淡水河、州歌市民歌與環島地誌。"),
    ("history", "二、歷史記憶、神社與殖民儀式", "歷史儀式", "涵蓋鄭成功、六氏先生、芝山巖、臺灣神社、始政紀念日、皇室奉迎歌、警察歌與青年歌。"),
    ("local_life", "三、臺灣風物、動植物與日常交通", "臺灣風物", "以水牛、八哥（カアレン）、白頭翁（ペタコ）、榕樹、九重葛、鳳梨、臺車、戎克船與臺灣校園日常為核心。"),
    ("indigenous", "四、原住民族音樂採集與相關歌謠", "原住民音樂", "田邊尚雄《蕃人ノ音樂》、臺灣總督府《台灣蕃族の歌》採譜及〈サヨンの鐘〉等。"),
    ("wartime", "五、戰時臺灣動員與島民歌謠（1935–1944）", "戰時歌謠", "1930 年代後期至戰時皇民化時期的島民歌謠、防衛歌、總動員歌與國語普及歌。"),
    ("campus", "六、校園記憶：臺灣各校校歌與臺北高等學校歌曲集", "臺灣校歌", "收錄全臺公學校、中學校、師範學校校歌，以及臺北高等學校校歌・寮歌・部歌。"),
    ("mainland_view", "七、附錄：日本內地官定教材中的「臺灣」", "內地教材", "文部省《尋常小學唱歌》中自帝國視角提及臺灣與澎湖的曲目。"),
]


def extract_lyrics_text(raw: str) -> str:
    parts: list[str] = []
    for line in raw.splitlines():
        if re.match(r"^\s*L\d+\s*\|", line):
            parts.append(re.sub(r"[|_0-9\-A-Za-z\s]", "", line))
    cm = re.search(r"/\*(.*?)\*/", raw, re.S)
    if cm:
        for line in cm.group(1).splitlines():
            s = line.strip()
            if re.match(
                r"^(原書|調性|速度|出處|版本|說明|背景|詞曲|曲式|教材連動|歌詞出處|・|※|>|【|={3,}|-{3,}|1\.|2\.|3\.|4\.)",
                s,
            ):
                continue
            if re.search(
                r"(臺灣總督府|臺灣教育會|國立臺灣|索書號|掃描|原書|蓬萊唱歌集|臺中州青年|公學校唱歌|新定兒童唱歌|教育所用|一條慎三郎|赤尾寅吉)",
                s,
            ):
                continue
            parts.append(s)
    return "\n".join(parts)


def classify_category(col_id: str, rel: str, title: str, lyrics: str, kws: list[str]) -> str:
    if col_id in JAPAN_COLS:
        return "mainland_view"
    if col_id in ("banjin_no_ongaku", "taiwan_banzoku_no_uta_1935", "sayon_no_kane_1942") or "banzan_odori" in rel:
        return "indigenous"
    if col_id in ("koka", "taihoku_koko_kashu_1940"):
        return "campus"
    if col_id in ("tomin_kayo", "shinkensetsu_1943_1944") or re.search(
        r"守れ臺灣|臺灣防衛|臺灣軍の歌|島の總動員|銀翼光る|臺灣行進|臺灣少年行進曲|部落振興會|國語を習ひ|米英擊滅|總蹶起|全島民",
        title,
    ):
        return "wartime"
    if col_id in (
        "togu_gyokei_1923",
        "kitashirakawanomiya_hogei_1926",
        "taiwan_keisatsuka",
        "taiwan_seinen_ka_1930",
    ) or re.search(
        r"始政[紀記]念|六氏先生|芝山巖|鄭成功|にぎみたま|能久親王|臺灣神社|赤嵌|奉迎|奉祝|青年團歌|青年歌|御製|螢の光|大國民唱歌",
        title,
    ):
        return "history"
    if col_id in (
        "taiwan_shuyu_shoka",
        "taiwan_no_uta",
        "taiwan_no_uta_1930",
        "kayocho_taiwan_angya",
        "taipei_shiminka",
    ):
        # Within taiwan_no_uta, some songs are local_life (e.g. 水牛, お祭日, お二人さん, 蓬萊小唄, どんこ節)
        if col_id == "taiwan_no_uta" and re.search(r"水牛|おまつり日|お祭日|おふたり|お二人|どんこ|蓬萊小唄", title):
            return "local_life"
        return "landscape"
    if re.search(
        r"新高山|神木|淡水河|臺灣の風景|これぞ臺灣|臺中州歌|南洋の歌|高嶺の月|常夏の島|島の唄|萬綠の島|彌生の空に|清く明るき|キヤンプの唄",
        title,
    ):
        return "landscape"
    return "local_life"


def infer_year(col_id: str, vol_id: str) -> int:
    if col_id == "kogakko_shoka":
        m = {
            "grade_1": 1934,
            "grade_2": 1936,
            "grade_3": 1936,
            "grade_4": 1937,
            "grade_5": 1938,
            "grade_6": 1939,
            "koto_1": 1941,
            "koto_2": 1942,
        }
        return m.get(vol_id, 1936)
    return COL_YEARS.get(col_id, 1930)


def main() -> None:
    dup_path = DOCS_ROOT / "duplicate_songs.json"
    rel_to_gid: dict[str, str] = {}
    if dup_path.is_file():
        dup_data = json.loads(dup_path.read_text(encoding="utf-8"))
        used: set[str] = set()
        for g in dup_data.get("duplicate_groups", []):
            base = g["id"]
            gid = base
            n = 2
            while gid in used:
                gid = f"{base}_{n}"
                n += 1
            used.add(gid)
            for e in g.get("entries", []):
                rel_to_gid[e["rel_dir"]] = gid

    songs: list[dict] = []
    for col_id, _ in COLLECTIONS_ORDER:
        col_dir = DOCS_ROOT / col_id
        if not col_dir.is_dir():
            continue
        for md in sorted(col_dir.rglob("index.md")):
            sdir = md.parent
            tmds = [p for p in sdir.glob("*.tmd") if not p.name.endswith("_piano.tmd")]
            if not tmds:
                continue
            rel = sdir.relative_to(DOCS_ROOT).as_posix()
            if rel in EXCLUDE_RELS:
                continue
            try:
                tmd = choose_main_tmd(sdir)
            except Exception:
                continue

            raw = tmd.read_text(encoding="utf-8", errors="ignore")
            title, credits, _, info = parse_metadata(raw)
            title = (title or sdir.name).strip()
            lyrics = extract_lyrics_text(raw)
            kws = sorted(set(TW_LYRIC_RE.findall(title + "\n" + lyrics)))

            matched = False
            motif_note = ""
            if rel in EXPLICIT_INCLUDE_RELS:
                matched = True
                motif_note = EXPLICIT_INCLUDE_RELS[rel]
            elif col_id in DEDICATED_TW_COLS:
                matched = True
                motif_note = "專集收錄"
            elif kws:
                matched = True
                motif_note = "、".join(kws[:4])

            if not matched:
                continue

            _, vol_id = resolve_col_and_vol(sdir)
            year = infer_year(col_id, vol_id)
            cat = classify_category(col_id, rel, title, lyrics, kws)
            cleaned_creds = [
                c.strip()
                for c in credits
                if c.strip() and not re.match(r"^(lyricist|composer|arranger)\s*:", c.strip(), re.I)
            ] or [c.strip() for c in credits if c.strip()]
            cr_clean = " ／ ".join(cleaned_creds)
            if len(cr_clean) > 58:
                cr_clean = cr_clean[:57].rstrip(" ／（(") + "…"
            key_meter = f"{info.get('key', '—')} {info.get('meter', '—')}".strip()

            songs.append(
                {
                    "rel": rel,
                    "col": col_id,
                    "vol": get_volume_nav_title(col_id, vol_id),
                    "year": year,
                    "title": title,
                    "credits": cr_clean,
                    "key_meter": key_meter,
                    "cat": cat,
                    "motif": motif_note,
                    "gid": rel_to_gid.get(rel, f"solo::{rel}"),
                }
            )

    # Group duplicates into unique works per category (keep earliest year as representative)
    by_gid: dict[str, list[dict]] = defaultdict(list)
    for s in songs:
        by_gid[s["gid"]].append(s)

    unique_works: list[dict] = []
    for gid, members in by_gid.items():
        members.sort(key=lambda x: (x["year"], x["col"], x["rel"]))
        rep = members[0]
        # Prefer a non-campus/non-mainland category if mixed; otherwise rep's category
        cat = rep["cat"]
        # Collect best credits across members
        best_cr = next((m["credits"] for m in members if m["credits"]), "—")
        # Collect best motif note (prefer explicit note over generic 專集收錄)
        motifs = [m["motif"] for m in members if m["motif"] and m["motif"] != "專集收錄"]
        motif_str = motifs[0] if motifs else rep["motif"]
        unique_works.append(
            {
                "gid": gid,
                "title": rep["title"],
                "year": rep["year"],
                "max_year": max(m["year"] for m in members),
                "cat": cat,
                "credits": best_cr,
                "motif": motif_str,
                "members": members,
            }
        )

    total_occ = len(songs)
    total_unique = len(unique_works)
    cols_covered = sorted({s["col"] for s in songs})
    multi_book_works = [w for w in unique_works if len({m["col"] for m in w["members"]}) >= 2]
    multi_book_works.sort(key=lambda w: (-len({m["col"] for m in w["members"]}), -(w["max_year"] - w["year"]), w["year"]))

    cat_counts_unique = Counter(w["cat"] for w in unique_works)
    cat_counts_occ = Counter(s["cat"] for s in songs)

    lines: list[str] = [
        "---",
        'title: "全站臺灣主題歌曲專題（1910–1944）"',
        f'description: "Re:shoka 全站臺灣主題歌曲總整理：涵蓋 {len(cols_covered)} 套書目、{total_unique} 首不重複臺灣主題曲目（共 {total_occ} 篇次），依山川地誌、歷史儀式、臺灣風物、原住民族音樂、戰時島民歌謠與臺灣校歌七大主題分類索引。"',
        "---",
        "",
        "# 全站臺灣主題歌曲專題（1910–1944）",
        "",
        f"> 本專題由 `scripts/generate_taiwan_themed_songs.py` 依據全站 `.tmd` 曲目、歌詞關鍵意象與跨書目去重資料自動彙整。全站共收錄 **{total_unique} 首**不重複臺灣主題歌曲（跨書目累計 **{total_occ} 篇次**），橫跨 **{len(cols_covered)} 套**日治時期臺灣與日本書目（1910–1944）。",
        "",
        "## 一覽統計",
        "",
        "| 主題分類 | 不重複曲目 | 跨書目總篇次 | 說明 |",
        "| :--- | ---: | ---: | :--- |",
    ]

    for cid, clabel, _cshort, cdesc in CATEGORY_META:
        short_label = clabel.split("、", 1)[1]
        lines.append(f"| [{short_label}](#{cid}) | **{cat_counts_unique[cid]}** | {cat_counts_occ[cid]} | {cdesc} |")
    lines.append(f"| **合計** | **{total_unique}** | **{total_occ}** | 涵蓋 {len(cols_covered)} 套書目 |")
    lines.append("")

    # Mermaid bar chart of unique works by category
    short_labels = [cshort for _, _, cshort, _ in CATEGORY_META]
    counts_list = [cat_counts_unique[cid] for cid, _, _, _ in CATEGORY_META]
    lines += [
        "```mermaid",
        "xychart-beta",
        '    title "全站臺灣主題歌曲分類分布（不重複曲目數）"',
        f"    x-axis [{', '.join(json.dumps(x, ensure_ascii=False) for x in short_labels)}]",
        '    y-axis "曲目數" 0 --> ' + str(max(counts_list) + 10),
        f"    bar [{', '.join(str(c) for c in counts_list)}]",
        "```",
        "",
    ]

    # Cross-textbook Taiwan classics highlight
    lines += [
        "## 跨書目長青臺灣名曲（收錄於 2 套以上書目）",
        "",
        f"共有 **{len(multi_book_works)} 首**臺灣主題歌曲跨越不同書目與年代持續傳唱，最能看見日治時期臺灣在地教材如何從 1915《公學校唱歌集》、1923《新編唱歌教材集》、1929《臺灣の歌》、1930《新定兒童唱歌》一路承襲至 1934–1943《公學校唱歌》《教育所用》《うたのほん》：",
        "",
        "| 曲名 | 跨書目數 | 時代跨度 | 詞曲／出處 | 收錄書目軌跡 |",
        "| :--- | ---: | :--- | :--- | :--- |",
    ]
    for w in multi_book_works:
        col_links = []
        seen_c = set()
        for m in w["members"]:
            if m["col"] in seen_c:
                continue
            seen_c.add(m["col"])
            cname = COL_SHORT_NAMES.get(m["col"], m["col"])
            col_links.append(f"[{cname}]({m['rel']}/index.md)")
        span_str = f"{w['year']}–{w['max_year']}" if w["max_year"] > w["year"] else str(w["year"])
        lines.append(
            f"| **{w['title']}** | {len(seen_c)} | {span_str} | {w['credits'] or '—'} | {' → '.join(col_links)} |"
        )
    lines.append("")

    # Per-category sections
    for cid, clabel, _cshort, cdesc in CATEGORY_META:
        works = [w for w in unique_works if w["cat"] == cid]
        works.sort(key=lambda w: (w["year"], w["members"][0]["col"], w["members"][0]["rel"]))
        lines += [
            f"## {clabel}（{len(works)} 首） {{#{cid}}}",
            "",
            cdesc,
            "",
        ]
        if cid in ("indigenous", "campus"):
            # Group by collection for readability since banjin_no_ongaku (45) and koka/taihoku_koko (48) are large dedicated sets
            by_c: dict[str, list[dict]] = defaultdict(list)
            for w in works:
                by_c[w["members"][0]["col"]].append(w)
            for col_id, cworks in by_c.items():
                ctitle = COLLECTION_TITLES.get(col_id, COL_SHORT_NAMES.get(col_id, col_id))
                lines += [
                    f"### {ctitle}（{len(cworks)} 首）",
                    "",
                    "| 曲名 | 年代 | 冊別 | 詞曲／出處 |",
                    "| :--- | :---: | :--- | :--- |",
                ]
                for w in cworks:
                    m0 = w["members"][0]
                    lines.append(
                        f"| [{w['title']}]({m0['rel']}/index.md) | {w['year']} | {m0['vol']} | {w['credits'] or '—'} |"
                    )
                lines.append("")
        else:
            lines += [
                "| 曲名 | 初見年代 | 臺灣意象／關鍵詞 | 詞曲／出處 | 收錄書目 |",
                "| :--- | :---: | :--- | :--- | :--- |",
            ]
            for w in works:
                col_links = []
                seen_c = set()
                for m in w["members"]:
                    if m["col"] in seen_c:
                        continue
                    seen_c.add(m["col"])
                    cname = COL_SHORT_NAMES.get(m["col"], m["col"])
                    col_links.append(f"[{cname}]({m['rel']}/index.md)")
                lines.append(
                    f"| **{w['title']}** | {w['year']} | {w['motif']} | {w['credits'] or '—'} | {'、'.join(col_links)} |"
                )
            lines.append("")

    OUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(
        f"Wrote {OUT_PATH}: {total_unique} unique Taiwan-themed songs "
        f"({total_occ} occurrences across {len(cols_covered)} collections, "
        f"{len(multi_book_works)} cross-textbook works)."
    )


if __name__ == "__main__":
    main()
