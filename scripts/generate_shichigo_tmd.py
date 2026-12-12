#!/usr/bin/env python3
"""TMD 七五調（7-5-7-5）五聲音階唱歌產生器。

依經典明治・大正・昭和唱歌（如《鐵道唱歌》《臺灣周遊唱歌》《公學校唱歌》）的
七五調四小節句型：
    | x x x x | x x x - | x x x x | x - - - |
以ヨナ抜き五聲音階（大調 1-2-3-5-6 或小調 6_-1-2-3-5）進行起承轉合旋律生成，
並保證最後一句穩定回到主音（大調 1 / 小調 6_）。

範例：
    python3 scripts/generate_shichigo_tmd.py
    python3 scripts/generate_shichigo_tmd.py --seed 1934 --key G --tempo 108 --piano --out scratch/demo_shichigo.tmd
    python3 scripts/generate_shichigo_tmd.py --scale minor --title "夕暮の旅" --lyrics "ゆふぐれせまる/やまみちに/かぜふきわたり/とほきかげ"
"""

from __future__ import annotations

import argparse
import random
import subprocess
import sys
from pathlib import Path

# Pentatonic pitch ladders (ordered low -> high)
# Major (ヨナ抜き長音階): 5_ 6_ 1 2 3 5 6 1^ 2^   (tonic index = 2 -> "1")
# Minor (ヨナ抜き短音階): 3_ 5_ 6_ 1 2 3 5 6     (tonic index = 2 -> "6_")
SCALES: dict[str, dict] = {
    "major": {
        "name": "ヨナ抜き長音階（大調五聲）",
        "notes": ["5_", "6_", "1", "2", "3", "5", "6", "1^", "2^"],
        "tonic_idx": 2,          # 1
        "start_idxs": [2, 4, 5], # 1, 3, 5
        "cadences": {
            "open": [3, 4, 5],   # 2, 3, 5
            "half": [3, 5],      # 2, 5
            "high": [5, 6, 7],   # 5, 6, 1^
            "final": [2],        # 1 (主音)
        },
        "chords": {
            # map scale degree -> classic Shoka diatonic chord (I, IV, V)
            "1": "1", "3": "1", "5": "1",
            "2": "5", "5_": "5",
            "6": "4", "6_": "4", "1^": "1", "2^": "5",
        },
        "bass": {
            "1": ("1__", "5__"),
            "4": ("4__", "1_"),
            "5": ("5__", "2_"),
        },
        "rh_voicing": {
            "1": "1_+3_+5_",
            "4": "1_+4_+6_",
            "5": "7__+2_+5_",
        },
    },
    "minor": {
        "name": "ヨナ抜き短音階（小調五聲）",
        "notes": ["3_", "5_", "6_", "1", "2", "3", "5", "6"],
        "tonic_idx": 2,          # 6_
        "start_idxs": [2, 3, 5], # 6_, 1, 3
        "cadences": {
            "open": [3, 4, 5],   # 1, 2, 3
            "half": [5, 0],      # 3, 3_
            "high": [5, 6, 7],   # 3, 5, 6
            "final": [2],        # 6_ (主音)
        },
        "chords": {
            "6_": "6m", "1": "6m", "3": "6m", "6": "6m",
            "2": "2m", "5": "3m", "5_": "3m", "3_": "3m",
        },
        "bass": {
            "6m": ("6___", "3__"),
            "2m": ("2__", "6__"),
            "3m": ("3__", "7__"),
        },
        "rh_voicing": {
            "6m": "6__+1_+3_",
            "2m": "6__+2_+4_",
            "3m": "7__+3_+5_",
        },
    },
}

# Built-in 7-5 Japanese/Taiwanese Shoka-flavored lyric bank (7 morae / 5 morae)
SEVEN_MORAE = [
    "あさひかがやく", "みどりのかぜに", "やまのこずゑに", "うみのかなたに",
    "はるののべには", "なつのそらには", "あきのつきかげ", "とほきみやまの",
    "しろきくもゆく", "こがはのほとり", "たかさごのしま", "みなみのくにの",
    "にひたかやまの", "やしのこかげに", "すゐぎうあゆむ", "だいしやはしる",
    "かねのねひびく", "とりもうたへる", "はなもさきみち", "みちをすすめば",
]

FIVE_MORAE = [
    "かぜすずし", "そらはれて", "うたひゆく", "ひかりさす",
    "こゑたかく", "ゆめはるか", "みちとほし", "くもながる",
    "なみしづか", "やま青し", "はなさきぬ", "あさぼらけ",
    "ゆふまぐれ", "ともどちよ", "いざゆかん", "こころはれ",
]

TITLE_PREFIXES = ["春の", "夏の", "朝の", "南の", "高砂", "新高山", "野邊の", "海邊の", "旅の", "希望の"]
TITLE_SUFFIXES = ["唱歌", "行進", "風景", "うた", "こみち", "そよ風", "ひかり", "旅路"]


def split_morae(text: str) -> list[str]:
    """Split Japanese kana string into morae (keeping small ゃゅょっァィゥェォ attached)."""
    small = set("ゃゅょぁぃぅぇぉャュョァィゥェォー")
    out: list[str] = []
    for ch in text.strip().replace(" ", "").replace("　", ""):
        if ch in small and out:
            out[-1] += ch
        else:
            out.append(ch)
    return out


def pad_or_trim(morae: list[str], target: int) -> list[str]:
    if len(morae) >= target:
        return morae[:target]
    return morae + ["ー"] * (target - len(morae))


def choose_next_idx(
    rng: random.Random,
    cur: int,
    low: int,
    high: int,
    target: int | None = None,
    steps_left: int = 1,
) -> int:
    """Pick next pentatonic index with authentic Shoka stepwise-dominant contour."""
    candidates: list[tuple[int, float]] = []
    for nxt in range(low, high + 1):
        diff = abs(nxt - cur)
        if diff > 3:
            continue
        # Stepwise motion preferred; avoid excessive static repetition
        if diff == 0:
            w = 1.6
        elif diff == 1:
            w = 6.5
        elif diff == 2:
            w = 2.4
        else:
            w = 0.7

        if target is not None:
            dist_after = abs(nxt - target)
            # Ensure we can still reach target in remaining steps
            if dist_after > steps_left * 2:
                continue
            if steps_left <= 2:
                if dist_after == 0 and steps_left == 0:
                    w *= 10.0
                elif dist_after <= steps_left:
                    w *= 3.0
                else:
                    w *= 0.25
        candidates.append((nxt, w))

    if not candidates:
        return max(low, min(high, target if target is not None else cur))

    idxs, weights = zip(*candidates)
    return rng.choices(idxs, weights=weights, k=1)[0]


def generate_phrase(
    rng: random.Random,
    scale_cfg: dict,
    role: str,
    prev_end_idx: int | None = None,
) -> list[str]:
    """Generate 12 pitch tokens for one 7-5 phrase:
    Bar 1 (4) | Bar 2 (3 + '-') | Bar 3 (4) | Bar 4 (1 + '- - -')
    """
    notes = scale_cfg["notes"]
    n_len = len(notes)

    if role == "high":
        low, high = max(2, n_len - 5), n_len - 1
    else:
        low, high = 0, min(n_len - 2, 6)

    end_idx = rng.choice(scale_cfg["cadences"][role])

    if prev_end_idx is None:
        start_idx = rng.choice(scale_cfg["start_idxs"])
    elif role == "high":
        start_idx = rng.choice([i for i in range(max(4, low), min(high + 1, n_len))])
    else:
        start_idx = choose_next_idx(rng, prev_end_idx, low, high)

    # 12 sounding notes total: 7 (first half: 4 + 3) + 5 (second half: 4 + 1)
    idxs = [start_idx]
    # First 7 notes (indices 0..6): aim for a pleasant mid-phrase resting pitch on index 6
    mid_targets = [i for i in range(low, high + 1) if i != start_idx]
    mid_target = rng.choice(mid_targets)
    for pos in range(1, 7):
        left = 6 - pos
        nxt = choose_next_idx(rng, idxs[-1], low, high, target=mid_target, steps_left=left)
        idxs.append(nxt)

    # Last 5 notes (indices 7..11): lead smoothly into end_idx
    for pos in range(7, 11):
        left = 11 - pos
        nxt = choose_next_idx(rng, idxs[-1], low, high, target=end_idx, steps_left=left)
        idxs.append(nxt)

    # For final phrase, prefer classic stepwise descent (2 -> 1) or rising (5_ -> 1) into tonic
    if role == "final":
        tonic = scale_cfg["tonic_idx"]
        penultimate_opts = [i for i in (tonic + 1, tonic - 1, tonic + 2) if 0 <= i < n_len]
        if abs(idxs[-1] - tonic) > 2 or idxs[-1] == tonic:
            idxs[-1] = rng.choice(penultimate_opts)
        idxs.append(tonic)
    else:
        idxs.append(end_idx)

    return [notes[i] for i in idxs]


def build_lyrics(rng: random.Random, num_phrases: int, custom_lyrics: str | None) -> list[tuple[list[str], list[str]]]:
    """Return list of (7-mora list, 5-mora list) per phrase."""
    if custom_lyrics:
        chunks = [c.strip() for c in custom_lyrics.replace("\n", "/").split("/") if c.strip()]
        pairs: list[tuple[list[str], list[str]]] = []
        for i in range(0, len(chunks), 2):
            seven = pad_or_trim(split_morae(chunks[i]), 7)
            five = pad_or_trim(split_morae(chunks[i + 1]) if i + 1 < len(chunks) else [], 5)
            pairs.append((seven, five))
        while len(pairs) < num_phrases:
            pairs.append((pad_or_trim(split_morae(rng.choice(SEVEN_MORAE)), 7),
                          pad_or_trim(split_morae(rng.choice(FIVE_MORAE)), 5)))
        return pairs[:num_phrases]

    used_7 = rng.sample(SEVEN_MORAE, k=min(num_phrases, len(SEVEN_MORAE)))
    used_5 = rng.sample(FIVE_MORAE, k=min(num_phrases, len(FIVE_MORAE)))
    return [
        (pad_or_trim(split_morae(used_7[i % len(used_7)]), 7),
         pad_or_trim(split_morae(used_5[i % len(used_5)]), 5))
        for i in range(num_phrases)
    ]


def format_phrase_bars(pitches: list[str], dotted: bool) -> str:
    """Format 12 pitches into 4 bars:
    Standard <4*>: | x x x x | x x x - | x x x x | x - - - |
    Dotted   <16*>: classic Tetsudo Shoka dotted-8th + 16th march bounce!
    """
    b1, b2, b3, b4 = pitches[0:4], pitches[4:7], pitches[7:11], pitches[11]
    if not dotted:
        return (
            f"| {b1[0]} {b1[1]} {b1[2]} {b1[3]} "
            f"| {b2[0]} {b2[1]} {b2[2]} - "
            f"| {b3[0]} {b3[1]} {b3[2]} {b3[3]} "
            f"| {b4} - - - |"
        )
    # Dotted march in <16*> (16 sixteenth-note slots per 4/4 bar -> each pair = 3+1 + 3+1? No: 4 beats = 16 units -> pair of beats = 6+2)
    def pair_bounce(a: str, b: str) -> str:
        return f"{a} - - - - - {b} -"

    def bar_4(xs: list[str]) -> str:
        return f"{pair_bounce(xs[0], xs[1])} {pair_bounce(xs[2], xs[3])}"

    def bar_3(xs: list[str]) -> str:
        return f"{pair_bounce(xs[0], xs[1])} {xs[2]} - - - - - - -"

    bar_1 = f"{b4} - - - - - - - - - - - - - - -"
    return f"| {bar_4(b1)} | {bar_3(b2)} | {bar_4(b3)} | {bar_1} |"


def format_lyric_bars(seven: list[str], five: list[str], dotted: bool) -> str:
    b1, b2, b3, b4 = seven[0:4], seven[4:7], five[0:4], five[4]
    if not dotted:
        return (
            f"L1| {b1[0]} {b1[1]} {b1[2]} {b1[3]} "
            f"| {b2[0]} {b2[1]} {b2[2]} - "
            f"| {b3[0]} {b3[1]} {b3[2]} {b3[3]} "
            f"| {b4} - - - |"
        )

    def pair_bounce(a: str, b: str) -> str:
        return f"{a} - - - - - {b} -"

    def bar_4(xs: list[str]) -> str:
        return f"{pair_bounce(xs[0], xs[1])} {pair_bounce(xs[2], xs[3])}"

    def bar_3(xs: list[str]) -> str:
        return f"{pair_bounce(xs[0], xs[1])} {xs[2]} - - - - - - -"

    bar_1 = f"{b4} - - - - - - - - - - - - - - -"
    return f"L1| {bar_4(b1)} | {bar_3(b2)} | {bar_4(b3)} | {bar_1} |"


def harmonize_phrase(pitches: list[str], scale_cfg: dict, is_final: bool) -> tuple[str, str]:
    """Generate simple 4-bar Meiji Shoka piano accompaniment (Piano2 + PianoLH) in <4*>."""
    chord_map = scale_cfg["chords"]
    bass_map = scale_cfg["bass"]
    rh_map = scale_cfg["rh_voicing"]
    tonic_chord = chord_map[scale_cfg["notes"][scale_cfg["tonic_idx"]]]

    # Pick 1 chord per 2 beats (bars 1-3) and 1 tonic/cadence chord on bar 4
    bar_chords = [
        (chord_map[pitches[0]], chord_map[pitches[2]]),
        (chord_map[pitches[4]], chord_map[pitches[6]]),
        (chord_map[pitches[7]], chord_map[pitches[9]]),
        (tonic_chord if is_final else chord_map[pitches[11]], tonic_chord if is_final else chord_map[pitches[11]]),
    ]

    rh_bars: list[str] = []
    lh_bars: list[str] = []
    for bi, (c1, c2) in enumerate(bar_chords):
        if bi == 3:
            b_root, _ = bass_map[c1]
            rh_bars.append(f"{rh_map[c1]} - - -")
            lh_bars.append(f"{b_root} - - -")
        else:
            b1_r, b1_5 = bass_map[c1]
            b2_r, b2_5 = bass_map[c2]
            rh_bars.append(f"{rh_map[c1]} - {rh_map[c2]} -")
            lh_bars.append(f"{b1_r} {b1_5} {b2_r} {b2_5}")

    return "| " + " | ".join(rh_bars) + " |", "| " + " | ".join(lh_bars) + " |"


def generate_tmd(
    seed: int,
    scale_name: str,
    key: str,
    tempo: int,
    num_phrases: int,
    title: str | None,
    custom_lyrics: str | None,
    dotted: bool,
    with_piano: bool,
) -> str:
    rng = random.Random(seed)
    scale_cfg = SCALES[scale_name]
    song_title = title or f"{rng.choice(TITLE_PREFIXES)}{rng.choice(TITLE_SUFFIXES)}"

    # 起承轉合 phrase roles
    if num_phrases == 1:
        roles = ["final"]
    elif num_phrases == 2:
        roles = ["open", "final"]
    elif num_phrases == 3:
        roles = ["open", "high", "final"]
    else:
        roles = ["open", "half"] + ["high"] * (num_phrases - 3) + ["final"]

    phrases: list[list[str]] = []
    prev_end: int | None = None
    notes_list = scale_cfg["notes"]
    for i, role in enumerate(roles):
        # Classic Shoka touch: 35% chance phrase 2 echoes phrase 1's opening 4 notes
        if i == 1 and rng.random() < 0.35:
            p = generate_phrase(rng, scale_cfg, role, prev_end)
            p[0:4] = phrases[0][0:4]
        else:
            p = generate_phrase(rng, scale_cfg, role, prev_end)
        phrases.append(p)
        prev_end = notes_list.index(p[-1])

    lyric_pairs = build_lyrics(rng, num_phrases, custom_lyrics)
    grid = "<16*>" if dotted else "<4*>"

    lines: list[str] = [
        "::SCORE::",
        f"** {song_title} **",
        f"!= {tempo}",
        f"?= {key}",
        "<4/4>",
        '~ "詞：七五調自動產生器"',
        f'~ "曲：TMD 七五調產生器（{scale_cfg["name"]}・seed={seed}）"',
        "",
        "/*",
        f"   自動生成七五調歌曲（{num_phrases} 句／{num_phrases * 4} 小節，{scale_cfg['name']}，終止於主音 {notes_list[scale_cfg['tonic_idx']]}）",
        "   句型：| x x x x | x x x - | x x x x | x - - - |",
        "",
    ]
    for idx, (s7, s5) in enumerate(lyric_pairs, 1):
        lines.append(f"   ({idx}) {''.join(s7)}　{''.join(s5)}")
    lines += [
        "*/",
        "",
        f"Shichigo:{'PianoRH' if with_piano else 'Piano'}@|0|{{",
        f"    {grid}",
    ]
    for idx, (p, (s7, s5)) in enumerate(zip(phrases, lyric_pairs), 1):
        lines.append(f"    /* 第 {idx} 句（{roles[idx - 1]}） */")
        lines.append(f"    {format_phrase_bars(p, dotted)}")
        lines.append(f"    {format_lyric_bars(s7, s5, dotted)}")
    lines.append("}")

    if with_piano:
        rh_lines: list[str] = []
        lh_lines: list[str] = []
        for idx, p in enumerate(phrases):
            rh, lh = harmonize_phrase(p, scale_cfg, is_final=(idx == len(phrases) - 1))
            rh_lines.append(f"    {rh}")
            lh_lines.append(f"    {lh}")
        lines += [
            "",
            "Shichigo:Piano2@|0|{",
            "    <4*>",
            *rh_lines,
            "}",
            "",
            "Shichigo:PianoLH@|0|{",
            "    <4*>",
            *lh_lines,
            "}",
        ]

    lines += ["", "-> Shichigo -> #", ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="TMD 七五調五聲音階唱歌產生器")
    parser.add_argument("--seed", type=int, default=None, help="亂數種子（可重現同一首歌）")
    parser.add_argument("--scale", choices=["major", "minor"], default="major", help="五聲音階類型（預設 major）")
    parser.add_argument("--key", default="C", help="調性中心（如 C, D, E,, F, G, A, B,；預設 C）")
    parser.add_argument("--tempo", type=int, default=104, help="速度 BPM（預設 104）")
    parser.add_argument("--phrases", type=int, default=4, help="七五調句數，每句 4 小節（預設 4 句 = 16 小節）")
    parser.add_argument("--title", default=None, help="自訂曲名")
    parser.add_argument("--lyrics", default=None, help="自訂七五調假名歌詞，以 / 分隔每句（如 7字/5字/7字/5字）")
    parser.add_argument("--dotted", action="store_true", help="啟用《鐵道唱歌》風附點進行曲節奏")
    parser.add_argument("--piano", action="store_true", help="附加簡易明治風鋼琴伴奏（Piano2 + PianoLH）")
    parser.add_argument("--out", type=Path, default=None, help="輸出 .tmd 檔路徑（未指定則印出至 stdout）")
    parser.add_argument("--check", action="store_true", help="輸出後自動呼叫 `tmd check` 驗證小節拍數")
    args = parser.parse_args()

    seed = args.seed if args.seed is not None else random.randint(1, 999999)
    tmd_text = generate_tmd(
        seed=seed,
        scale_name=args.scale,
        key=args.key,
        tempo=args.tempo,
        num_phrases=max(1, args.phrases),
        title=args.title,
        custom_lyrics=args.lyrics,
        dotted=args.dotted,
        with_piano=args.piano,
    )

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(tmd_text, encoding="utf-8")
        print(f"Wrote {args.out} (seed={seed})", file=sys.stderr)
        if args.check:
            subprocess.run(["tmd", "check", str(args.out)], check=True)
    else:
        print(tmd_text)


if __name__ == "__main__":
    main()
