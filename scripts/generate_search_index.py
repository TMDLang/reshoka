#!/usr/bin/env python3
"""Generate compact, orthography-normalized song search index (docs/data/song_search.json).

Supports instant fuzzy search across titles, credits (lyricist/composer), lyrics,
collections, and metadata with automatic:
- Katakana <-> Hiragana normalization
- Kyujitai / Shinjitai / Traditional / Simplified variant normalization
- Historical kana (ゐ/ゑ/を) folding
"""

from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = REPO_ROOT / "docs"
sys.path.insert(0, str(REPO_ROOT))

from scripts.generate_starmap_data import (
    GALAXY_CONFIG,
    SPECTRAL_CLASSES,
    extract_volume_year,
    is_ceremonial,
    resolve_origin,
)
from scripts.song_markdown.catalog import (
    COLLECTIONS_ORDER,
    COLLECTION_TITLES,
    get_volume_nav_title,
    resolve_col_and_vol,
)
from scripts.song_markdown.tmd_parser import parse_metadata
from scripts.song_markdown.utils import choose_main_tmd

# Variant character normalization table (Kyujitai / Traditional -> unified canonical form)
VARIANT_MAP = str.maketrans(
    {
        "臺": "台",
        "櫻": "桜", "國": "国", "學": "学", "廣": "広", "澤": "沢", "龜": "亀",
        "樂": "楽", "鐵": "鉄", "繪": "絵", "邊": "辺", "兒": "児", "實": "実",
        "萬": "万", "寶": "宝", "聲": "声", "歲": "歳", "會": "会", "體": "体",
        "舊": "旧", "歸": "帰", "讀": "読", "賣": "売", "寫": "写", "圖": "図",
        "壽": "寿", "靜": "静", "龍": "竜", "濱": "浜", "淺": "浅", "滿": "満",
        "總": "総", "繼": "継", "續": "続", "經": "経", "綠": "緑", "絲": "糸",
        "縣": "県", "榮": "栄", "藥": "薬", "藏": "蔵", "蟲": "虫", "螢": "蛍",
        "蟬": "蝉", "點": "点", "黑": "黒", "齊": "斉", "齋": "斎", "辨": "弁",
        "辭": "辞", "豐": "豊", "雙": "双", "雜": "雑", "靈": "霊", "靑": "青",
        "圓": "円", "當": "当", "戰": "戦", "數": "数", "斷": "断", "晝": "昼",
        "曉": "暁", "條": "条", "樣": "様", "氣": "気", "溫": "温", "燈": "灯",
        "燒": "焼", "營": "営", "獨": "独", "獸": "獣", "獻": "献", "發": "発",
        "眞": "真", "碎": "砕", "禮": "礼", "稻": "稲", "穗": "穂", "穩": "穏",
        "窗": "窓", "粹": "粋", "聽": "聴", "肅": "粛", "腦": "脳", "與": "与",
        "藝": "芸", "號": "号", "觀": "観", "覺": "覚", "覽": "覧", "譯": "訳",
        "變": "変", "讚": "賛", "貳": "弐", "轉": "転", "輕": "軽", "遞": "逓",
        "遲": "遅", "鄉": "郷", "醉": "酔", "釋": "釈", "鑛": "鉱", "錢": "銭",
        "錄": "録", "鎭": "鎮", "關": "関", "險": "険", "隱": "隠", "顏": "顔",
        "餘": "余", "驛": "駅", "驅": "駆", "驗": "験", "髮": "髪", "麥": "麦",
        "黃": "黄", "默": "黙", "齒": "歯", "來": "来", "傳": "伝", "價": "価",
        "兒": "児", "兩": "両", "劍": "剣", "勸": "勧", "勞": "労", "勵": "励",
        "區": "区", "醫": "医", "卷": "巻", "參": "参", "敘": "叙", "嚴": "厳",
        "圍": "囲", "壓": "圧", "鹽": "塩", "壯": "壮", "壹": "壱", "奧": "奥",
        "獎": "奨", "孃": "嬢", "學": "学", "對": "対", "專": "専", "將": "将",
        "屆": "届", "屬": "属", "峽": "峡", "峯": "峰", "嶽": "岳", "巖": "岩",
        "帶": "帯", "廳": "庁", "廢": "廃", "彈": "弾", "徑": "径", "從": "従",
        "德": "徳", "應": "応", "懷": "懐", "戀": "恋", "戰": "戦", "戲": "戯",
        "拂": "払", "拔": "抜", "拜": "拝", "據": "拠", "擴": "拡", "攝": "摂",
        "收": "収", "敍": "叙", "數": "数", "齋": "斎", "會": "会", "櫻": "桜",
        "梅": "梅", "殘": "残", "殼": "殻", "每": "毎", "氣": "気", "澤": "沢",
        "濟": "済", "瀧": "滝", "灣": "湾", "爲": "為", "煙": "煙", "照": "照",
        "爾": "爾", "疊": "畳", "畫": "画", "異": "異", "盡": "尽", "碎": "砕",
        "神": "神", "祥": "祥", "福": "福", "稱": "称", "積": "積", "稻": "稲",
        "穩": "穏", "競": "競", "繪": "絵", "總": "総", "繩": "縄", "纖": "繊",
        "罐": "缶", "聲": "声", "舊": "旧", "萬": "万", "葉": "葉", "藏": "蔵",
        "藝": "芸", "藥": "薬", "處": "処", "號": "号", "蟲": "虫", "螢": "蛍",
        "衞": "衛", "裝": "装", "覽": "覧", "觀": "観", "覺": "覚", "觸": "触",
        "譯": "訳", "譽": "誉", "讀": "読", "變": "変", "讓": "譲", "讚": "賛",
        "豐": "豊", "豫": "予", "貞": "貞", "賣": "売", "贊": "賛", "踐": "践",
        "躍": "躍", "轉": "転", "輕": "軽", "辭": "辞", "辨": "弁", "邊": "辺",
        "遲": "遅", "遙": "遥", "鄰": "隣", "鄉": "郷", "醉": "酔", "釋": "釈",
        "鐵": "鉄", "鑛": "鉱", "錢": "銭", "錄": "録", "鑄": "鋳", "鑑": "鑑",
        "關": "関", "險": "険", "隱": "隠", "雜": "雑", "雙": "双", "雛": "雛",
        "靈": "霊", "靜": "静", "響": "響", "願": "願", "顏": "顔", "顯": "顕",
        "類": "類", "餘": "余", "驅": "駆", "驛": "駅", "驗": "験", "體": "体",
        "髮": "髪", "鬧": "鬧", "鬱": "鬱", "鳥": "鳥", "鳴": "鳴", "鴻": "鴻",
        "鶴": "鶴", "鷄": "鶏", "鹽": "塩", "麥": "麦", "黃": "黄", "黎": "黎",
        "黑": "黒", "默": "黙", "點": "点", "齊": "斉", "齋": "斎", "齒": "歯",
        "龍": "竜", "龜": "亀", "ゑ": "え", "ゐ": "い", "を": "お",
    }
)
# Clean invalid multi-char key if any
VARIANT_MAP = {k: v for k, v in VARIANT_MAP.items() if isinstance(k, int)}


def normalize_text(s: str) -> str:
    if not s:
        return ""
    s = unicodedata.normalize("NFKC", s).lower()
    # Katakana (30A1-30F6) -> Hiragana (3041-3096)
    out = []
    for ch in s:
        code = ord(ch)
        if 0x30A1 <= code <= 0x30F6:
            ch = chr(code - 0x60)
        out.append(ch)
    s = "".join(out).translate(VARIANT_MAP)
    s = s.replace("ー", "")
    s = re.sub(r"[\s\-_/／・、，。,.()（）「」『』【】〜～!！?？:：;；]+", " ", s)
    return s.strip()


def extract_lyric_preview(raw_text: str, max_chars: int = 120) -> str:
    # Prefer L1 lines from TMD score body
    l1_tokens: list[str] = []
    for line in raw_text.splitlines():
        m = re.match(r"^\s*L1\|(.+)$", line)
        if not m:
            continue
        body = m.group(1)
        for tok in re.split(r"[\s|]+", body):
            tok = tok.strip()
            if not tok or tok in ("-", "_", "ー", "0") or re.fullmatch(r"[-_]+", tok):
                continue
            l1_tokens.append(tok)
    if l1_tokens:
        joined = "".join(l1_tokens)
        return joined[:max_chars]
    # Fallback: check 【歌詞】 in header comment
    m_block = re.search(r"歌詞[^：:]*[：:]?\s*\n(.*?)(?:\n\s*=+|\*/)", raw_text, re.S)
    if m_block:
        txt = re.sub(r"\s+", " ", m_block.group(1)).strip()
        return txt[:max_chars]
    return ""


def main() -> None:
    songs: list[dict] = []
    collections_out: list[dict] = []
    seen_cols: set[str] = set()

    for col_id, _ in COLLECTIONS_ORDER:
        col_dir = DOCS_ROOT / col_id
        if not col_dir.is_dir() or col_id not in GALAXY_CONFIG:
            continue
        cfg = GALAXY_CONFIG[col_id]
        col_count = 0

        for md_path in sorted(col_dir.rglob("index.md")):
            song_dir = md_path.parent
            tmd_files = [p for p in song_dir.glob("*.tmd") if not p.name.endswith("_piano.tmd")]
            if not tmd_files:
                continue
            try:
                tmd_path = choose_main_tmd(song_dir)
            except Exception:
                continue

            rel_dir = song_dir.relative_to(DOCS_ROOT).as_posix()
            _, vol_id = resolve_col_and_vol(song_dir)
            raw_text = tmd_path.read_text(encoding="utf-8", errors="ignore")
            header_text = "\n".join(raw_text.splitlines()[:35])

            title, credits, _, score_info = parse_metadata(raw_text)
            title = (title or song_dir.name).strip()
            credits_str = " ／ ".join(c.strip() for c in credits if c.strip())[:100]
            year = extract_volume_year(col_id, vol_id, cfg["year"])
            vol_label = get_volume_nav_title(col_id, vol_id)
            origin = resolve_origin(header_text)
            cer = is_ceremonial(col_id, song_dir.name, title, header_text)
            key = (score_info.get("key") or "").strip()
            meter = (score_info.get("meter") or "").strip()
            has_neutrino = any(song_dir.glob("*_neutrino.mp3"))
            lyric = extract_lyric_preview(raw_text, 110)

            search_blob = normalize_text(
                f"{title} {credits_str} {lyric} {cfg['short']} {vol_label} {year}"
            )

            entry = {
                "id": rel_dir,
                "t": title,
                "c": col_id,
                "v": vol_label,
                "y": year,
                "o": origin,
                "q": search_blob,
            }
            if credits_str:
                entry["cr"] = credits_str
            if lyric:
                entry["ly"] = lyric
            if key:
                entry["k"] = key
            if meter:
                entry["m"] = meter
            if cer:
                entry["cer"] = 1
            if has_neutrino:
                entry["neu"] = 1

            songs.append(entry)
            col_count += 1

        if col_count > 0 and col_id not in seen_cols:
            seen_cols.add(col_id)
            collections_out.append(
                {
                    "id": col_id,
                    "title": cfg["short"],
                    "fullTitle": COLLECTION_TITLES.get(col_id, cfg["short"]),
                    "yearLabel": cfg["year_label"],
                    "count": col_count,
                }
            )

    out_path = DOCS_ROOT / "data" / "song_search.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "total": len(songs),
        "spectral": SPECTRAL_CLASSES,
        "collections": collections_out,
        "songs": songs,
    }
    out_path.write_text(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    print(f"Wrote {out_path} ({out_path.stat().st_size / 1024:.1f} KB): {len(songs)} songs.")


if __name__ == "__main__":
    main()
