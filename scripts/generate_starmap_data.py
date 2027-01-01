#!/usr/bin/env python3
"""Generate precomputed star-map dataset (docs/starmap_data.json) for Re:shoka.

Each textbook collection forms a galaxy positioned along a 1892-1945 timeline
(North Sky = Japan mainland textbooks; South Sky = Taiwan textbooks & notebooks).
Individual stars are colored by musical origin (spectral class), and cross-textbook
duplicate songs are linked chronologically into "life trajectories" showing which
songs survived across eras.
"""

from __future__ import annotations

import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = REPO_ROOT / "docs"
sys.path.insert(0, str(REPO_ROOT))

from scripts.song_markdown.catalog import (
    COLLECTIONS_ORDER,
    COLLECTION_TITLES,
    get_volume_nav_title,
    resolve_col_and_vol,
)
from scripts.song_markdown.tmd_parser import _extract_header_text, parse_metadata
from scripts.generate_credits_index import (
    _split_outside_parens,
    normalize_person_name,
    parse_credit_value,
)
from scripts.song_markdown.utils import choose_main_tmd

# Spectral color classes (all 6 switchable lenses)
SPECTRAL_MODES = {
    "origin": {
        "label": "曲源光譜",
        "field": "o",
        "classes": [
            {"id": "monbusho", "label": "文部省官定唱歌", "color": "#58B4FF"},
            {"id": "meiji", "label": "明治唱歌教材", "color": "#6EE7D2"},
            {"id": "taisho", "label": "大正・昭和內地童謠", "color": "#C084FC"},
            {"id": "tw_official", "label": "臺灣官定教材編纂", "color": "#F5B952"},
            {"id": "tw_local", "label": "臺灣民間・懸賞・教員原創", "color": "#FF6B6B"},
            {"id": "western", "label": "西洋旋律填詞", "color": "#F472B6"},
            {"id": "east_asian", "label": "東亞傳統曲調・北管民謠", "color": "#4ADE80"},
            {"id": "unidentified", "label": "待考／未分類", "color": "#94A3B8"},
        ],
    },
    "theme": {
        "label": "題材光譜",
        "field": "th",
        "classes": [
            {"id": "military", "label": "軍事・愛國・皇民", "color": "#F87171"},
            {"id": "taiwan", "label": "臺灣風土・地誌", "color": "#F59E0B"},
            {"id": "animal", "label": "動物・童話・童趣", "color": "#C084FC"},
            {"id": "nature", "label": "自然・四季・風景", "color": "#34D399"},
            {"id": "daily", "label": "日常・校園・勞動", "color": "#38BDF8"},
            {"id": "moral", "label": "修身・歷史・抒情", "color": "#F472B6"},
            {"id": "other", "label": "其他題材", "color": "#94A3B8"},
        ],
    },
    "scale": {
        "label": "音階光譜",
        "field": "sc",
        "classes": [
            {"id": "penta_major", "label": "ヨナ抜き大調五聲", "color": "#F5B952"},
            {"id": "diatonic_major", "label": "西洋大調七聲音階", "color": "#58B4FF"},
            {"id": "minor", "label": "小調・ヨナ抜き短音階", "color": "#C084FC"},
            {"id": "modal", "label": "傳統・陰音階・特殊調式", "color": "#4ADE80"},
            {"id": "other", "label": "未判定", "color": "#94A3B8"},
        ],
    },
    "meter": {
        "label": "拍號光譜",
        "field": "mt",
        "classes": [
            {"id": "2/4", "label": "2/4 拍（童謠・進行）", "color": "#38BDF8"},
            {"id": "4/4", "label": "4/4 拍（莊重・齊步）", "color": "#F5B952"},
            {"id": "3/4", "label": "3/4 拍（圓舞・抒情）", "color": "#C084FC"},
            {"id": "6/8", "label": "6/8 拍（搖曳・牧歌）", "color": "#4ADE80"},
            {"id": "other", "label": "其他拍號・變拍", "color": "#F472B6"},
        ],
    },
    "range": {
        "label": "音域光譜",
        "field": "rg",
        "classes": [
            {"id": "narrow", "label": "窄音域（≤ 9 半音・入門）", "color": "#6EE7D2"},
            {"id": "octave", "label": "標準八度（10–12 半音）", "color": "#58B4FF"},
            {"id": "wide", "label": "寬音域（13–15 半音）", "color": "#F5B952"},
            {"id": "very_wide", "label": "超寬音域（≥ 16 半音）", "color": "#FF6B6B"},
            {"id": "other", "label": "未判定", "color": "#94A3B8"},
        ],
    },
    "life": {
        "label": "壽命熱力",
        "field": "lf",
        "classes": [
            {"id": "immortal", "label": "≥ 30 年長壽傳奇", "color": "#FFF3C4"},
            {"id": "long", "label": "存活 20–29 年", "color": "#F5B952"},
            {"id": "mid", "label": "存活 10–19 年", "color": "#34D399"},
            {"id": "short", "label": "跨書目 < 10 年", "color": "#38BDF8"},
            {"id": "single", "label": "單書收錄", "color": "#8B7CF6"},
        ],
    },
}

SPECTRAL_CLASSES = SPECTRAL_MODES["origin"]["classes"]

ORIGIN_MAP = {
    "monbusho": "monbusho",
    "monbusho_shoka": "monbusho",
    "jinjo_shogaku_shoka": "monbusho",
    "shintei_jinjo_shoka": "monbusho",
    "meiji_textbook": "meiji",
    "shoka_kyokasho": "meiji",
    "tamura_torazo": "meiji",
    "kyoka_shoka": "meiji",
    "taisho_showa_mainland": "taisho",
    "taisho_yonen_shoka": "taisho",
    "doyo_shokyoku": "taisho",
    "shogaku_shin_shoka": "taisho",
    "shinsaku_shoka": "taisho",
    "taisho_shonen_shoka": "taisho",
    "shogaku_shoka_gojukkyokushu": "taisho",
    "card_shoka": "taisho",
    "taiwan_official": "tw_official",
    "taiwan_teacher": "tw_local",
    "taiwan_contest_1933": "tw_local",
    "taiwan_contest_1935": "tw_local",
    "taiwan_local": "tw_local",
    "original_composition": "tw_local",
    "western_melody": "western",
    "western_composition": "western",
    "foreign_song": "western",
    "traditional_east_asian": "east_asian",
    "traditional_tune": "east_asian",
    "traditional_mode": "east_asian",
    "unidentified": "unidentified",
    "unknown": "unidentified",
}

# Un-scanned / lost historical source publications ("Ghost Galaxies / 暗星")
# Shown only when the user toggles "未收錄源頭" on the starmap; never counted in stats.
GHOST_SOURCES: list[dict] = [
    {
        "id": "ghost_yonen_shoka",
        "short": "幼年唱歌",
        "full": "納所弁次郎・田村虎藏編《幼年唱歌》（未收錄母本）",
        "year": 1900,
        "year_label": "1900–1902",
        "region": "japan",
        "cx": 520,
        "cy": 205,
        "note": "明治 33–35 年十字屋發行，開啟「言文一致唱歌」風潮（〈金太郎〉、〈花咲爺〉、〈桃太郎〉、〈大黒様〉等），深刻影響臺灣公學校低年級教材。",
        "header_re": r"(?<!大正)幼年唱歌",
        "titles": ["金太郎", "花咲爺", "花さかぢぢい", "大黒様", "大黑樣", "うさぎとかめ", "兎と龜"],
    },
    {
        "id": "ghost_chugaku_shoka",
        "short": "中學唱歌",
        "full": "東京音樂學校編《中學唱歌》（未收錄母本）",
        "year": 1901,
        "year_label": "1901",
        "region": "japan",
        "cx": 880,
        "cy": 215,
        "note": "明治 34 年東京音樂學校編纂，首刊瀧廉太郎〈荒城の月〉、〈箱根八里〉及〈雲雀の歌〉等名作，後廣泛收入臺灣高等科與青年團歌本。",
        "header_re": r"(?<!教科統合\s)(?<!教科統合)中學唱歌|(?<!教科統合\s)(?<!教科統合)中学唱歌",
        "titles": ["荒城の月", "箱根八里", "雲雀の歌"],
    },
    {
        "id": "ghost_akai_tori",
        "short": "赤い鳥",
        "full": "鈴木三重吉主編《赤い鳥》（未收錄母本）",
        "year": 1918,
        "year_label": "1918–1936",
        "region": "japan",
        "cx": 1400,
        "cy": 185,
        "note": "大正 7 年創刊之大正新童謠運動旗艦雜誌，北原白秋、西條八十、成田為三、弘田龍太郎、草川信、山田耕筰等人在此發表大量藝術童謠，迅速傳入 1920 年代臺灣校園。",
        "url": "../shokacho/horai_taisho_doyo/",
        "header_re": r"赤い鳥",
        "titles": ["かなりや", "カナリヤ", "赤い鳥小鳥", "赤とんぼ", "赤蜻蛉", "あわて床屋", "からたちの花", "ゆりかごのうた", "搖籃のうた", "浜辺の歌", "濱邊の歌", "夕焼小焼", "夕燒小燒"],
    },
    {
        "id": "ghost_kin_no_fune",
        "short": "金の船・金の星",
        "full": "童話雜誌《金の船》／《金の星》（未收錄母本）",
        "year": 1919,
        "year_label": "1919–1929",
        "region": "japan",
        "cx": 1470,
        "cy": 560,
        "note": "大正 8 年創刊，野口雨情、本居長世、中山晋平、弘田龍太郎發表〈青い眼の人形〉、〈十五夜お月さん〉、〈七つの子〉、〈赤い靴〉、〈しゃぼん玉〉、〈靴が鳴る〉等名曲，經《蓬萊唱歌集》等直接進入臺灣公學校。",
        "url": "../shokacho/horai_taisho_doyo/",
        "header_re": r"金の船|金の星",
        "titles": ["青い眼の人形", "青い目の人形", "十五夜お月さん", "七つの子", "赤い靴", "靴が鳴る", "くつがなる", "しゃぼん玉", "シヤボン玉", "叱られて", "てるてる坊主", "照る照る坊主", "雨降りお月", "證城寺の狸囃子"],
    },
    {
        "id": "ghost_kodomo_no_kuni",
        "short": "子供の國",
        "full": "東京社繪雜誌《子供の國》（未收錄母本）",
        "year": 1922,
        "year_label": "1922–1944",
        "region": "japan",
        "cx": 1690,
        "cy": 210,
        "note": "大正 11 年創刊之兒童藝術繪雜誌，楊金土《唱歌帖》第 1 冊中段即直接剪貼《子供の國》童謠樂譜，並收錄於臺灣 1930 年代唱歌教材。",
        "header_re": r"子供の國|子供の国|コドモノクニ",
        "titles": ["こがね虫", "黃金蟲", "砂山", "肩たたき", "あめふり"],
    },
    {
        "id": "ghost_suminomiya",
        "short": "澄宮殿下御作童謡集",
        "full": "《澄宮殿下御作 童謡集》（未收錄母本）",
        "year": 1925,
        "year_label": "1925",
        "region": "japan",
        "cx": 1890,
        "cy": 460,
        "note": "大正 14 年由本居長世、永井幸次為澄宮崇仁親王（三笠宮）御作童謠譜曲成集；楊金土《唱歌帖》第 10 冊前半即系統性抄錄此集 6 首作品。",
        "url": "../shokacho/vol_10/",
        "header_re": r"澄宮",
        "titles": [],
    },
    {
        "id": "ghost_harada_shintokusen",
        "short": "新特選樂譜（原田彦四郎）",
        "full": "成樂會・原田彦四郎（原田比古士良）《特選／新特選樂譜・小學唱歌五十曲集》（未收錄母本）",
        "year": 1923,
        "year_label": "1922–1927",
        "region": "japan",
        "cx": 2070,
        "cy": 260,
        "note": "福岡成樂會主幹原田彦四郎（筆名原田比古士良）於大正後期至昭和初年編纂發行之《特選樂譜》、《新特選樂譜》與《小學唱歌五十曲集》。經由民間樂譜流通傳入臺灣，廣泛見於《蓬萊唱歌集》（楊金土《唱歌帖》第 7、8 冊）、《標準唱歌學習帖》（1927）、《新定兒童唱歌》（1930）與《公學校唱歌》（1934–1942）。",
        "url": "../shokacho/horai_shokashu/",
        "header_re": r"原田[彦彥比]|新特[選撰]|特[選撰][樂楽][譜谱]|成[樂楽][會会]|小學唱歌五十曲集|小学唱歌五十曲集",
        "titles": [],
    },
    {
        "id": "ghost_horai_shokashu",
        "short": "蓬萊唱歌集（散佚原刊）",
        "full": "臺北市蓬萊公學校《蓬萊唱歌集》（散佚原刊）",
        "year": 1925,
        "year_label": "1924–1926",
        "region": "taiwan",
        "cx": 1680,
        "cy": 1940,
        "note": "1920 年代大稻埕蓬萊公學校自編歌集，原刊目前散佚，賴老松公學校楊金土於 1927 年抄錄於《唱歌帖》第 7、8 冊方得重建 45+3 首目次（含陳英聲〈牛よ牛よ〉1927 修訂版與郭水返〈水グルマ〉）。",
        "url": "../shokacho/horai_shokashu/",
        "header_re": r"蓬萊唱歌集|horai_shokashu",
        "titles": [],
    },
]

# Hand-tuned galaxy coordinates (canvas: 3400 x 2140) so eras flow cleanly left->right
# without overlapping galaxies.
# North Sky (y < 655) = Japan mainland; Mid Sky (655 < y < 985) = Korean Peninsula; South Sky (y > 985) = Taiwan.
GALAXY_CONFIG: dict[str, dict] = {
    # --- North Sky: Japan Mainland ---
    "shogaku_shokashu": {
        "short": "小學唱歌集（文部省音樂取調掛）",
        "year": 1881,
        "year_label": "1881–1884",
        "region": "japan",
        "cx": 150,
        "cy": 215,
    },
    "chuto_shokashu": {
        "short": "中等唱歌集（東京音樂學校）",
        "year": 1889,
        "year_label": "1889",
        "region": "japan",
        "cx": 350,
        "cy": 215,
    },
    "izawa_shogaku_shoka": {
        "short": "小學唱歌（伊澤修二）",
        "year": 1892,
        "year_label": "1892–1893",
        "region": "japan",
        "cx": 270,
        "cy": 420,
    },
    "kyoeki_shoka": {
        "short": "共益商社唱歌教科書",
        "year": 1902,
        "year_label": "1902",
        "region": "japan",
        "cx": 690,
        "cy": 380,
    },
    "yamagata_shoka": {
        "short": "地理歷史 山形唱歌（宮島美鈴）",
        "year": 1908,
        "year_label": "1908",
        "region": "japan",
        "cx": 920,
        "cy": 480,
    },
    "oryokko_1910": {
        "short": "雅樂唱歌 鴨緑江（宮島美鈴譯譜）",
        "year": 1910,
        "year_label": "1910",
        "region": "japan",
        "cx": 1020,
        "cy": 580,
    },
    "cho_junnan_rokushi_1900": {
        "short": "弔殉難六氏の歌（高橋二三四）",
        "year": 1900,
        "year_label": "1900",
        "region": "taiwan",
        "cx": 720,
        "cy": 1350,
    },
    "kyoka_togo_chugaku_shoka": {
        "short": "教科統合 中學唱歌（田村虎藏）",
        "year": 1910,
        "year_label": "1910",
        "region": "japan",
        "cx": 1080,
        "cy": 215,
    },
    "jinjo_shogaku_shoka": {
        "short": "尋常小學唱歌",
        "year": 1911,
        "year_label": "1911–1914",
        "region": "japan",
        "cx": 1150,
        "cy": 430,
    },
    "taisho_yonen_shoka": {
        "short": "大正幼年唱歌",
        "year": 1918,
        "year_label": "1915–1921（1925合本）",
        "region": "japan",
        "cx": 1520,
        "cy": 380,
    },
    "koto_shogaku_shoka": {
        "short": "高等小學唱歌",
        "year": 1930,
        "year_label": "1930",
        "region": "japan",
        "cx": 2450,
        "cy": 380,
    },
    "shintei_jinjo_shoka": {
        "short": "新訂尋常小學唱歌",
        "year": 1932,
        "year_label": "1932–1933",
        "region": "japan",
        "cx": 2820,
        "cy": 410,
    },
    # --- Mid Sky: Korean Peninsula ---
    "mankan_tetsudo_shoka": {
        "short": "滿韓鐵道唱歌",
        "year": 1906,
        "year_label": "1906",
        "region": "korea",
        "cx": 860,
        "cy": 820,
    },
    "futsu_gakko_shokasho": {
        "short": "普通學校唱歌書（朝鮮）",
        "year": 1920,
        "year_label": "1920",
        "region": "korea",
        "cx": 1480,
        "cy": 820,
    },
    # --- South Sky: Taiwan ---
    "taiwan_shuyu_shoka": {
        "short": "臺灣周遊唱歌",
        "year": 1910,
        "year_label": "1910",
        "region": "taiwan",
        "cx": 860,
        "cy": 1350,
    },
    "kogakko_shokashu_1915": {
        "short": "公學校唱歌集",
        "year": 1915,
        "year_label": "1915",
        "region": "taiwan",
        "cx": 1180,
        "cy": 1540,
    },
    "meiji_tenno_hotoka_1914": {
        "short": "明治天皇奉悼歌",
        "year": 1914,
        "year_label": "1914",
        "region": "taiwan",
        "cx": 1130,
        "cy": 1110,
    },
    "rittaishirei_1916": {
        "short": "立太子禮奉祝行進歌",
        "year": 1916,
        "year_label": "1916",
        "region": "taiwan",
        "cx": 1310,
        "cy": 1110,
    },
    "banjin_no_ongaku": {
        "short": "蕃人ノ音樂",
        "year": 1922,
        "year_label": "1922–1925",
        "region": "taiwan",
        "cx": 1460,
        "cy": 1860,
    },
    "shoka_kyozai_shu_1923": {
        "short": "新編唱歌教材集",
        "year": 1923,
        "year_label": "1923",
        "region": "taiwan",
        "cx": 1550,
        "cy": 1350,
    },
    "shokacho": {
        "short": "楊金土手抄唱歌帖",
        "year": 1925,
        "year_label": "1923–1927",
        "region": "taiwan",
        "cx": 1880,
        "cy": 1710,
    },
    "hyojun_shoka_gakushucho": {
        "short": "標準唱歌學習帖",
        "year": 1927,
        "year_label": "1927",
        "region": "taiwan",
        "cx": 1990,
        "cy": 1280,
    },
    "taiko_tenno_hotoka_1927": {
        "short": "大行天皇奉悼歌",
        "year": 1927,
        "year_label": "1927",
        "region": "taiwan",
        "cx": 1980,
        "cy": 1110,
    },
    "taiwan_no_uta": {
        "short": "臺灣の歌",
        "year": 1929,
        "year_label": "1929",
        "region": "taiwan",
        "cx": 2200,
        "cy": 1110,
    },
    "taiwan_kyoiku_doyo_1930": {
        "short": "臺灣教育童謠（朝顏・葉つぱの踊り）",
        "year": 1930,
        "year_label": "1930",
        "region": "taiwan",
        "cx": 2270,
        "cy": 1790,
    },
    "taiwan_no_uta_1930": {
        "short": "臺灣の歌 審査員作曲",
        "year": 1930,
        "year_label": "1930",
        "region": "taiwan",
        "cx": 2360,
        "cy": 1090,
    },
    "taiwan_kyoiku_273_1925": {
        "short": "臺灣教育 273 號",
        "year": 1925,
        "year_label": "1925",
        "region": "taiwan",
        "cx": 1680,
        "cy": 1030,
    },
    "daiichi_kyoiku_v09n07_1930": {
        "short": "第一教育 9 卷 7 號",
        "year": 1930,
        "year_label": "1930",
        "region": "taiwan",
        "cx": 2440,
        "cy": 1010,
    },
    "taiwan_seinen_ka_1930": {
        "short": "新作臺灣青年歌",
        "year": 1930,
        "year_label": "1930",
        "region": "taiwan",
        "cx": 2490,
        "cy": 1160,
    },
    "taiwan_keisatsuka": {
        "short": "臺灣警察歌",
        "year": 1929,
        "year_label": "1929",
        "region": "taiwan",
        "cx": 2180,
        "cy": 1090,
    },
    "taipei_shiminka": {
        "short": "臺北市民歌",
        "year": 1920,
        "year_label": "1920（刊本 1938–1940）",
        "region": "taiwan",
        "cx": 2920,
        "cy": 1950,
    },
    "togu_gyokei_1923": {
        "short": "臺灣行啓奉迎歌",
        "year": 1923,
        "year_label": "1923",
        "region": "taiwan",
        "cx": 1560,
        "cy": 1110,
    },
    "kitashirakawanomiya_hogei_1926": {
        "short": "北白川宮大妃奉迎歌",
        "year": 1926,
        "year_label": "1926",
        "region": "taiwan",
        "cx": 1760,
        "cy": 1110,
    },
    "sayon_no_kane_1942": {
        "short": "サヨンの鐘",
        "year": 1942,
        "year_label": "1942",
        "region": "taiwan",
        "cx": 3240,
        "cy": 1620,
    },
    "shinkensetsu_1943_1944": {
        "short": "新建設 選定歌",
        "year": 1943,
        "year_label": "1943–1944",
        "region": "taiwan",
        "cx": 3290,
        "cy": 1850,
    },
    "shintei_jido_shoka": {
        "short": "新定兒童唱歌",
        "year": 1930,
        "year_label": "1930",
        "region": "taiwan",
        "cx": 2340,
        "cy": 1540,
    },
    "nojin_sansho_1931": {
        "short": "農人讚唱",
        "year": 1931,
        "year_label": "1931",
        "region": "taiwan",
        "cx": 2560,
        "cy": 1090,
    },
    "taiwan_kyoiku_1931_1934": {
        "short": "臺灣教育唱歌補遺",
        "year": 1932,
        "year_label": "1931–1934",
        "region": "taiwan",
        "cx": 2610,
        "cy": 1520,
    },
    "shakai_jigyo_no_tomo_042": {
        "short": "社會事業の友 42 號",
        "year": 1932,
        "year_label": "1932",
        "region": "taiwan",
        "cx": 2640,
        "cy": 1030,
    },
    "kokko_001_1932": {
        "short": "國光 創刊號",
        "year": 1932,
        "year_label": "1932",
        "region": "taiwan",
        "cx": 2680,
        "cy": 960,
    },
    "kunpu_030_1934": {
        "short": "薰風 30 號",
        "year": 1934,
        "year_label": "1934",
        "region": "taiwan",
        "cx": 2790,
        "cy": 980,
    },
    "taiwan_tetsudo_210_1929": {
        "short": "臺灣鐵道 210 號",
        "year": 1929,
        "year_label": "1929",
        "region": "taiwan",
        "cx": 2250,
        "cy": 960,
    },
    "yoko_039_1933": {
        "short": "陽光 39 號",
        "year": 1933,
        "year_label": "1933",
        "region": "taiwan",
        "cx": 2730,
        "cy": 920,
    },
    "taiwan_taiiku_kyokai_1933": {
        "short": "臺灣體育協會歌",
        "year": 1933,
        "year_label": "1933",
        "region": "taiwan",
        "cx": 2760,
        "cy": 1060,
    },
    "buho_032_1938": {
        "short": "部報 32 號",
        "year": 1938,
        "year_label": "1938",
        "region": "taiwan",
        "cx": 2840,
        "cy": 1010,
    },
    "buho_037_1938": {
        "short": "部報 37 號",
        "year": 1938,
        "year_label": "1938",
        "region": "taiwan",
        "cx": 2880,
        "cy": 1060,
    },
    "kodomo_no_hi_koshinka_1931": {
        "short": "子供の日行進歌",
        "year": 1931,
        "year_label": "1931",
        "region": "taiwan",
        "cx": 2520,
        "cy": 1020,
    },
    "taiwan_doyo_kyokushu_1933": {
        "short": "台湾童謠曲集",
        "year": 1933,
        "year_label": "1933",
        "region": "taiwan",
        "cx": 2710,
        "cy": 1160,
    },
    "tanoshiki_nofu_1934": {
        "short": "樂しき農夫",
        "year": 1934,
        "year_label": "1934",
        "region": "taiwan",
        "cx": 2750,
        "cy": 1040,
    },
    "kodomo_no_hi_no_uta_1934": {
        "short": "「子供の日」の歌",
        "year": 1934,
        "year_label": "1934",
        "region": "taiwan",
        "cx": 2780,
        "cy": 1140,
    },
    "keelung_no_uta_1935": {
        "short": "基隆の歌",
        "year": 1935,
        "year_label": "1935",
        "region": "taiwan",
        "cx": 2840,
        "cy": 1220,
    },
    "rakusei_aikoku_seinendanka_1939": {
        "short": "樂生愛國青年團歌",
        "year": 1939,
        "year_label": "1939",
        "region": "taiwan",
        "cx": 3080,
        "cy": 1090,
    },
    "sake_senbai_koshinkyoku_1934": {
        "short": "酒專賣行進曲",
        "year": 1934,
        "year_label": "1934",
        "region": "taiwan",
        "cx": 2740,
        "cy": 1090,
    },
    "kogakko_shoka": {
        "short": "公學校唱歌",
        "year": 1934,
        "year_label": "1934–1942",
        "region": "taiwan",
        "cx": 2740,
        "cy": 1340,
    },
    "kyoyusho_shoka_1935": {
        "short": "教育所用唱歌教材集",
        "year": 1935,
        "year_label": "1935",
        "region": "taiwan",
        "cx": 2770,
        "cy": 1770,
    },
    "taiwan_banzoku_no_uta_1935": {
        "short": "台灣蕃族の歌",
        "year": 1935,
        "year_label": "1935",
        "region": "taiwan",
        "cx": 2440,
        "cy": 1940,
    },
    "kayocho_taiwan_angya": {
        "short": "歌謠調臺灣行腳",
        "year": 1938,
        "year_label": "1938",
        "region": "taiwan",
        "cx": 3020,
        "cy": 1130,
    },
    "seinen_shokashu_1939": {
        "short": "青年唱歌集",
        "year": 1939,
        "year_label": "1939",
        "region": "taiwan",
        "cx": 3130,
        "cy": 1470,
    },
    "taihoku_koko_kashu_1940": {
        "short": "臺北高等學校歌曲集",
        "year": 1940,
        "year_label": "1940",
        "region": "taiwan",
        "cx": 3100,
        "cy": 1840,
    },
    "tomin_kayo": {
        "short": "島民歌謠",
        "year": 1940,
        "year_label": "1940–1941",
        "region": "taiwan",
        "cx": 3160,
        "cy": 1620,
    },
    "shotoka_ongaku": {
        "short": "初等科音樂（一）",
        "year": 1942,
        "year_label": "1942",
        "region": "taiwan",
        "cx": 3370,
        "cy": 1410,
    },
    "utanohon": {
        "short": "うたのほん（下卷）",
        "year": 1943,
        "year_label": "1943",
        "region": "taiwan",
        "cx": 3270,
        "cy": 1230,
    },
    "koka": {
        "short": "校歌",
        "year": 1925,
        "year_label": "1923–",
        "region": "taiwan",
        "cx": 1820,
        "cy": 1880,
    },
}

CEREMONIAL_TITLE_RE = re.compile(
    r"(君が代|キミガヨ|勅語奉答|チヨクゴホウタウ|紀元節|キゲンセツ|天長節|テンチヤウセツ|"
    r"明治節|メイヂセツ|一月一日|イチグワツ|地久節|始政紀念日|始政記念日|四方拝|四方拜|"
    r"新嘗祭|神嘗祭|春季皇霊祭|秋季皇霊祭|神武天皇祭|大正天皇祭|教育勅語|"
    r"青少年學徒ニ賜ハリタル勅語|皇大神宮|元始祭|祈年祭|臺灣神社|台灣神社|"
    r"奉悼歌|立太子禮奉祝行進歌)"
)

INDIGENOUS_COLLECTIONS = {"banjin_no_ongaku", "taiwan_banzoku_no_uta_1935"}


# Institutions, textbook series and folk/regional tune labels that are NOT individual authors
# (文部省 is intentionally kept to highlight its overwhelming footprint in school songbooks).
_NON_PERSON_AUTHOR_RE = re.compile(
    r"總督府|教育會|東京音樂學校|軍樂隊|選歌|撰歌|^臺灣軍$|關東軍|軍事普及會|陸軍省|"
    r"日本教育音樂會|女學校|青年團歌|幼年唱歌|教育幼稚唱歌集|檢定唱歌集|大正・昭和初期|"
    r"西洋曲|風曲|風歌|國風歌|民謠|民歌|伝統曲|傳統曲|古曲|歐洲曲|歐美曲|^美國曲$|"
    r"德國曲|ドイツ曲|獨逸曲|^英國曲$|^民歌$"
)

AUTHOR_PALETTE = [
    "#58B4FF", "#F5B952", "#C084FC", "#4ADE80",
    "#FF6B6B", "#F472B6", "#6EE7D2", "#FACC15",
]


def extract_authors(credits_list: list[str]) -> tuple[list[str], list[str]]:
    """Return (lyricists, composers) as normalized individual person names (institutions excluded)."""
    lyricists: list[str] = []
    composers: list[str] = []
    for raw in credits_list:
        for role, person in parse_credit_value(raw):
            if role not in ("作詞", "作曲"):
                continue
            for part in _split_outside_parens(person, {"、"}):
                name = normalize_person_name(part)
                if not name or _NON_PERSON_AUTHOR_RE.search(name):
                    continue
                target = lyricists if role == "作詞" else composers
                if name not in target:
                    target.append(name)
    return lyricists, composers


def is_ceremonial(col_id: str, song_dir_name: str, title: str, raw_header: str) -> bool:
    if col_id in INDIGENOUS_COLLECTIONS:
        return False
    if song_dir_name.startswith("0_") or song_dir_name.startswith("00_"):
        return True
    if CEREMONIAL_TITLE_RE.search(title):
        return True
    if re.search(r"tag:\s*theme:(ceremony|ceremonial|holiday_ceremony|national_anthem)", raw_header, re.I):
        return True
    return False


def resolve_origin(raw_header: str) -> str:
    tags = re.findall(r"tag:\s*origin:([a-z0-9_]+)", raw_header)
    # Priority: tw_local > monbusho > western > meiji > tw_official > east_asian > taisho > unidentified
    # Keep mainland/Western musical origins (monbusho, western, meiji) ahead of tw_official
    # so Japan-origin songs reprinted or lightly adapted in Taiwan textbooks are not miscolored
    # as Taiwan-composed official songs, while Taiwan-commissioned works with mainland composers
    # (tw_official + taisho, e.g. 《臺灣の歌》) still resolve to tw_official.
    mapped = [ORIGIN_MAP.get(t, "unidentified") for t in tags]
    priority = ["tw_local", "monbusho", "western", "meiji", "tw_official", "east_asian", "taisho", "unidentified"]
    for p in priority:
        if p in mapped:
            return p
    return "unidentified"


THEME_MAP = {
    "military": "military", "war": "military", "imperial": "military", "patriotic": "military", "heroism": "military",
    "taiwan": "taiwan", "place": "taiwan", "landscape": "taiwan", "geography": "taiwan", "indigenous": "taiwan", "local": "taiwan",
    "animal": "animal", "folklore": "animal", "play": "animal", "fairy_tale": "animal", "childhood": "animal", "toy": "animal",
    "nature": "nature", "seasons": "nature", "plant": "nature", "water": "nature", "weather": "nature", "time_of_day": "nature", "sky": "nature",
    "school_life": "daily", "daily_life": "daily", "family": "daily", "friendship": "daily", "work": "daily", "sport": "daily",
    "transport": "daily", "festival": "daily", "community": "daily", "music": "daily", "health": "daily", "food": "daily",
    "history": "moral", "moral": "moral", "virtue": "moral", "ceremonial": "moral", "emotion": "moral", "farewell": "moral", "religion": "moral",
}


def resolve_theme(raw_header: str) -> str:
    tags = re.findall(r"tag:\s*theme:([a-z0-9_]+)", raw_header)
    mapped = [THEME_MAP.get(t, "other") for t in tags]
    priority = ["military", "taiwan", "animal", "nature", "daily", "moral", "other"]
    for p in priority:
        if p in mapped:
            return p
    return "other"


DEGREE_SEMITONES = {"1": 0, "2": 2, "3": 4, "4": 5, "5": 7, "6": 9, "7": 11}
NOTE_RE = re.compile(r"(?<![A-Za-z0-9])([#b]?)([1-7])([\^,]*)(?![0-9])")


def analyze_music_features(raw_text: str, score_info: dict[str, str]) -> tuple[str, str, str]:
    """Return (scale_class, meter_class, range_class) from TMD score body."""
    raw_meter = (score_info.get("meter") or "").strip()
    meter_cls = raw_meter if raw_meter in ("2/4", "4/4", "3/4", "6/8") else "other"

    # Strip block comments and lyric lines
    body = re.sub(r"/\*.*?\*/", " ", raw_text, flags=re.S)
    pitch_semis: list[int] = []
    degrees: list[str] = []
    accidental_count = 0

    for line in body.splitlines():
        s = line.strip()
        if not s or not s.startswith("|"):
            continue
        # Remove brace dynamics like {mf} or {p}
        s = re.sub(r"\{[^}]*\}", " ", s)
        for m in NOTE_RE.finditer(s):
            acc, deg, octs = m.group(1), m.group(2), m.group(3)
            semi = DEGREE_SEMITONES[deg]
            if acc == "#":
                semi += 1
                accidental_count += 1
            elif acc == "b":
                semi -= 1
                accidental_count += 1
            semi += octs.count("^") * 12 - octs.count(",") * 12
            pitch_semis.append(semi)
            degrees.append(deg)

    if not pitch_semis:
        return "other", meter_cls, "other"

    span = max(pitch_semis) - min(pitch_semis)
    if span <= 9:
        range_cls = "narrow"
    elif span <= 12:
        range_cls = "octave"
    elif span <= 15:
        range_cls = "wide"
    else:
        range_cls = "very_wide"

    deg_set = set(degrees)
    last_deg = degrees[-1]
    key_str = (score_info.get("key") or "").lower()
    is_minor_key = "m" in key_str and "maj" not in key_str

    if is_minor_key or last_deg == "6":
        scale_cls = "minor"
    elif last_deg in ("2", "3", "4", "7") and ("4" in deg_set or accidental_count >= 2):
        scale_cls = "modal"
    elif deg_set.issubset({"1", "2", "3", "5", "6"}) and accidental_count <= 1:
        scale_cls = "penta_major"
    elif last_deg in ("1", "3", "5"):
        scale_cls = "diatonic_major"
    else:
        scale_cls = "modal"

    return scale_cls, meter_cls, range_cls


def extract_volume_year(col_id: str, vol_id: str, default_year: int) -> int:
    # Per-volume accurate years where known
    vol_years = {
        ("shogaku_shokashu", "shohen_992051"): 1881,
        ("shogaku_shokashu", "dai2hen_992052"): 1883,
        ("shogaku_shokashu", "dai3hen_992053"): 1884,
        ("izawa_shogaku_shoka", "kan_1_855321"): 1892,
        ("izawa_shogaku_shoka", "kan_4_3151"): 1893,
        ("izawa_shogaku_shoka", "kan_5_3152"): 1893,
        ("izawa_shogaku_shoka", "kan_6_3153"): 1893,
        ("jinjo_shogaku_shoka", "grade_1_4103"): 1911,
        ("jinjo_shogaku_shoka", "grade_2_4102"): 1911,
        ("jinjo_shogaku_shoka", "grade_3_4079"): 1912,
        ("jinjo_shogaku_shoka", "grade_4_4080"): 1912,
        ("jinjo_shogaku_shoka", "grade_5_4100"): 1913,
        ("jinjo_shogaku_shoka", "grade_6_4078"): 1914,
        ("shintei_jinjo_shoka", "grade_1_4085"): 1932,
        ("shintei_jinjo_shoka", "grade_2_4086"): 1932,
        ("shintei_jinjo_shoka", "grade_3_4087"): 1932,
        ("shintei_jinjo_shoka", "grade_4_4088"): 1933,
        ("shintei_jinjo_shoka", "grade_5_4081"): 1933,
        ("shintei_jinjo_shoka", "grade_6_4082"): 1933,
        ("shokacho", "vol_appendix"): 1922,
        ("kogakko_shoka", "grade_1"): 1934,
        ("kogakko_shoka", "grade_2"): 1936,
        ("kogakko_shoka", "grade_3"): 1936,
        ("kogakko_shoka", "grade_4"): 1937,
        ("kogakko_shoka", "grade_5"): 1938,
        ("kogakko_shoka", "grade_6"): 1939,
        ("kogakko_shoka", "koto_1"): 1941,
        ("kogakko_shoka", "koto_2"): 1942,
    }
    return vol_years.get((col_id, vol_id), default_year)


def deterministic_jitter(seed_str: str) -> tuple[float, float]:
    h = 2166136261
    for ch in seed_str:
        h ^= ord(ch)
        h = (h * 16777619) & 0xFFFFFFFF
    a = ((h & 0xFFFF) / 65535.0) - 0.5
    b = (((h >> 16) & 0xFFFF) / 65535.0) - 0.5
    return a, b


def main() -> None:
    col_order_index = {cid: idx for idx, (cid, _) in enumerate(COLLECTIONS_ORDER)}

    # 1. Discover all song directories containing a main .tmd file
    song_dirs: list[Path] = []
    for col_id, _ in COLLECTIONS_ORDER:
        col_dir = DOCS_ROOT / col_id
        if not col_dir.is_dir():
            continue
        for md_path in sorted(col_dir.rglob("index.md")):
            song_dir = md_path.parent
            tmd_files = [p for p in song_dir.glob("*.tmd") if not p.name.endswith("_piano.tmd")]
            if not tmd_files:
                continue
            song_dirs.append(song_dir)

    by_col: dict[str, list[dict]] = defaultdict(list)
    for song_dir in song_dirs:
        rel_dir = song_dir.relative_to(DOCS_ROOT).as_posix()
        col_id, vol_id = resolve_col_and_vol(song_dir)
        if col_id not in GALAXY_CONFIG:
            continue
        try:
            tmd_path = choose_main_tmd(song_dir)
        except Exception:
            continue

        raw_text = tmd_path.read_text(encoding="utf-8", errors="ignore")
        header_text = "\n".join(raw_text.splitlines()[:35])
        parsed_title, parsed_credits, _, score_info = parse_metadata(raw_text)
        title = (parsed_title or song_dir.name).strip()
        credits_list = [c.strip() for c in parsed_credits if c.strip()]
        credits_str = " ／ ".join(credits_list[:3])
        lyricists, composers = extract_authors(credits_list)

        cfg = GALAXY_CONFIG[col_id]
        year = extract_volume_year(col_id, vol_id, cfg["year"])
        vol_label = get_volume_nav_title(col_id, vol_id)
        origin = resolve_origin(header_text)
        theme = resolve_theme(header_text)
        scale_cls, meter_cls, range_cls = analyze_music_features(raw_text, score_info)
        cer = is_ceremonial(col_id, song_dir.name, title, header_text)

        by_col[col_id].append(
            {
                "id": rel_dir,
                "t": title,
                "c": col_id,
                "v": vol_label,
                "y": year,
                "o": origin,
                "th": theme,
                "sc": scale_cls,
                "mt": meter_cls,
                "rg": range_cls,
                "cr": credits_str,
                "lyricists": lyricists,
                "composers": composers,
                "cer": 1 if cer else 0,
                "shichigo": '~ "tag: lyric_meter:shichigo"' in _extract_header_text(raw_text).splitlines(),
                "shichigo_variant": '~ "tag: lyric_meter:shichigo_variant"' in _extract_header_text(raw_text).splitlines(),
            }
        )

    # 1b. Build author spectra (top-8 lyricists / composers, rest -> "other")
    for mode_key, mode_label, people_key, node_field, role_label in (
        ("lyricist", "作詞者光譜", "lyricists", "ly", "作詞"),
        ("composer", "作曲者光譜", "composers", "cp", "作曲"),
    ):
        counter: dict[str, int] = defaultdict(int)
        for items in by_col.values():
            for it in items:
                for name in it[people_key]:
                    counter[name] += 1
        top = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))[:8]
        name_to_cls = {name: f"p{i}" for i, (name, _) in enumerate(top)}
        classes = [
            {"id": f"p{i}", "label": f"{name}（{cnt} 首）", "color": AUTHOR_PALETTE[i]}
            for i, (name, cnt) in enumerate(top)
        ]
        classes.append({"id": "other", "label": f"其他{role_label}者（含未署名）", "color": "#94A3B8"})
        SPECTRAL_MODES[mode_key] = {"label": mode_label, "field": node_field, "classes": classes}
        for items in by_col.values():
            for it in items:
                cls = "other"
                for name in it[people_key]:
                    if name in name_to_cls:
                        cls = name_to_cls[name]
                        break
                it[node_field] = cls

    # 2. Place stars in each galaxy using golden-angle spiral (slightly elliptical)
    nodes: list[dict] = []
    id_to_idx: dict[str, int] = {}
    galaxies: list[dict] = []
    golden_angle = math.pi * (3.0 - math.sqrt(5.0))

    for col_id, _ in COLLECTIONS_ORDER:
        items = by_col.get(col_id, [])
        if not items:
            continue
        cfg = GALAXY_CONFIG[col_id]
        cx, cy = cfg["cx"], cfg["cy"]
        n = len(items)
        # Galaxy visual radius proportional to sqrt(n)
        max_r = max(36.0, min(175.0, 14.0 + math.sqrt(n) * 9.8))

        # Sort items by volume then id so volumes form coherent spiral bands
        items.sort(key=lambda s: (s["v"], s["id"]))

        for k, item in enumerate(items):
            frac = (k + 0.6) / max(n, 1)
            r = max_r * math.sqrt(frac)
            theta = k * golden_angle
            jx, jy = deterministic_jitter(item["id"])
            # Slightly flatter ellipse (1.12 x 0.88) for galaxy feel
            px = cx + r * math.cos(theta) * 1.12 + jx * 7.0
            py = cy + r * math.sin(theta) * 0.88 + jy * 7.0

            idx = len(nodes)
            node = {
                "i": idx,
                "id": item["id"],
                "t": item["t"],
                "c": col_id,
                "v": item["v"],
                "y": item["y"],
                "o": item["o"],
                "th": item["th"],
                "sc": item["sc"],
                "mt": item["mt"],
                "rg": item["rg"],
                "ly": item["ly"],
                "cp": item["cp"],
                "x": round(px, 1),
                "py": round(py, 1),
            }
            if item["cr"]:
                node["cr"] = item["cr"]
            if item["cer"]:
                node["cer"] = 1
            if item["shichigo"] or item["shichigo_variant"]:
                node["shichigo"] = 1
            if item["shichigo_variant"]:
                node["shichigoVariant"] = 1
            nodes.append(node)
            id_to_idx[item["id"]] = idx

        galaxies.append(
            {
                "id": col_id,
                "title": cfg["short"],
                "fullTitle": COLLECTION_TITLES.get(col_id, cfg["short"]),
                "year": cfg["year"],
                "yearLabel": cfg["year_label"],
                "region": cfg["region"],
                "cx": cx,
                "cy": cy,
                "r": round(max_r, 1),
                "count": n,
                "cerCount": sum(1 for it in items if it["cer"]),
            }
        )

    # 3. Build chronological life-trajectory links from duplicate_songs.json
    links: list[dict] = []
    dup_groups_out: dict[str, dict] = {}

    dup_path = DOCS_ROOT / "duplicate_songs.json"
    if dup_path.is_file():
        dup_data = json.loads(dup_path.read_text(encoding="utf-8"))
        used_gids: set[str] = set()
        for g in dup_data.get("duplicate_groups", []):
            base_gid = g["id"]
            gid = base_gid
            suffix = 2
            while gid in used_gids:
                gid = f"{base_gid}_{suffix}"
                suffix += 1
            used_gids.add(gid)
            member_idxs = []
            seen = set()
            for entry in g.get("entries", []):
                rd = entry.get("rel_dir", "")
                if rd in id_to_idx and id_to_idx[rd] not in seen:
                    seen.add(id_to_idx[rd])
                    member_idxs.append(id_to_idx[rd])
            if len(member_idxs) < 2:
                continue

            # Sort chronologically: year -> japan before taiwan -> collection order
            member_idxs.sort(
                key=lambda idx: (
                    nodes[idx]["y"],
                    0 if GALAXY_CONFIG[nodes[idx]["c"]]["region"] == "japan" else 1,
                    col_order_index.get(nodes[idx]["c"], 999),
                    idx,
                )
            )
            years = [nodes[idx]["y"] for idx in member_idxs]
            cols = {nodes[idx]["c"] for idx in member_idxs}
            span = max(years) - min(years)
            is_cer_group = all(nodes[idx].get("cer") == 1 for idx in member_idxs)

            dup_groups_out[gid] = {
                "t": g.get("title", nodes[member_idxs[0]]["t"]),
                "m": member_idxs,
                "minY": min(years),
                "maxY": max(years),
                "span": span,
                "cols": len(cols),
                "cer": 1 if is_cer_group else 0,
            }

            for idx in member_idxs:
                nodes[idx]["dg"] = gid
                nodes[idx]["span"] = span
                nodes[idx]["cnt"] = len(cols)

            # Branching colonial lineage:
            # Japan mainland feeds Taiwan and Korea independently; never chain Taiwan <-> Korea directly.
            jp_idxs = [i for i in member_idxs if GALAXY_CONFIG[nodes[i]["c"]]["region"] == "japan"]
            tw_idxs = [i for i in member_idxs if GALAXY_CONFIG[nodes[i]["c"]]["region"] == "taiwan"]
            kr_idxs = [i for i in member_idxs if GALAXY_CONFIG[nodes[i]["c"]]["region"] == "korea"]

            def _chain(seq: list[int]) -> None:
                for a, b in zip(seq, seq[1:]):
                    links.append(
                        {
                            "s": a,
                            "t": b,
                            "k": "dup",
                            "g": gid,
                            "span": span,
                            "cols": len(cols),
                        }
                    )

            def _attach_from_japan(branch: list[int]) -> None:
                if not jp_idxs or not branch:
                    return
                first_y = nodes[branch[0]]["y"]
                earlier_jp = [i for i in jp_idxs if nodes[i]["y"] <= first_y]
                src = earlier_jp[-1] if earlier_jp else jp_idxs[0]
                links.append(
                    {
                        "s": src,
                        "t": branch[0],
                        "k": "dup",
                        "g": gid,
                        "span": span,
                        "cols": len(cols),
                    }
                )

            _chain(jp_idxs)
            _chain(tw_idxs)
            _chain(kr_idxs)
            _attach_from_japan(tw_idxs)
            _attach_from_japan(kr_idxs)

    # 4. Add same_melody (換詞續命) and same_lyrics (重新譜曲) links
    def add_variant_links(json_filename: str, link_kind: str) -> None:
        p = DOCS_ROOT / json_filename
        if not p.is_file():
            return
        data = json.loads(p.read_text(encoding="utf-8"))
        for gi, g in enumerate(data.get("groups", [])):
            reps = []
            for ver in g.get("versions", []):
                occ_idxs = [
                    id_to_idx[o["rel_dir"]]
                    for o in ver.get("occurrences", [])
                    if o.get("rel_dir") in id_to_idx
                ]
                if not occ_idxs:
                    continue
                occ_idxs.sort(key=lambda idx: (nodes[idx]["y"], idx))
                reps.append(occ_idxs[0])
            if len(reps) < 2:
                continue
            reps.sort(key=lambda idx: (nodes[idx]["y"], idx))
            years = [nodes[idx]["y"] for idx in reps]
            span = max(years) - min(years)
            jp_reps = [i for i in reps if GALAXY_CONFIG[nodes[i]["c"]]["region"] == "japan"]
            tw_reps = [i for i in reps if GALAXY_CONFIG[nodes[i]["c"]]["region"] == "taiwan"]
            kr_reps = [i for i in reps if GALAXY_CONFIG[nodes[i]["c"]]["region"] == "korea"]

            def _add_vlink(a: int, b: int) -> None:
                if a == b:
                    return
                links.append(
                    {
                        "s": a,
                        "t": b,
                        "k": link_kind,
                        "g": f"{link_kind}_{gi}",
                        "span": span,
                        "cols": len(reps),
                    }
                )

            for seq in (jp_reps, tw_reps, kr_reps):
                for a, b in zip(seq, seq[1:]):
                    _add_vlink(a, b)
            for branch in (tw_reps, kr_reps):
                if jp_reps and branch:
                    earlier_jp = [i for i in jp_reps if nodes[i]["y"] <= nodes[branch[0]]["y"]]
                    src = earlier_jp[-1] if earlier_jp else jp_reps[0]
                    _add_vlink(src, branch[0])

    add_variant_links("same_melody_songs.json", "mel")
    add_variant_links("same_lyrics_songs.json", "lyr")

    # 5. Compute lifespan class per node & summary stats
    for n in nodes:
        cnt = n.get("cnt", 1)
        span = n.get("span", 0)
        if cnt < 2:
            n["lf"] = "single"
        elif span >= 30:
            n["lf"] = "immortal"
        elif span >= 20:
            n["lf"] = "long"
        elif span >= 10:
            n["lf"] = "mid"
        else:
            n["lf"] = "short"

    # 5b. Compute Ghost Sources ("未收錄源頭 / 暗星") without affecting real corpus stats
    track_start_re = re.compile(r"^\s*[A-Za-z0-9_]+\s*:[^{}\n]*\{", re.M)
    node_headers: list[str] = []
    for n in nodes:
        tmd_dir = DOCS_ROOT / n["id"]
        hdr = ""
        try:
            tmd_path = choose_main_tmd(tmd_dir)
            raw = tmd_path.read_text(encoding="utf-8", errors="ignore")
            m_tr = track_start_re.search(raw)
            hdr = raw[: m_tr.start()] if m_tr else raw[:2000]
        except Exception:
            pass
        node_headers.append(hdr)

    ghosts_out: list[dict] = []
    for gs in GHOST_SOURCES:
        hdr_pat = re.compile(gs["header_re"]) if gs.get("header_re") else None
        title_set = set(gs.get("titles", []))
        targets: list[int] = []
        for idx, n in enumerate(nodes):
            t_clean = re.sub(r"\s*[（(].*?[)）]\s*$", "", n["t"]).strip()
            matched = False
            if hdr_pat and hdr_pat.search(node_headers[idx]):
                matched = True
            elif t_clean in title_set or n["t"].strip() in title_set:
                matched = True
            if matched:
                targets.append(idx)
        if not targets:
            continue
        r = max(24.0, min(58.0, 18.0 + math.sqrt(len(targets)) * 5.2))
        ghosts_out.append(
            {
                "id": gs["id"],
                "title": gs["short"],
                "fullTitle": gs["full"],
                "year": gs["year"],
                "yearLabel": gs["year_label"],
                "region": gs["region"],
                "cx": gs["cx"],
                "cy": gs["cy"],
                "r": round(r, 1),
                "note": gs["note"],
                "url": gs.get("url", ""),
                "targets": targets,
            }
        )

    non_cer_nodes = [n for n in nodes if not n.get("cer")]
    non_cer_groups = [g for g in dup_groups_out.values() if not g["cer"] and g["cols"] >= 2]
    long_lived_20 = [g for g in non_cer_groups if g["span"] >= 20]
    long_lived_40 = [g for g in non_cer_groups if g["span"] >= 40]

    output = {
        "canvas": {"width": 3400, "height": 2140},
        "eras": [
            {"label": "明治期", "years": "1892–1911", "x1": 80, "x2": 1030},
            {"label": "大正期", "years": "1912–1926", "x1": 1030, "x2": 1950},
            {"label": "昭和前期", "years": "1927–1936", "x1": 1950, "x2": 2920},
            {"label": "戰時・國民學校期", "years": "1937–1945", "x1": 2920, "x2": 3340},
        ],
        "spectral": SPECTRAL_CLASSES,
        "spectralModes": SPECTRAL_MODES,
        "stats": {
            "totalSongs": len(nodes),
            "shichigoSongs": sum(n.get("shichigo", 0) for n in nodes),
            "shichigoVariantSongs": sum(n.get("shichigoVariant", 0) for n in nodes),
            "nonCerSongs": len(non_cer_nodes),
            "cerSongs": len(nodes) - len(non_cer_nodes),
            "galaxyCount": len(galaxies),
            "ghostCount": len(ghosts_out),
            "crossTextbookGroups": len(non_cer_groups),
            "span20Groups": len(long_lived_20),
            "span40Groups": len(long_lived_40),
        },
        "galaxies": galaxies,
        "ghosts": ghosts_out,
        "nodes": nodes,
        "links": links,
        "groups": dup_groups_out,
    }

    out_path = DOCS_ROOT / "starmap_data.json"
    out_path.write_text(json.dumps(output, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    size_kb = out_path.stat().st_size / 1024
    print(
        f"Wrote {out_path} ({size_kb:.1f} KB): "
        f"{len(nodes)} songs ({len(non_cer_nodes)} non-ceremonial, {len(nodes) - len(non_cer_nodes)} ceremonial), "
        f"{len(galaxies)} galaxies, {len(links)} links, "
        f"{len(non_cer_groups)} cross-textbook groups "
        f"({len(long_lived_20)} >=20y, {len(long_lived_40)} >=40y)."
    )


if __name__ == "__main__":
    main()
