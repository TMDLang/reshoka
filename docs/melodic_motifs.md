---
title: "全庫常用樂句主題與作曲家旋律指紋分析（去重後 1545 首唯一曲目）"
description: "利用 Re:shōka 純文字首調 TMD 樂譜資料集，對去重後 1545 首 1881–1945 年臺灣、日本與朝鮮唱歌教材進行長音與休止符斷句、相對八度歸一化旋律分析，整理常用樂句主題、強拍與弱起起句公式、終止式、明治／大正／昭和時代分水嶺，以及一條慎三郎、赤尾寅吉、梁田貞、中山晉平等作曲家的招牌旋律指紋。"
keywords: "旋律動機, 樂句主題, 弱起拍, n-gram, 首調簡譜, TMD, 計算音樂學, 一條慎三郎, 赤尾寅吉, 梁田貞, 中山晉平, 日治時期唱歌"
---

# 全庫常用樂句主題與作曲家旋律指紋分析

本專題利用 Re:shōka 全庫純文字 **TMD 首調樂譜**，針對去重後的 **1,545 首唯一曲目**（1881–1945 年，共切分出 **11,886 個樂句**）進行計算音樂學統計，分析跨時代唱歌教材中最常反覆出現的旋律動機、強拍與弱起起句、終止式慣用語，以及不同時代與作曲家之間的風格指紋。

## 一、樂句切分與計算方法

1. **跨冊去重**：依據[全站歌曲去重統計](duplicate_songs.md)，每個重複收錄群組僅保留最早出版的 1 首代表曲（共計 1,545 首有效唯一曲目），避免高頻官定曲過度放大權重。
2. **長音＋休止符自然斷句（保留弱起歸屬）**：僅解析原譜主旋律軌（排除鋼琴伴奏譜），遇到**休止符 `0`** 或 **長音收束**（單音時值 ≥ 2 拍，如二分／附點二分／全音符；`6/8` 拍下 ≥ 1.5 拍）時，於長音結束後切斷樂句。此做法不硬切小節線，使緊接在長音或休止符之後的**弱起音（Anacrusis）**自然歸屬至下一樂句的開頭，避免前句尾音與次句起音誤拼。
3. **相對八度歸一化（Movable-Do Octave Normalization）**：TMD 本身採首調相對音高（`1`–`7`），但不同調號（如 `?= C` 與 `?= G`）會因兒童音域配置而使同一條旋律輪廓相差一個八度記號（例如 `5 1^ 2^ 3^` 與 `5_ 1 2 3`）。本分析保留各音間的真實上下行方向，並將整組動機平移至統一基準八度，使相同旋律輪廓得以正確合併。
4. **旋律骨架與曲目覆蓋數**：折疊連續相同音高（凸顯純音高走向），並以**出現於幾首不同曲目（Document Frequency）**排名，確保單曲內的反覆不扭曲全庫比例。

---

## 二、全庫最常見樂句主題（已排除跨句誤拼）

### 1. 最常見 4 音旋律骨架

| 排名 | 樂句骨架（首調簡譜） | 出現曲數 | 全庫佔比 | 代表曲目 |
| :-: | :--- | ---: | ---: | :--- |
| 1 | `3 2 1 2` | 635 | 41.1% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[春山（1881）](shogaku_shokashu/shohen_992051/02_haruyama/index.md)、[櫻紅葉（1881）](shogaku_shokashu/shohen_992051/11_sakura_momiji/index.md) |
| 2 | `1 2 3 2` | 533 | 34.5% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[春風（1881）](shogaku_shokashu/shohen_992051/10_harukaze/index.md)、[思ひいづれば（1881）](shogaku_shokashu/shohen_992051/24_omoiizureba/index.md) |
| 3 | `2 1 2 3` | 524 | 33.9% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[春山（1881）](shogaku_shokashu/shohen_992051/02_haruyama/index.md)、[和歌の浦（1881）](shogaku_shokashu/shohen_992051/06_waka_no_ura/index.md) |
| 4 | `2 3 2 1` | 518 | 33.5% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[春山（1881）](shogaku_shokashu/shohen_992051/02_haruyama/index.md)、[和歌の浦（1881）](shogaku_shokashu/shohen_992051/06_waka_no_ura/index.md) |
| 5 | `5 6 5 3` | 516 | 33.4% | [松の木蔭（1881）](shogaku_shokashu/shohen_992051/14_matsu_no_kokage/index.md)、[五常の歌（1881）](shogaku_shokashu/shohen_992051/32_gojo_no_uta/index.md)、[鏡なす（1883）](shogaku_shokashu/dai2hen_992052/39_kagami_nasu/index.md) |
| 6 | `5 3 2 1` | 490 | 31.7% | [思ひいづれば（1881）](shogaku_shokashu/shohen_992051/24_omoiizureba/index.md)、[玉の宮居（1881）](shogaku_shokashu/shohen_992051/30_tama_no_miyai/index.md)、[五常の歌（1881）](shogaku_shokashu/shohen_992051/32_gojo_no_uta/index.md) |
| 7 | `6 5 3 2` | 444 | 28.7% | [春のやよひ（1881）](shogaku_shokashu/shohen_992051/15_haru_no_yayoi/index.md)、[わが日の本（1881）](shogaku_shokashu/shohen_992051/16_waga_hinomoto/index.md)、[閨の板戸（1881）](shogaku_shokashu/shohen_992051/19_neya_no_itado/index.md) |
| 8 | `3 5 6 5` | 385 | 24.9% | [年たつ今朝（1883）](shogaku_shokashu/dai2hen_992052/36_toshi_tatsu_kesa/index.md)、[岩もる水（1883）](shogaku_shokashu/dai2hen_992052/40_iwa_moru_mizu/index.md)、[寧樂の都（1884）](shogaku_shokashu/dai3hen_992053/55_nara_no_miyako/index.md) |
| 9 | `4 3 2 1` | 357 | 23.1% | [千代に（1881）](shogaku_shokashu/shohen_992051/05_chiyo_ni/index.md)、[春は花（1881）](shogaku_shokashu/shohen_992051/07_haru_wa_hana/index.md)、[鶯（1881）](shogaku_shokashu/shohen_992051/08_uguisu/index.md) |
| 10 | `1 2 3 5` | 349 | 22.6% | [燕（1883）](shogaku_shokashu/dai2hen_992052/38_tsubame/index.md)、[あふげば尊し（1884）](shogaku_shokashu/dai3hen_992053/53_aogeba_toutoshi/index.md)、[寧樂の都（1884）](shogaku_shokashu/dai3hen_992053/55_nara_no_miyako/index.md) |

### 2. 最常見 5 音旋律骨架

| 排名 | 樂句骨架（首調簡譜） | 出現曲數 | 全庫佔比 | 代表曲目 |
| :-: | :--- | ---: | ---: | :--- |
| 1 | `3 2 1 2 3` | 369 | 23.9% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[春山（1881）](shogaku_shokashu/shohen_992051/02_haruyama/index.md)、[螢（1881）](shogaku_shokashu/shohen_992051/20_hotaru/index.md) |
| 2 | `1 2 3 2 1` | 338 | 21.9% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[春風（1881）](shogaku_shokashu/shohen_992051/10_harukaze/index.md)、[思ひいづれば（1881）](shogaku_shokashu/shohen_992051/24_omoiizureba/index.md) |
| 3 | `5 6 5 3 2` | 261 | 16.9% | [五常の歌（1881）](shogaku_shokashu/shohen_992051/32_gojo_no_uta/index.md)、[鏡なす（1883）](shogaku_shokashu/dai2hen_992052/39_kagami_nasu/index.md)、[母のおもひ（1884）](shogaku_shokashu/dai3hen_992053/57_haha_no_omoi/index.md) |
| 4 | `5 3 2 1 2` | 256 | 16.6% | [思ひいづれば（1881）](shogaku_shokashu/shohen_992051/24_omoiizureba/index.md)、[玉の宮居（1881）](shogaku_shokashu/shohen_992051/30_tama_no_miyai/index.md)、[四季の月（1884）](shogaku_shokashu/dai3hen_992053/66_shiki_no_tsuki/index.md) |
| 5 | `6 5 3 2 1` | 249 | 16.1% | [五常の歌（1881）](shogaku_shokashu/shohen_992051/32_gojo_no_uta/index.md)、[四季の月（1884）](shogaku_shokashu/dai3hen_992053/66_shiki_no_tsuki/index.md)、[天長節（1889）](chuto_shokashu/chuto_855558/03_tenchosetsu/index.md) |
| 6 | `3 5 6 5 3` | 209 | 13.5% | [岩もる水（1883）](shogaku_shokashu/dai2hen_992052/40_iwa_moru_mizu/index.md)、[四季の月（1884）](shogaku_shokashu/dai3hen_992053/66_shiki_no_tsuki/index.md)、[君が代（1889）](chuto_shokashu/chuto_855558/01_kimi_ga_yo/index.md) |
| 7 | `5 3 1 2 3` | 198 | 12.8% | [御國の民（1889）](chuto_shokashu/chuto_855558/10_mikuni_no_tami/index.md)、[卒業式の歌（1893）](izawa_shogaku_shoka/kan_4_3151/18_sotsugyoshiki_no_uta/index.md)、[日本三景（1893）](izawa_shogaku_shoka/kan_4_3151/5_nihon_sankei/index.md) |
| 8 | `6 5 3 1 2` | 170 | 11.0% | [螢（1881）](shogaku_shokashu/shohen_992051/20_hotaru/index.md)、[山家（1893）](izawa_shogaku_shoka/kan_5_3152/13_yamaga/index.md)、[天長節（1893）](izawa_shogaku_shoka/kan_5_3152/7_tenchosetsu/index.md) |
| 9 | `2 1 2 3 2` | 169 | 10.9% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[思ひいづれば（1881）](shogaku_shokashu/shohen_992051/24_omoiizureba/index.md)、[隅田川（1881）](shogaku_shokashu/shohen_992051/26_sumidagawa/index.md) |
| 10 | `2 3 2 1 2` | 167 | 10.8% | [玉の宮居（1881）](shogaku_shokashu/shohen_992051/30_tama_no_miyai/index.md)、[大和撫子（1881）](shogaku_shokashu/shohen_992051/31_yamato_nadeshiko/index.md)、[遊獵（1883）](shogaku_shokashu/dai2hen_992052/42_yuryo/index.md) |

### 3. 最常見 6 音旋律骨架

| 排名 | 樂句骨架（首調簡譜） | 出現曲數 | 全庫佔比 | 代表曲目 |
| :-: | :--- | ---: | ---: | :--- |
| 1 | `5 3 2 1 2 3` | 155 | 10.0% | [思ひいづれば（1881）](shogaku_shokashu/shohen_992051/24_omoiizureba/index.md)、[玉の宮居（1881）](shogaku_shokashu/shohen_992051/30_tama_no_miyai/index.md)、[天長節（1889）](chuto_shokashu/chuto_855558/03_tenchosetsu/index.md) |
| 2 | `5 6 5 3 2 1` | 151 | 9.8% | [五常の歌（1881）](shogaku_shokashu/shohen_992051/32_gojo_no_uta/index.md)、[四季の月（1884）](shogaku_shokashu/dai3hen_992053/66_shiki_no_tsuki/index.md)、[天長節（1889）](chuto_shokashu/chuto_855558/03_tenchosetsu/index.md) |
| 3 | `6 5 3 2 1 2` | 134 | 8.7% | [四季の月（1884）](shogaku_shokashu/dai3hen_992053/66_shiki_no_tsuki/index.md)、[天長節（1889）](chuto_shokashu/chuto_855558/03_tenchosetsu/index.md)、[花さく春（1892）](izawa_shogaku_shoka/kan_1_855321/12_hana_saku_haru/index.md) |
| 4 | `3 2 1 2 3 2` | 130 | 8.4% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[思ひいづれば（1881）](shogaku_shokashu/shohen_992051/24_omoiizureba/index.md)、[隅田川（1881）](shogaku_shokashu/shohen_992051/26_sumidagawa/index.md) |
| 5 | `1 2 3 2 1 2` | 115 | 7.4% | [玉の宮居（1881）](shogaku_shokashu/shohen_992051/30_tama_no_miyai/index.md)、[大和撫子（1881）](shogaku_shokashu/shohen_992051/31_yamato_nadeshiko/index.md)、[春の夜（1884）](shogaku_shokashu/dai3hen_992053/51_haru_no_yo/index.md) |
| 6 | `1 2 3 5 6 5` | 102 | 6.6% | [松の操（1893）](izawa_shogaku_shoka/kan_4_3151/10_matsu_no_misao/index.md)、[地久節（1893）](izawa_shogaku_shoka/kan_5_3152/1_chikyu_setsu/index.md)、[雪（1893）](izawa_shogaku_shoka/kan_6_3153/2_yuki/index.md) |
| 7 | `3 5 6 5 3 2` | 101 | 6.5% | [四季の月（1884）](shogaku_shokashu/dai3hen_992053/66_shiki_no_tsuki/index.md)、[天長節（1889）](chuto_shokashu/chuto_855558/03_tenchosetsu/index.md)、[三千餘萬（1889）](chuto_shokashu/chuto_855558/05_sanzen_yoman/index.md) |
| 8 | `3 2 1 2 3 5` | 97 | 6.3% | [燕（1883）](shogaku_shokashu/dai2hen_992052/38_tsubame/index.md)、[寧樂の都（1884）](shogaku_shokashu/dai3hen_992053/55_nara_no_miyako/index.md)、[天長節（1889）](chuto_shokashu/chuto_855558/03_tenchosetsu/index.md) |
| 9 | `6 5 3 1 2 3` | 97 | 6.3% | [小犬（1902）](kyoeki_shoka/kan_1_854862/13_koinu/index.md)、[雪達磨（1902）](kyoeki_shoka/kan_1_854862/17_yukidaruma/index.md)、[祝ひ日（1902）](kyoeki_shoka/kan_1_854862/3_iwaibi/index.md) |
| 10 | `5_ 1 2 3 2 1` | 96 | 6.2% | [春の夜（1884）](shogaku_shokashu/dai3hen_992053/51_haru_no_yo/index.md)、[上野公園（1893）](izawa_shogaku_shoka/kan_4_3151/1_ueno_koen/index.md)、[櫻（1902）](kyoeki_shoka/kan_1_854862/1_sakura/index.md) |

```abc
X:1
T:全庫最常見 5 音旋律骨架 Top 6（以 C 大調首調示意）
L:1/4
K:C
| "#1 (369首)" E D C D E | "#2 (338首)" C D E D C | "#3 (261首)" G A G E D |
| "#4 (256首)" G E D C D | "#5 (249首)" A G E D C | "#6 (209首)" E G A G E |]
```

---

## 三、弱起拍比例、起句公式（Incipit）與終止式（Cadence）

全庫 1,545 首唯一曲目中，採**弱起拍（Anacrusis）**開頭者共 **388 首（25.1%）**，採**強拍起句**者共 **1157 首（74.9%）**。

| 時代 | 唯一曲數 | 弱起拍曲數 | 弱起拍比例 |
| :--- | ---: | ---: | ---: |
| 明治期（1881–1911） | 341 | 100 | 29.3% |
| 大正期（1912–1926） | 560 | 86 | 15.4% |
| 昭和期（1927–1945） | 644 | 202 | 31.4% |

### 1. 弱起拍起句骨架 Top 8（開頭前 4 音）

| 排名 | 樂句公式 | 曲數 | 該類佔比 | 代表曲目 |
| :-: | :--- | ---: | ---: | :--- |
| 1 | `5_ 1 2 3` | 51 | 13.1% | [思ひいづれば（1881）](shogaku_shokashu/shohen_992051/24_omoiizureba/index.md)、[春の野（1884）](shogaku_shokashu/dai3hen_992053/75_haru_no_no/index.md)、[天長節（1889）](chuto_shokashu/chuto_855558/03_tenchosetsu/index.md) |
| 2 | `5_ 1 3 2` | 18 | 4.6% | [螢（1881）](shogaku_shokashu/shohen_992051/20_hotaru/index.md)、[雲（1884）](shogaku_shokashu/dai3hen_992053/54_kumo/index.md)、[和氣清麿（1902）](kyoeki_shoka/kan_3_854864/14_wake_no_kiyomaro/index.md) |
| 3 | `5_ 1 3 5` | 12 | 3.1% | [岸の櫻（1883）](shogaku_shokashu/dai2hen_992052/41_kishi_no_sakura/index.md)、[進軍（1902）](kyoeki_shoka/kan_1_854862/20_shingun/index.md)、[花の曉（二部）（1923）](shoka_kyozai_shu_1923/koto_1_2/18_hana_no_akatsuki/index.md) |
| 4 | `5_ 1 7_ 1` | 12 | 3.1% | [五日の風（1883）](shogaku_shokashu/dai2hen_992052/46_itsuka_no_kaze/index.md)、[學び（1884）](shogaku_shokashu/dai3hen_992053/68_manabi/index.md)、[やすみの鐘（1902）](kyoeki_shoka/kan_1_854862/8_yasumi_no_kane/index.md) |
| 5 | `3 6 7 1^` | 12 | 3.1% | [めぐれる車（1884）](shogaku_shokashu/dai3hen_992053/58_megureru_kuruma/index.md)、[秋の夕暮（1884）](shogaku_shokashu/dai3hen_992053/60_aki_no_yugure/index.md)、[秋艸（1884）](shogaku_shokashu/dai3hen_992053/62_akikusa/index.md) |
| 6 | `5 1^ 5 3` | 9 | 2.3% | [君なる神（1889）](chuto_shokashu/chuto_855558/17_kimi_naru_kami/index.md)、[一月の遊び（1902）](kyoeki_shoka/kan_1_854862/14_ichigatsu_no_asobi/index.md)、[海國男兒（1910）](kyoka_togo_chugaku_shoka/kan_2_855555/11_kaikoku_danji/index.md) |
| 7 | `5_ 3 2 1` | 9 | 2.3% | [松の操（1902）](kyoeki_shoka/kan_3_854864/17_matsu_no_misao/index.md)、[螢（1902）](kyoeki_shoka/kan_3_854864/6_hotaru/index.md)、[亡き友（1902）](kyoeki_shoka/kan_4_854865/18_naki_tomo/index.md) |
| 8 | `5 1^ 7 6` | 8 | 2.1% | [うつくしき（1881）](shogaku_shokashu/shohen_992051/18_utsukushiki/index.md)、[遊獵（1883）](shogaku_shokashu/dai2hen_992052/42_yuryo/index.md)、[憲法發布の頌（1889）](chuto_shokashu/chuto_855558/18_kenpo_happu_no_sho/index.md) |

### 2. 強拍起句骨架 Top 8（開頭前 4 音）

| 排名 | 樂句公式 | 曲數 | 該類佔比 | 代表曲目 |
| :-: | :--- | ---: | ---: | :--- |
| 1 | `5 6 5 3` | 57 | 4.9% | [岩もる水（1883）](shogaku_shokashu/dai2hen_992052/40_iwa_moru_mizu/index.md)、[君が代の初春（1889）](chuto_shokashu/chuto_855558/07_kimi_ga_yo_no_hatsuharu/index.md)、[朝起（1902）](kyoeki_shoka/kan_1_854862/5_asaoki/index.md) |
| 2 | `5_ 1 2 3` | 49 | 4.2% | [高き譽（1893）](izawa_shogaku_shoka/kan_4_3151/21_takaki_homare/index.md)、[琵琶湖（1893）](izawa_shogaku_shoka/kan_5_3152/15_biwako/index.md)、[航海（1902）](kyoeki_shoka/kan_1_854862/18_kokai/index.md) |
| 3 | `1 2 3 2` | 48 | 4.1% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[いはへ（1881）](shogaku_shokashu/shohen_992051/04_iwae/index.md)、[春風（1881）](shogaku_shokashu/shohen_992051/10_harukaze/index.md) |
| 4 | `1 2 3 5` | 44 | 3.8% | [宮さん（1892）](izawa_shogaku_shoka/kan_1_855321/15_miyasan/index.md)、[山家（1893）](izawa_shogaku_shoka/kan_5_3152/13_yamaga/index.md)、[日本男子（1893）](izawa_shogaku_shoka/kan_5_3152/17_nihon_danshi/index.md) |
| 5 | `1 2 3 4` | 34 | 2.9% | [春は花（1881）](shogaku_shokashu/shohen_992051/07_haru_wa_hana/index.md)、[鶯（1881）](shogaku_shokashu/shohen_992051/08_uguisu/index.md)、[野邊に（1881）](shogaku_shokashu/shohen_992051/09_nobe_ni/index.md) |
| 6 | `1 3 5 6` | 30 | 2.6% | [三千餘萬（1889）](chuto_shokashu/chuto_855558/05_sanzen_yoman/index.md)、[卒業式の歌（1893）](izawa_shogaku_shoka/kan_4_3151/18_sotsugyoshiki_no_uta/index.md)、[來れや來れ（1893）](izawa_shogaku_shoka/kan_5_3152/12_kitareya_kitare/index.md) |
| 7 | `5 3 2 1` | 30 | 2.6% | [ボート（1902）](kyoeki_shoka/kan_2_854863/2_boto/index.md)、[木の葉（1911）](jinjo_shogaku_shoka/grade_1_4103/16_ko_no_ha/index.md)、[犬（1911）](jinjo_shogaku_shoka/grade_1_4103/19_inu/index.md) |
| 8 | `1 3 2 1` | 28 | 2.4% | [御國の民（1889）](chuto_shokashu/chuto_855558/10_mikuni_no_tami/index.md)、[行軍を觀る（1902）](kyoeki_shoka/kan_2_854863/12_kogun_o_miru/index.md)、[泉（1902）](kyoeki_shoka/kan_2_854863/13_izumi/index.md) |

### 3. 最常見終止式骨架 Top 10（結尾末 4 音）

| 排名 | 樂句公式 | 曲數 | 該類佔比 | 代表曲目 |
| :-: | :--- | ---: | ---: | :--- |
| 1 | `2 3 2 1` | 134 | 8.7% | [かをれ（1881）](shogaku_shokashu/shohen_992051/01_kaore/index.md)、[春山（1881）](shogaku_shokashu/shohen_992051/02_haruyama/index.md)、[隅田川（1881）](shogaku_shokashu/shohen_992051/26_sumidagawa/index.md) |
| 2 | `5 3 2 1` | 129 | 8.3% | [五常の歌（1881）](shogaku_shokashu/shohen_992051/32_gojo_no_uta/index.md)、[鳥の聲（1883）](shogaku_shokashu/dai2hen_992052/34_tori_no_koe/index.md)、[霞か雲か（1883）](shogaku_shokashu/dai2hen_992052/35_kasumi_ka_kumo_ka/index.md) |
| 3 | `4 3 2 1` | 112 | 7.2% | [千代に（1881）](shogaku_shokashu/shohen_992051/05_chiyo_ni/index.md)、[春は花（1881）](shogaku_shokashu/shohen_992051/07_haru_wa_hana/index.md)、[鶯（1881）](shogaku_shokashu/shohen_992051/08_uguisu/index.md) |
| 4 | `1 3 2 1` | 88 | 5.7% | [いはへ（1881）](shogaku_shokashu/shohen_992051/04_iwae/index.md)、[和歌の浦（1881）](shogaku_shokashu/shohen_992051/06_waka_no_ura/index.md)、[寧樂の都（1884）](shogaku_shokashu/dai3hen_992053/55_nara_no_miyako/index.md) |
| 5 | `3 2 3 1` | 67 | 4.3% | [年たつ今朝（1883）](shogaku_shokashu/dai2hen_992052/36_toshi_tatsu_kesa/index.md)、[四の時（1893）](izawa_shogaku_shoka/kan_6_3153/12_shi_no_toki/index.md)、[一月の遊び（1902）](kyoeki_shoka/kan_1_854862/14_ichigatsu_no_asobi/index.md) |
| 6 | `1 2 3 1` | 59 | 3.8% | [天長節（1892）](izawa_shogaku_shoka/kan_1_855321/13_tenchosetsu/index.md)、[磯山元（1893）](izawa_shogaku_shoka/kan_6_3153/7_isoyamamoto/index.md)、[田植（1902）](kyoeki_shoka/kan_2_854863/4_taue/index.md) |
| 7 | `2 1 7_ 1` | 40 | 2.6% | [おぼろ（1881）](shogaku_shokashu/shohen_992051/28_oboro/index.md)、[榮ゆく御代（1883）](shogaku_shokashu/dai2hen_992052/45_sakayuku_miyo/index.md)、[小枝（1884）](shogaku_shokashu/dai3hen_992053/69_saeda/index.md) |
| 8 | `5 2 3 1` | 36 | 2.3% | [我國兵士（1910）](kyoka_togo_chugaku_shoka/kan_1_855554/05_wagakuni_heishi/index.md)、[織田信長（1910）](kyoka_togo_chugaku_shoka/kan_2_855555/02_oda_nobunaga/index.md)、[青葉（1912）](jinjo_shogaku_shoka/grade_3_4079/4_aoba/index.md) |
| 9 | `3 4 2 1` | 33 | 2.1% | [うつくしき（1881）](shogaku_shokashu/shohen_992051/18_utsukushiki/index.md)、[若紫（1881）](shogaku_shokashu/shohen_992051/21_wakamurasaki/index.md)、[ねむれよ子（1881）](shogaku_shokashu/shohen_992051/22_nemureyo_ko/index.md) |
| 10 | `5_ 3 2 1` | 28 | 1.8% | [螢（1902）](kyoeki_shoka/kan_3_854864/6_hotaru/index.md)、[亡き友（1902）](kyoeki_shoka/kan_4_854865/18_naki_tomo/index.md)、[嘉義中學校校歌（1925）](koka/08_kagi_chugakko_koka/index.md) |

---

## 四、三個時代的旋律分水嶺（相對全庫提升倍率 Lift）

以各時代出現比例除以全庫平均比例（**提升倍率 Lift**，門檻至少出現於 10 首曲目），可觀察明治、大正、昭和三個時期最具代表性的音階與跳進語彙轉變：

### 明治期（1881–1911）（共 341 首唯一曲目）

| 排名 | 4 音旋律骨架 | 該期曲數 | 該期佔比 | 全庫佔比 | 提升倍率 |
| :-: | :--- | ---: | ---: | ---: | ---: |
| 1 | `3 4 5 4` | 31 | 9.1% | 3.7% | **2.46×** |
| 2 | `4 5 4 3` | 35 | 10.3% | 4.3% | **2.37×** |
| 3 | `4 5 3 2` | 13 | 3.8% | 1.9% | **2.03×** |
| 4 | `5 4 3 2` | 111 | 32.6% | 16.1% | **2.02×** |
| 5 | `6 5 4' 5` | 12 | 3.5% | 1.8% | **1.94×** |
| 6 | `3 4 5 3` | 41 | 12.0% | 6.5% | **1.86×** |
| 7 | `3 4 5 1` | 11 | 3.2% | 1.7% | **1.85×** |
| 8 | `3 5 4 3` | 29 | 8.5% | 4.7% | **1.82×** |

### 大正期（1912–1926）（共 560 首唯一曲目）

| 排名 | 4 音旋律骨架 | 該期曲數 | 該期佔比 | 全庫佔比 | 提升倍率 |
| :-: | :--- | ---: | ---: | ---: | ---: |
| 1 | `3 5 3 6` | 23 | 4.1% | 2.1% | **1.92×** |
| 2 | `1 5_ 1 5_` | 11 | 2.0% | 1.0% | **1.90×** |
| 3 | `2 1 5 3` | 17 | 3.0% | 1.6% | **1.88×** |
| 4 | `1^ 5 3 1` | 21 | 3.8% | 2.2% | **1.70×** |
| 5 | `3 1 5_ 1` | 16 | 2.9% | 1.7% | **1.70×** |
| 6 | `5 1 3 2` | 20 | 3.6% | 2.2% | **1.62×** |
| 7 | `1 2 6_ 1` | 10 | 1.8% | 1.1% | **1.62×** |
| 8 | `5 3 1 5` | 15 | 2.7% | 1.7% | **1.59×** |

### 昭和期（1927–1945）（共 644 首唯一曲目）

| 排名 | 4 音旋律骨架 | 該期曲數 | 該期佔比 | 全庫佔比 | 提升倍率 |
| :-: | :--- | ---: | ---: | ---: | ---: |
| 1 | `3 1 7_ 1` | 18 | 2.8% | 1.4% | **1.96×** |
| 2 | `2 3 5 1^` | 17 | 2.6% | 1.4% | **1.85×** |
| 3 | `6_ 7_ 2 1` | 10 | 1.6% | 0.8% | **1.85×** |
| 4 | `5 6 7 2^` | 10 | 1.6% | 0.8% | **1.85×** |
| 5 | `4 3 1 7_` | 19 | 3.0% | 1.6% | **1.82×** |
| 6 | `5_ 6_ 2 1` | 28 | 4.3% | 2.5% | **1.77×** |
| 7 | `5_ 4 3 2` | 10 | 1.6% | 0.9% | **1.71×** |
| 8 | `7_ 2 1 7_` | 12 | 1.9% | 1.1% | **1.69×** |

---

## 五、主要作曲家「旋律指紋」（Lift 排序，唯一曲目 ≥ 10 首）

以下統計站內具明確署名且唯一曲目達 10 首以上之作曲家，列出其作品中相較全庫平均出現倍率最高的 4 音旋律骨架（門檻至少出現於該作者 4 首不同作品）：

### 一條慎三郎（宮島慎三郎）（唯一曲目 29 首，弱起拍 11 首／38%）

| 排名 | 招牌骨架 | 出現曲數 | 作者佔比 | 全庫佔比 | 倍率 | 代表曲目 |
| :-: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | `2 1 2 5` | 6 | 20.7% | 3.5% | **5.92×** | [なはとび（1915）](kogakko_shokashu_1915/1_03_nawatobi/index.md)、[さあ遊びませう（1915）](kogakko_shokashu_1915/2_07_saa_asobimasho/index.md)、[皇太子殿下奉迎の歌（1923）](togu_gyokei_1923/01_kotaishi_denka_hogei_no_uta/index.md) |
| 2 | `6 3 2 1` | 4 | 13.8% | 2.6% | **5.33×** | [臺北第一師範學校校歌（1925）](koka/06_taihoku_daiichi_shihan_koka/index.md)、[臺灣警察歌（1929）](taiwan_keisatsuka/01_taiwan_keisatsuka/index.md)、[臺灣青年歌（1930）](taiwan_seinen_ka_1930/01_taiwan_seinen_ka/index.md) |
| 3 | `2 1 5_ 1` | 4 | 13.8% | 2.7% | **5.07×** | [なはとび（1915）](kogakko_shokashu_1915/1_03_nawatobi/index.md)、[臺北市民歌（1920）](taipei_shiminka/01_taipei_shiminka/index.md)、[皇太子殿下奉迎の歌（1923）](togu_gyokei_1923/01_kotaishi_denka_hogei_no_uta/index.md) |
| 4 | `6 5 3 6` | 4 | 13.8% | 2.8% | **4.96×** | [猫と蛙（1915）](kogakko_shokashu_1915/1_05_neko_to_kaeru/index.md)、[皇太子殿下奉迎の歌（1923）](togu_gyokei_1923/01_kotaishi_denka_hogei_no_uta/index.md)、[臺北第一師範學校校歌（1925）](koka/06_taihoku_daiichi_shihan_koka/index.md) |
| 5 | `3 2 1 5` | 6 | 20.7% | 5.6% | **3.67×** | [なはとび（1915）](kogakko_shokashu_1915/1_03_nawatobi/index.md)、[蘭の花（1915）](kogakko_shokashu_1915/1_06_ran_no_hana/index.md)、[勅語奉答（1915）](kogakko_shokashu_1915/3_01_chokugo_hoto/index.md) |
| 6 | `1 6_ 1 2` | 7 | 24.1% | 7.7% | **3.13×** | [運動會（1915）](kogakko_shokashu_1915/3_05_undokai/index.md)、[皇太子殿下奉迎の歌（1923）](togu_gyokei_1923/01_kotaishi_denka_hogei_no_uta/index.md)、[宜蘭公學校校歌（1925）](koka/11_giran_kogakko_koka/index.md) |

### 赤尾寅吉（唯一曲目 19 首，弱起拍 7 首／37%）

| 排名 | 招牌骨架 | 出現曲數 | 作者佔比 | 全庫佔比 | 倍率 | 代表曲目 |
| :-: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | `1 6_ 1 3` | 4 | 21.1% | 1.2% | **18.07×** | [蕃山の唄（1930）](taiwan_no_uta_1930/01_banzan_no_uta/index.md)、[農村の歌（1935）](kyoyusho_shoka_1935/5_08_noson_no_uta/index.md)、[エンヤラヤ節（1935）](kyoyusho_shoka_1935/7_20_enyaraya_bushi/index.md) |
| 2 | `2 3 5 1^` | 4 | 21.1% | 1.4% | **14.78×** | [蕃山の唄（1930）](taiwan_no_uta_1930/01_banzan_no_uta/index.md)、[臺車のをぢさん（1935）](kyoyusho_shoka_1935/3_25_daisha_no_ojisan/index.md)、[農村の歌（1935）](kyoyusho_shoka_1935/5_08_noson_no_uta/index.md) |
| 3 | `3 5 1^ 6` | 7 | 36.8% | 3.1% | **11.86×** | [皇太子殿下奉迎の歌（附屬小學校）（1923）](togu_gyokei_1923/04_fuzoku_shogakko_hogei_no_uta/index.md)、[松山公學校校歌（1925）](koka/14_matsuyama_kogakko_koka/index.md)、[蕃山の唄（1930）](taiwan_no_uta_1930/01_banzan_no_uta/index.md) |
| 4 | `3 5 3 5` | 9 | 47.4% | 7.4% | **6.42×** | [皇太子殿下奉迎の歌（附屬小學校）（1923）](togu_gyokei_1923/04_fuzoku_shogakko_hogei_no_uta/index.md)、[松山公學校校歌（1925）](koka/14_matsuyama_kogakko_koka/index.md)、[龍山公學校校歌（1925）](koka/20_ryuzan_kogakko_koka/index.md) |
| 5 | `6_ 1 6_ 1` | 4 | 21.1% | 3.3% | **6.38×** | [蕃山の唄（1930）](taiwan_no_uta_1930/01_banzan_no_uta/index.md)、[臺車のをぢさん（1935）](kyoyusho_shoka_1935/3_25_daisha_no_ojisan/index.md)、[農村の歌（1935）](kyoyusho_shoka_1935/5_08_noson_no_uta/index.md) |
| 6 | `1 6_ 1 6_` | 6 | 31.6% | 6.1% | **5.14×** | [皇太子殿下奉迎の歌（附屬小學校）（1923）](togu_gyokei_1923/04_fuzoku_shogakko_hogei_no_uta/index.md)、[淡水公學校校歌（1925）](koka/04_tansui_kogakko_koka/index.md)、[松山公學校校歌（1925）](koka/14_matsuyama_kogakko_koka/index.md) |

### 梁田貞（唯一曲目 67 首，弱起拍 6 首／9%）

| 排名 | 招牌骨架 | 出現曲數 | 作者佔比 | 全庫佔比 | 倍率 | 代表曲目 |
| :-: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | `5 3 1 5` | 8 | 11.9% | 1.7% | **7.10×** | [蟻（1918）](taisho_yonen_shoka/gappon_987580/10_05_ari/index.md)、[進軍（1918）](taisho_yonen_shoka/gappon_987580/10_09_shingun/index.md)、[噴水（1918）](taisho_yonen_shoka/gappon_987580/2_01_funsui/index.md) |
| 2 | `3 1 5 3` | 9 | 13.4% | 2.3% | **5.76×** | [蟻（1918）](taisho_yonen_shoka/gappon_987580/10_05_ari/index.md)、[進軍（1918）](taisho_yonen_shoka/gappon_987580/10_09_shingun/index.md)、[噴水（1918）](taisho_yonen_shoka/gappon_987580/2_01_funsui/index.md) |
| 3 | `3 5 3 6` | 7 | 10.4% | 2.1% | **4.89×** | [蝶と春風（1918）](taisho_yonen_shoka/gappon_987580/1_04_cho_to_harukaze/index.md)、[私の先生（1918）](taisho_yonen_shoka/gappon_987580/1_05_watashi_no_sensei/index.md)、[お舟（1918）](taisho_yonen_shoka/gappon_987580/2_09_ofune/index.md) |
| 4 | `6 1^ 5 3` | 9 | 13.4% | 3.6% | **3.77×** | [お人形（1918）](taisho_yonen_shoka/gappon_987580/1_08_oningyo/index.md)、[かくれんぼ（1918）](taisho_yonen_shoka/gappon_987580/1_10_kakurenbo/index.md)、[雙六遊び（1918）](taisho_yonen_shoka/gappon_987580/4_02_sugoroku_asobi/index.md) |
| 5 | `1 2 1 5_` | 4 | 6.0% | 1.6% | **3.69×** | [林檎（1918）](taisho_yonen_shoka/gappon_987580/3_06_ringo/index.md)、[お日様（1918）](taisho_yonen_shoka/gappon_987580/8_03_ohisama/index.md)、[雲雀（1918）](taisho_yonen_shoka/gappon_987580/9_03_kumogari/index.md) |
| 6 | `1 5 3 2` | 4 | 6.0% | 1.8% | **3.29×** | [噴水（1918）](taisho_yonen_shoka/gappon_987580/2_01_funsui/index.md)、[お砂場遊び（1918）](taisho_yonen_shoka/gappon_987580/7_02_osunaba_asobi/index.md)、[蜜蜂（1918）](taisho_yonen_shoka/gappon_987580/9_06_mitsubachi/index.md) |

### 小松耕輔（唯一曲目 58 首，弱起拍 1 首／2%）

| 排名 | 招牌骨架 | 出現曲數 | 作者佔比 | 全庫佔比 | 倍率 | 代表曲目 |
| :-: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | `5 3 1 6` | 4 | 6.9% | 1.2% | **5.61×** | [一月一日（1918）](taisho_yonen_shoka/gappon_987580/4_01_ichigatsu_tsuitachi/index.md)、[活動寫眞（1918）](taisho_yonen_shoka/gappon_987580/4_08_katsudo_shashin/index.md)、[お玉じやくし（1918）](taisho_yonen_shoka/gappon_987580/5_09_otama/index.md) |
| 2 | `2 1 5 3` | 5 | 8.6% | 1.6% | **5.33×** | [天長節（1918）](taisho_yonen_shoka/gappon_987580/3_04_tenchosetsu/index.md)、[一月一日（1918）](taisho_yonen_shoka/gappon_987580/4_01_ichigatsu_tsuitachi/index.md)、[犬と猫（1918）](taisho_yonen_shoka/gappon_987580/4_10_inu_to_neko/index.md) |
| 3 | `1 5 3 1` | 5 | 8.6% | 1.7% | **4.93×** | [一月一日（1918）](taisho_yonen_shoka/gappon_987580/4_01_ichigatsu_tsuitachi/index.md)、[犬と猫（1918）](taisho_yonen_shoka/gappon_987580/4_10_inu_to_neko/index.md)、[お玉じやくし（1918）](taisho_yonen_shoka/gappon_987580/5_09_otama/index.md) |
| 4 | `1 5 6 5` | 6 | 10.3% | 2.5% | **4.10×** | [記念日（1918）](taisho_yonen_shoka/gappon_987580/10_02_kinenbi/index.md)、[さくら（1918）](taisho_yonen_shoka/gappon_987580/1_02_sakura/index.md)、[天長節（1918）](taisho_yonen_shoka/gappon_987580/3_04_tenchosetsu/index.md) |
| 5 | `6 5 1^ 6` | 11 | 19.0% | 5.7% | **3.33×** | [お馬（1918）](taisho_yonen_shoka/gappon_987580/1_09_ouma/index.md)、[かへる（1918）](taisho_yonen_shoka/gappon_987580/2_06_kaeru/index.md)、[梅に鶯（1918）](taisho_yonen_shoka/gappon_987580/4_03_ume_ni_uguisu/index.md) |
| 6 | `3 2 1 5` | 10 | 17.2% | 5.6% | **3.06×** | [記念日（1918）](taisho_yonen_shoka/gappon_987580/10_02_kinenbi/index.md)、[天長節（1918）](taisho_yonen_shoka/gappon_987580/3_04_tenchosetsu/index.md)、[一月一日（1918）](taisho_yonen_shoka/gappon_987580/4_01_ichigatsu_tsuitachi/index.md) |

### 田村虎藏（唯一曲目 30 首，弱起拍 4 首／13%）

| 排名 | 招牌骨架 | 出現曲數 | 作者佔比 | 全庫佔比 | 倍率 | 代表曲目 |
| :-: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | `2 1 2 5` | 4 | 13.3% | 3.5% | **3.81×** | [ヲノノタウフウ（小野道風）（1930）](shintei_jido_shoka/grade_2_2020.006.0847.0002/4_06_ono_no_tofu/index.md)、[森の樂隊（1930）](shintei_jido_shoka/grade_3_2020.006.0847.0003/1_01_mori_no_gakutai/index.md)、[富士登山（1930）](shintei_jido_shoka/grade_4_2020.006.0847.0004/3_07_fuji_tozan/index.md) |
| 2 | `1 5_ 1 2` | 4 | 13.3% | 4.1% | **3.22×** | [織田信長（1910）](kyoka_togo_chugaku_shoka/kan_2_855555/02_oda_nobunaga/index.md)、[キンタラウ（金太郎）（1930）](shintei_jido_shoka/grade_1_2020.006.0847.0001/4_04_kintaro/index.md)、[夏の歌（1930）](shintei_jido_shoka/grade_3_2020.006.0847.0003/1_10_natsu_no_uta/index.md) |
| 3 | `1 2 1 2` | 10 | 33.3% | 11.5% | **2.91×** | [織田信長（1910）](kyoka_togo_chugaku_shoka/kan_2_855555/02_oda_nobunaga/index.md)、[ぽちとたま（1923）](shoka_kyozai_shu_1923/grade_1_2/43_pochi_to_tama/index.md)、[一寸法師（1923）](shoka_kyozai_shu_1923/grade_1_2/48_issunboshi/index.md) |
| 4 | `5_ 1 2 1` | 5 | 16.7% | 6.1% | **2.71×** | [漁火（1910）](kyoka_togo_chugaku_shoka/kan_1_855554/06_isaribi/index.md)、[織田信長（1910）](kyoka_togo_chugaku_shoka/kan_2_855555/02_oda_nobunaga/index.md)、[一寸法師（1923）](shoka_kyozai_shu_1923/grade_1_2/48_issunboshi/index.md) |
| 5 | `3 1 2 1` | 5 | 16.7% | 6.2% | **2.68×** | [きんしくんしやう（1927）](hyojun_shoka_gakushucho/grade_3/05_kinshi_kunsho/index.md)、[シタキリスズメ（剪舌麻雀）（1930）](shintei_jido_shoka/grade_1_2020.006.0847.0001/2_09_shitakiri_suzume/index.md)、[がん（雁）（1930）](shintei_jido_shoka/grade_2_2020.006.0847.0002/4_13_gan/index.md) |
| 6 | `1 6_ 1 5_` | 4 | 13.3% | 5.0% | **2.64×** | [サクラ（櫻花）（1930）](shintei_jido_shoka/grade_2_2020.006.0847.0002/1_01_sakura/index.md)、[夏の歌（1930）](shintei_jido_shoka/grade_3_2020.006.0847.0003/1_10_natsu_no_uta/index.md)、[軍人（1930）](shintei_jido_shoka/grade_4_2020.006.0847.0004/4_14_gunjin/index.md) |

### 中山晉平（唯一曲目 20 首，弱起拍 3 首／15%）

| 排名 | 招牌骨架 | 出現曲數 | 作者佔比 | 全庫佔比 | 倍率 | 代表曲目 |
| :-: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | `3 1 6_ 1` | 5 | 25.0% | 3.0% | **8.40×** | [渡りやんせ（1925）](shokacho/vol_01/p139_watariyanse/index.md)、[ほたる（1935）](kyoyusho_shoka_1935/1_09_hotaru/index.md)、[新興日本少女の歌（1935）](kyoyusho_shoka_1935/7_05_shinko_nihon_shojo_no_uta/index.md) |
| 2 | `5_ 6_ 2 1` | 4 | 20.0% | 2.5% | **8.13×** | [青年團御大禮奉祝歌（1925）](shokacho/vol_01/p186_seinendan_gotairei_hoshukuka/index.md)、[鉾ををさめて（1935）](kyoyusho_shoka_1935/6_18_hoko_wo_osamete/index.md)、[鉾ををさめて（1939）](seinen_shokashu_1939/66_hoko_o_osamete/index.md) |
| 3 | `3 5 6 1^` | 9 | 45.0% | 7.8% | **5.79×** | [圓い小山（顔あそび）（1925）](shokacho/vol_01/p142_marui_koyama/index.md)、[月夜の畑（月夜的田野）（1925）](shokacho/vol_08/p007_tsukiyo_no_hatake/index.md)、[雀をどり（1935）](kyoyusho_shoka_1935/2_20_suzume_odori/index.md) |
| 4 | `5 6 1^ 5` | 5 | 25.0% | 4.3% | **5.76×** | [圓い小山（顔あそび）（1925）](shokacho/vol_01/p142_marui_koyama/index.md)、[月夜の畑（月夜的田野）（1925）](shokacho/vol_08/p007_tsukiyo_no_hatake/index.md)、[日の丸の歌（1935）](kyoyusho_shoka_1935/5_14_hinomaru_no_uta/index.md) |
| 5 | `1 2 5 3` | 5 | 25.0% | 4.5% | **5.60×** | [機織（手毬唄）（1925）](shokacho/vol_01/p143_hataori/index.md)、[ほたる（1935）](kyoyusho_shoka_1935/1_09_hotaru/index.md)、[さよなら さよなら（1935）](kyoyusho_shoka_1935/2_05_sayonara_sayonara/index.md) |
| 6 | `6_ 1 2 1` | 7 | 35.0% | 6.3% | **5.52×** | [機織（手毬唄）（1925）](shokacho/vol_01/p143_hataori/index.md)、[青年團御大禮奉祝歌（1925）](shokacho/vol_01/p186_seinendan_gotairei_hoshukuka/index.md)、[南京玉（琉璃珠／南京玉）（1925）](shokacho/vol_07/p238_nankin_dama/index.md) |

### 本居長世（唯一曲目 12 首，弱起拍 0 首／0%）

| 排名 | 招牌骨架 | 出現曲數 | 作者佔比 | 全庫佔比 | 倍率 | 代表曲目 |
| :-: | :--- | ---: | ---: | ---: | ---: | :--- |
| 1 | `1 2 3 4` | 4 | 33.3% | 17.0% | **1.96×** | [秘密の歌（1923）](shoka_kyozai_shu_1923/grade_5_6/44_himitsu_no_uta/index.md)、[ツキトガン (月與雁)（1925）](shokacho/vol_10/p192a_tsuki_to_gan/index.md)、[流れ星（1930）](shintei_jido_shoka/grade_4_2020.006.0847.0004/4_11_nagareboshi/index.md) |
| 2 | `6 5 3 5` | 4 | 33.3% | 19.2% | **1.74×** | [秘密の歌（1923）](shoka_kyozai_shu_1923/grade_5_6/44_himitsu_no_uta/index.md)、[お山の大將（1925）](shokacho/vol_02/p092_oyama_no_taisho/index.md)、[ねむり人形（1930）](shintei_jido_shoka/grade_3_2020.006.0847.0003/4_04_nemuri_ningyo/index.md) |
| 3 | `3 5 6 5` | 4 | 33.3% | 24.9% | **1.34×** | [秘密の歌（1923）](shoka_kyozai_shu_1923/grade_5_6/44_himitsu_no_uta/index.md)、[お山の大將（1925）](shokacho/vol_02/p092_oyama_no_taisho/index.md)、[ねむり人形（1930）](shintei_jido_shoka/grade_3_2020.006.0847.0003/4_04_nemuri_ningyo/index.md) |
| 4 | `3 2 1 2` | 6 | 50.0% | 41.1% | **1.22×** | [お人形やく家（1923）](shoka_kyozai_shu_1923/grade_3_4/15_oningyo_yaku_ie/index.md)、[秘密の歌（1923）](shoka_kyozai_shu_1923/grade_5_6/44_himitsu_no_uta/index.md)、[ツキトガン (月與雁)（1925）](shokacho/vol_10/p192a_tsuki_to_gan/index.md) |
| 5 | `5 6 5 3` | 4 | 33.3% | 33.4% | **1.00×** | [お山の大將（1925）](shokacho/vol_02/p092_oyama_no_taisho/index.md)、[ウ・マ (馬)（1925）](shokacho/vol_10/p194a_uma/index.md)、[ねむり人形（1930）](shintei_jido_shoka/grade_3_2020.006.0847.0003/4_04_nemuri_ningyo/index.md) |

---

> 本頁由 `scripts/analyze_melodic_motifs.py` 自動統計生成。若要查詢單一曲目或依歌名／歌詞檢索，請見[智慧曲目檢索](search/index.html)或[歌謠星圖](starmap/index.html)。
