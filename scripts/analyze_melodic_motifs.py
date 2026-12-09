#!/usr/bin/env python3
"""Generate docs/melodic_motifs.md: corpus-wide melodic motif, anacrusis/downbeat incipit,
cadence, era distinctiveness, and composer fingerprint analysis across deduplicated Re:shoka TMD scores."""

from __future__ import annotations

from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = REPO_ROOT / "docs"
OUTPUT_MD = DOCS_ROOT / "melodic_motifs.md"
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from generate_duplicate_songs import load_all_song_entries

NOTE_TOKEN_RE = re.compile(r"^([1-7])([',]?)([\^_]*)$")
BLOCK_COMMENT_RE = re.compile(r"/\*.*?\*/", re.S)
INLINE_DIRECTIVE_RE = re.compile(r"\{[^}]*\}")
CHORD_RE = re.compile(r"\[[^\]]*\]")
TUPLET_SUFFIX_RE = re.compile(r"%\([^)]*\)")
METER_RE = re.compile(r"<\s*(\d+)\s*/\s*(\d+)\s*>")
GRID_RE = re.compile(r"^<(\d+)\*>$")
TRACK_HEADER_RE = re.compile(
    r"^\s*([A-Za-z0-9_]+)\s*:\s*([A-Za-z0-9_\-]+)(?:\[[^\]]*\])?\s*@[^\{]*\{",
    re.M,
)

DEGREE_TO_ABC = {
    "1": "C",
    "2": "D",
    "3": "E",
    "4": "F",
    "5": "G",
    "6": "A",
    "7": "B",
}


def parse_note_token(tok: str) -> tuple[int, str, int] | None:
    m = NOTE_TOKEN_RE.match(tok)
    if not m:
        return None
    deg = int(m.group(1))
    acc = m.group(2)
    oct_str = m.group(3)
    oct_shift = oct_str.count("^") - oct_str.count("_")
    return (deg, acc, oct_shift)


def format_note_token(deg: int, acc: str, oct_shift: int) -> str:
    if oct_shift > 0:
        oct_str = "^" * oct_shift
    elif oct_shift < 0:
        oct_str = "_" * (-oct_shift)
    else:
        oct_str = ""
    return f"{deg}{acc}{oct_str}"


def normalize_motif_octave(motif: tuple[str, ...]) -> tuple[str, ...]:
    """Shift an entire motif by whole octaves so equivalent movable-do contours
    across ?=C (e.g. '5 1^ 2^ 3^') and ?=G ('5_ 1 2 3') merge cleanly."""
    parsed = [parse_note_token(t) for t in motif]
    if any(p is None for p in parsed):
        return motif
    best_k = 0
    best_score = (10**9, 10**9)
    octs = [p[2] for p in parsed]  # type: ignore[index]
    for k in range(-3, 4):
        shifted = [o + k for o in octs]
        abs_sum = sum(abs(o) for o in shifted)
        high_pen = sum(1 for o in shifted if o > 0)
        low_pen = sum(2 for o in shifted if o < -1)
        score = (abs_sum + low_pen, high_pen)
        if score < best_score:
            best_score = score
            best_k = k
    return tuple(format_note_token(p[0], p[1], p[2] + best_k) for p in parsed)  # type: ignore[index]


def extract_phrases_and_anacrusis(tmd_path: Path) -> tuple[list[list[str]], bool]:
    """Extract main-melody scale-degree phrases split by rests '0' OR long notes
    (>= 2.0 quarter-note beats; >= 1.5 beats in 6/8), and detect anacrusis (pickup)."""
    text = tmd_path.read_text(encoding="utf-8", errors="ignore")
    text = BLOCK_COMMENT_RE.sub("", text)

    # Determine meter (beats per measure in quarter notes)
    meter_m = METER_RE.search(text)
    if meter_m:
        num, den = int(meter_m.group(1)), int(meter_m.group(2))
        bar_qbeats = num * (4.0 / den)
        is_compound = (den == 8 and num in (6, 9, 12))
    else:
        bar_qbeats = 4.0
        is_compound = False

    long_note_threshold = 1.5 if is_compound else 2.0

    phrases: list[list[str]] = []
    pos = 0
    found_main = False
    is_anacrusis = False
    checked_first_event = False

    while True:
        m = TRACK_HEADER_RE.search(text, pos)
        if not m:
            break
        inst = m.group(2)
        brace_start = m.end()
        depth = 1
        i = brace_start
        while i < len(text) and depth > 0:
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
            i += 1
        body = text[brace_start : i - 1]
        pos = i

        if inst not in ("Piano", "Vocal", "Melody", "Soprano", "Voice"):
            continue
        found_main = True

        grid = 4
        # Collect (kind, value, qbeats) events in order
        events: list[tuple[str, str, float]] = []
        for raw_line in body.splitlines():
            line = raw_line.strip()
            if not line:
                continue
            if re.match(r"^L\d*\|", line):
                continue
            gm = GRID_RE.match(line)
            if gm:
                grid = int(gm.group(1))
                continue
            line = INLINE_DIRECTIVE_RE.sub(" ", line)
            line = CHORD_RE.sub(" ", line)
            line = TUPLET_SUFFIX_RE.sub(" ", line)
            line = line.replace("(", " ").replace(")", " ").replace("|", " ")
            unit_q = 4.0 / grid
            for tok in line.split():
                if tok == "-":
                    if events:
                        k, v, dur = events[-1]
                        events[-1] = (k, v, dur + unit_q)
                    continue
                if tok == "0":
                    events.append(("rest", "0", unit_q))
                    continue
                if "+" in tok:
                    tok = tok.split("+")[0]
                if NOTE_TOKEN_RE.match(tok):
                    events.append(("note", tok, unit_q))

        # Detect anacrusis on the very first main track
        if not checked_first_event and events:
            checked_first_event = True
            leading_rest = 0.0
            for k, _, dur in events:
                if k == "rest":
                    leading_rest += dur
                else:
                    break
            # Pickup measure: starts with rest shorter than 1 full bar (e.g. 0 0 0 5_ in 4/4)
            if 0.0 < leading_rest < bar_qbeats - 0.01:
                is_anacrusis = True

        # Segment phrases: split on rest OR after any long note (>= threshold),
        # so pickup notes following a long cadence note naturally start the next phrase.
        current: list[str] = []
        for k, v, dur in events:
            if k == "rest":
                if current:
                    phrases.append(current)
                    current = []
                continue
            current.append(v)
            if dur >= long_note_threshold - 1e-6:
                phrases.append(current)
                current = []
        if current:
            phrases.append(current)

    return (phrases if found_main else []), is_anacrusis


def collapse_repeats(seq: list[str]) -> list[str]:
    out: list[str] = []
    for x in seq:
        if not out or out[-1] != x:
            out.append(x)
    return out


def ngrams_from_phrases(
    phrases: list[list[str]], n: int, collapse: bool = False
) -> set[tuple[str, ...]]:
    grams: set[tuple[str, ...]] = set()
    for ph in phrases:
        seq = collapse_repeats(ph) if collapse else ph
        if len(seq) < n:
            continue
        for i in range(len(seq) - n + 1):
            grams.add(normalize_motif_octave(tuple(seq[i : i + n])))
    return grams


def parse_composer(tmd_path: Path) -> list[str]:
    text = tmd_path.read_text(encoding="utf-8", errors="ignore")
    composers: list[str] = []
    for line in text.splitlines()[:35]:
        m = re.match(r'^\s*~\s*"([^"]+)"', line)
        if not m:
            continue
        val = m.group(1)
        if any(k in val for k in ("作曲：", "曲：", "composer:")):
            c = re.split(r"[:：]", val, maxsplit=1)[1].strip()
            if any(k in c for k in ("一條慎三郎", "一條愼三郎", "一条慎三郎", "宮島慎三郎", "宮島愼三郎")):
                composers.append("一條慎三郎（宮島慎三郎）")
            elif "赤尾寅吉" in c:
                composers.append("赤尾寅吉")
            elif "岡野貞一" in c:
                composers.append("岡野貞一")
            elif "本居長世" in c:
                composers.append("本居長世")
            elif "中山晉平" in c or "中山晋平" in c:
                composers.append("中山晉平")
            elif "梁田貞" in c:
                composers.append("梁田貞")
            elif "弘田龍太郎" in c:
                composers.append("弘田龍太郎")
            elif "小松耕輔" in c:
                composers.append("小松耕輔")
            elif "田村虎藏" in c or "田村虎蔵" in c:
                composers.append("田村虎藏")
    return list(dict.fromkeys(composers))


def era_bucket(year: int) -> str:
    if year <= 1911:
        return "明治期（1881–1911）"
    if year <= 1926:
        return "大正期（1912–1926）"
    return "昭和期（1927–1945）"


def song_link(s: dict) -> str:
    return f"[{s['title']}（{s['year']}）]({s['rel_dir']}/index.md)"


def main() -> None:
    entries = load_all_song_entries(DOCS_ROOT)
    dup_data = json.loads((DOCS_ROOT / "duplicate_songs.json").read_text(encoding="utf-8"))
    starmap = json.loads((DOCS_ROOT / "starmap_data.json").read_text(encoding="utf-8"))

    starmap_meta: dict[str, dict] = {node["id"]: node for node in starmap.get("nodes", [])}

    rel_to_dup_gid: dict[str, str] = {}
    for g in dup_data.get("duplicate_groups", []):
        gid = g["id"]
        for item in g["entries"]:
            rel_to_dup_gid[item["rel_dir"]] = gid

    by_group: dict[str, list] = defaultdict(list)
    singles = []
    for e in entries:
        gid = rel_to_dup_gid.get(e.rel_dir)
        if gid:
            by_group[gid].append(e)
        else:
            singles.append(e)

    def get_year(rel_dir: str) -> int:
        node = starmap_meta.get(rel_dir)
        if node and node.get("y"):
            return int(node["y"])
        return 1930

    unique_entries = list(singles)
    for gid, group_entries in by_group.items():
        group_entries.sort(key=lambda x: (get_year(x.rel_dir), x.rel_dir))
        unique_entries.append(group_entries[0])

    songs = []
    for e in unique_entries:
        cands = sorted(
            p for p in (DOCS_ROOT / e.rel_dir).glob("*.tmd")
            if not p.name.endswith("_piano.tmd")
        )
        if not cands:
            continue
        tmd_path = cands[0]
        phrases, is_anacrusis = extract_phrases_and_anacrusis(tmd_path)
        flat = [n for ph in phrases for n in ph]
        if len(flat) < 6:
            continue
        year = get_year(e.rel_dir)
        songs.append({
            "rel_dir": e.rel_dir,
            "title": e.raw_title,
            "year": year,
            "era": era_bucket(year),
            "anacrusis": is_anacrusis,
            "composers": parse_composer(tmd_path),
            "phrases": phrases,
            "flat": flat,
            "collapsed": collapse_repeats(flat),
        })

    songs.sort(key=lambda s: (s["year"], s["rel_dir"]))
    N = len(songs)
    anacrusis_total = sum(1 for s in songs if s["anacrusis"])
    total_phrases = sum(len(s["phrases"]) for s in songs)

    lines: list[str] = [
        "---",
        f'title: "全庫常用樂句主題與作曲家旋律指紋分析（去重後 {N} 首唯一曲目）"',
        f'description: "利用 Re:shōka 純文字首調 TMD 樂譜資料集，對去重後 {N} 首 1881–1945 年臺灣、日本與朝鮮唱歌教材進行長音與休止符斷句、相對八度歸一化旋律分析，整理常用樂句主題、強拍與弱起起句公式、終止式、明治／大正／昭和時代分水嶺，以及一條慎三郎、赤尾寅吉、梁田貞、中山晉平等作曲家的招牌旋律指紋。"',
        'keywords: "旋律動機, 樂句主題, 弱起拍, n-gram, 首調簡譜, TMD, 計算音樂學, 一條慎三郎, 赤尾寅吉, 梁田貞, 中山晉平, 日治時期唱歌"',
        "---",
        "",
        "# 全庫常用樂句主題與作曲家旋律指紋分析",
        "",
        f"本專題利用 Re:shōka 全庫純文字 **TMD 首調樂譜**，針對去重後的 **{N:,} 首唯一曲目**（1881–1945 年，共切分出 **{total_phrases:,} 個樂句**）進行計算音樂學統計，分析跨時代唱歌教材中最常反覆出現的旋律動機、強拍與弱起起句、終止式慣用語，以及不同時代與作曲家之間的風格指紋。",
        "",
        "## 一、樂句切分與計算方法",
        "",
        f"1. **跨冊去重**：依據[全站歌曲去重統計](duplicate_songs.md)，每個重複收錄群組僅保留最早出版的 1 首代表曲（共計 {N:,} 首有效唯一曲目），避免高頻官定曲過度放大權重。",
        "2. **長音＋休止符自然斷句（保留弱起歸屬）**：僅解析原譜主旋律軌（排除鋼琴伴奏譜），遇到**休止符 `0`** 或 **長音收束**（單音時值 ≥ 2 拍，如二分／附點二分／全音符；`6/8` 拍下 ≥ 1.5 拍）時，於長音結束後切斷樂句。此做法不硬切小節線，使緊接在長音或休止符之後的**弱起音（Anacrusis）**自然歸屬至下一樂句的開頭，避免前句尾音與次句起音誤拼。",
        "3. **相對八度歸一化（Movable-Do Octave Normalization）**：TMD 本身採首調相對音高（`1`–`7`），但不同調號（如 `?= C` 與 `?= G`）會因兒童音域配置而使同一條旋律輪廓相差一個八度記號（例如 `5 1^ 2^ 3^` 與 `5_ 1 2 3`）。本分析保留各音間的真實上下行方向，並將整組動機平移至統一基準八度，使相同旋律輪廓得以正確合併。",
        "4. **旋律骨架與曲目覆蓋數**：折疊連續相同音高（凸顯純音高走向），並以**出現於幾首不同曲目（Document Frequency）**排名，確保單曲內的反覆不扭曲全庫比例。",
        "",
        "---",
        "",
        "## 二、全庫最常見樂句主題（已排除跨句誤拼）",
        "",
    ]

    global_top5_collapsed: list[tuple[tuple[str, ...], int]] = []
    for label, n in [
        ("1. 最常見 4 音旋律骨架", 4),
        ("2. 最常見 5 音旋律骨架", 5),
        ("3. 最常見 6 音旋律骨架", 6),
    ]:
        df: Counter[tuple[str, ...]] = Counter()
        examples: dict[tuple[str, ...], list[str]] = defaultdict(list)
        for s in songs:
            for g in ngrams_from_phrases(s["phrases"], n, collapse=True):
                df[g] += 1
                if len(examples[g]) < 3:
                    examples[g].append(song_link(s))
        if n == 5:
            global_top5_collapsed = df.most_common(6)
        lines.append(f"### {label}\n")
        lines.append("| 排名 | 樂句骨架（首調簡譜） | 出現曲數 | 全庫佔比 | 代表曲目 |")
        lines.append("| :-: | :--- | ---: | ---: | :--- |")
        for rank, (g, cnt) in enumerate(df.most_common(10), 1):
            lines.append(
                f"| {rank} | `{' '.join(g)}` | {cnt} | {cnt / N * 100:.1f}% | {'、'.join(examples[g])} |"
            )
        lines.append("")

    if global_top5_collapsed:
        abc_parts = ["X:1", "T:全庫最常見 5 音旋律骨架 Top 6（以 C 大調首調示意）", "L:1/4", "K:C"]
        bar_strs = []
        for rank, (g, cnt) in enumerate(global_top5_collapsed, 1):
            note_tokens = []
            for tok in g:
                p = parse_note_token(tok)
                if not p:
                    continue
                deg, acc, oct_shift = p
                acc_abc = "^" if acc == "'" else ("_" if acc == "," else "")
                letter = DEGREE_TO_ABC[str(deg)]
                if oct_shift == 0:
                    note = letter
                elif oct_shift == 1:
                    note = letter.lower()
                elif oct_shift >= 2:
                    note = letter.lower() + ("'" * (oct_shift - 1))
                else:
                    note = letter + ("," * (-oct_shift))
                note_tokens.append(acc_abc + note)
            bar_strs.append(f'"#{rank} ({cnt}首)" ' + " ".join(note_tokens))
        abc_parts.append("| " + " | ".join(bar_strs[:3]) + " |")
        abc_parts.append("| " + " | ".join(bar_strs[3:6]) + " |]")
        lines.append("```abc")
        lines.extend(abc_parts)
        lines.append("```\n")

    # 3. Anacrusis vs Downbeat Incipits & Cadences
    lines.append("---\n")
    lines.append("## 三、弱起拍比例、起句公式（Incipit）與終止式（Cadence）\n")
    lines.append(
        f"全庫 {N:,} 首唯一曲目中，採**弱起拍（Anacrusis）**開頭者共 **{anacrusis_total} 首（{anacrusis_total / N * 100:.1f}%）**，採**強拍起句**者共 **{N - anacrusis_total} 首（{(N - anacrusis_total) / N * 100:.1f}%）**。\n"
    )

    # Era anacrusis breakdown
    lines.append("| 時代 | 唯一曲數 | 弱起拍曲數 | 弱起拍比例 |")
    lines.append("| :--- | ---: | ---: | ---: |")
    for era in ["明治期（1881–1911）", "大正期（1912–1926）", "昭和期（1927–1945）"]:
        es = [s for s in songs if s["era"] == era]
        ea = sum(1 for s in es if s["anacrusis"])
        lines.append(f"| {era} | {len(es)} | {ea} | {ea / max(len(es), 1) * 100:.1f}% |")
    lines.append("")

    for title, subset, fn in [
        ("1. 弱起拍起句骨架 Top 8（開頭前 4 音）", [s for s in songs if s["anacrusis"]], lambda s: normalize_motif_octave(tuple(s["collapsed"][:4]))),
        ("2. 強拍起句骨架 Top 8（開頭前 4 音）", [s for s in songs if not s["anacrusis"]], lambda s: normalize_motif_octave(tuple(s["collapsed"][:4]))),
        ("3. 最常見終止式骨架 Top 10（結尾末 4 音）", songs, lambda s: normalize_motif_octave(tuple(s["collapsed"][-4:]))),
    ]:
        c: Counter[tuple[str, ...]] = Counter()
        ex: dict[tuple[str, ...], list[str]] = defaultdict(list)
        for s in subset:
            g = fn(s)
            if len(g) == 4:
                c[g] += 1
                if len(ex[g]) < 3:
                    ex[g].append(song_link(s))
        limit = 10 if "終止式" in title else 8
        denom = max(len(subset), 1)
        lines.append(f"### {title}\n")
        lines.append("| 排名 | 樂句公式 | 曲數 | 該類佔比 | 代表曲目 |")
        lines.append("| :-: | :--- | ---: | ---: | :--- |")
        for rank, (g, cnt) in enumerate(c.most_common(limit), 1):
            lines.append(
                f"| {rank} | `{' '.join(g)}` | {cnt} | {cnt / denom * 100:.1f}% | {'、'.join(ex[g])} |"
            )
        lines.append("")

    # 4. Era distinctiveness
    global_df4: Counter[tuple[str, ...]] = Counter()
    era_df4: dict[str, Counter[tuple[str, ...]]] = defaultdict(Counter)
    era_counts: Counter[str] = Counter()
    for s in songs:
        era_counts[s["era"]] += 1
        for g in ngrams_from_phrases(s["phrases"], 4, collapse=True):
            global_df4[g] += 1
            era_df4[s["era"]][g] += 1

    lines.append("---\n")
    lines.append("## 四、三個時代的旋律分水嶺（相對全庫提升倍率 Lift）\n")
    lines.append(
        "以各時代出現比例除以全庫平均比例（**提升倍率 Lift**，門檻至少出現於 10 首曲目），可觀察明治、大正、昭和三個時期最具代表性的音階與跳進語彙轉變：\n"
    )
    for era in ["明治期（1881–1911）", "大正期（1912–1926）", "昭和期（1927–1945）"]:
        ec = era_counts[era]
        scored = []
        for g, cnt in era_df4[era].items():
            if cnt < 10:
                continue
            p_era = cnt / ec
            p_all = global_df4[g] / N
            lift = p_era / p_all
            scored.append((lift, cnt, p_era * 100, p_all * 100, g))
        scored.sort(reverse=True)
        lines.append(f"### {era}（共 {ec} 首唯一曲目）\n")
        lines.append("| 排名 | 4 音旋律骨架 | 該期曲數 | 該期佔比 | 全庫佔比 | 提升倍率 |")
        lines.append("| :-: | :--- | ---: | ---: | ---: | ---: |")
        for rank, (lift, cnt, pe, pa, g) in enumerate(scored[:8], 1):
            lines.append(
                f"| {rank} | `{' '.join(g)}` | {cnt} | {pe:.1f}% | {pa:.1f}% | **{lift:.2f}×** |"
            )
        lines.append("")

    # 5. Composer signatures
    comp_songs: dict[str, list] = defaultdict(list)
    for s in songs:
        for comp in s["composers"]:
            comp_songs[comp].append(s)

    lines.append("---\n")
    lines.append("## 五、主要作曲家「旋律指紋」（Lift 排序，唯一曲目 ≥ 10 首）\n")
    lines.append(
        "以下統計站內具明確署名且唯一曲目達 10 首以上之作曲家，列出其作品中相較全庫平均出現倍率最高的 4 音旋律骨架（門檻至少出現於該作者 4 首不同作品）：\n"
    )

    priority = {"一條慎三郎（宮島慎三郎）": 0, "赤尾寅吉": 1}
    sorted_comps = sorted(
        [(c, sl) for c, sl in comp_songs.items() if len(sl) >= 10],
        key=lambda kv: (priority.get(kv[0], 10), -len(kv[1])),
    )
    for comp, csongs in sorted_comps:
        cdf: Counter[tuple[str, ...]] = Counter()
        cex: dict[tuple[str, ...], list[str]] = defaultdict(list)
        c_ana = sum(1 for s in csongs if s["anacrusis"])
        for s in csongs:
            for g in ngrams_from_phrases(s["phrases"], 4, collapse=True):
                cdf[g] += 1
                if len(cex[g]) < 3:
                    cex[g].append(song_link(s))
        scored = []
        for g, cnt in cdf.items():
            if cnt < 4:
                continue
            p_c = cnt / len(csongs)
            p_all = global_df4[g] / N
            lift = p_c / p_all
            scored.append((lift, cnt, p_c * 100, p_all * 100, g))
        scored.sort(reverse=True)
        lines.append(f"### {comp}（唯一曲目 {len(csongs)} 首，弱起拍 {c_ana} 首／{c_ana / len(csongs) * 100:.0f}%）\n")
        lines.append("| 排名 | 招牌骨架 | 出現曲數 | 作者佔比 | 全庫佔比 | 倍率 | 代表曲目 |")
        lines.append("| :-: | :--- | ---: | ---: | ---: | ---: | :--- |")
        for rank, (lift, cnt, pc, pa, g) in enumerate(scored[:6], 1):
            lines.append(
                f"| {rank} | `{' '.join(g)}` | {cnt} | {pc:.1f}% | {pa:.1f}% | **{lift:.2f}×** | {'、'.join(cex[g])} |"
            )
        lines.append("")

    lines.append("---\n")
    lines.append(
        "> 本頁由 `scripts/analyze_melodic_motifs.py` 自動統計生成。若要查詢單一曲目或依歌名／歌詞檢索，請見[智慧曲目檢索](search/index.html)或[歌謠星圖](starmap/index.html)。\n"
    )

    OUTPUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated {OUTPUT_MD} ({N} unique songs, {total_phrases} phrases, {anacrusis_total} anacrusis).")


if __name__ == "__main__":
    main()
