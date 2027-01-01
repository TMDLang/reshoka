---
title: "全站臺灣主題歌曲專題（1910–1944）"
description: "Re:shoka 全站臺灣主題歌曲總整理：涵蓋 39 套書目、276 首不重複臺灣主題曲目（共 338 篇次），依山川地誌、歷史儀式、臺灣風物、原住民族音樂、戰時島民歌謠與臺灣校歌七大主題分類索引。"
---

# 全站臺灣主題歌曲專題（1910–1944）

> 本專題由 `scripts/generate_taiwan_themed_songs.py` 依據全站 `.tmd` 曲目、歌詞關鍵意象與跨書目去重資料自動彙整。全站共收錄 **276 首**不重複臺灣主題歌曲（跨書目累計 **338 篇次**），橫跨 **39 套**日治時期臺灣與日本書目（1910–1944）。

## 一覽統計

| 主題分類 | 不重複曲目 | 跨書目總篇次 | 說明 |
| :--- | ---: | ---: | :--- |
| [山川地誌與臺灣讚歌](#landscape) | **35** | 49 | 詠唱臺灣山海風光、新高山、阿里山神木、淡水河、州歌市民歌與環島地誌。 |
| [歷史記憶、神社與殖民儀式](#history) | **26** | 49 | 涵蓋鄭成功、六氏先生、芝山巖、臺灣神社、始政紀念日、皇室奉迎歌、警察歌與青年歌。 |
| [臺灣風物、動植物與日常交通](#local_life) | **69** | 91 | 以水牛、八哥（カアレン）、白頭翁（ペタコ）、榕樹、九重葛、鳳梨、臺車、戎克船與臺灣校園日常為核心。 |
| [原住民族音樂採集與相關歌謠](#indigenous) | **59** | 59 | 田邊尚雄《蕃人ノ音樂》、臺灣總督府《台灣蕃族の歌》採譜及〈サヨンの鐘〉等。 |
| [戰時臺灣動員與島民歌謠（1935–1944）](#wartime) | **20** | 23 | 1930 年代後期至戰時皇民化時期的島民歌謠、防衛歌、總動員歌與國語普及歌。 |
| [校園記憶：臺灣各校校歌與臺北高等學校歌曲集](#campus) | **65** | 65 | 收錄全臺公學校、中學校、師範學校校歌，以及臺北高等學校校歌・寮歌・部歌。 |
| [附錄：日本內地官定教材中的「臺灣」](#mainland_view) | **2** | 2 | 文部省《尋常小學唱歌》中自帝國視角提及臺灣與澎湖的曲目。 |
| **合計** | **276** | **338** | 涵蓋 39 套書目 |

```mermaid
xychart-beta
    title "全站臺灣主題歌曲分類分布（不重複曲目數）"
    x-axis ["山川地誌", "歷史儀式", "臺灣風物", "原住民音樂", "戰時歌謠", "臺灣校歌", "內地教材"]
    y-axis "曲目數" 0 --> 79
    bar [35, 26, 69, 59, 20, 65, 2]
```

## 跨書目長青臺灣名曲（收錄於 2 套以上書目）

共有 **31 首**臺灣主題歌曲跨越不同書目與年代持續傳唱，最能看見日治時期臺灣在地教材如何從 1915《公學校唱歌集》、1923《新編唱歌教材集》、1929《臺灣の歌》、1930《新定兒童唱歌》一路承襲至 1934–1943《公學校唱歌》《教育所用》《うたのほん》：

| 曲名 | 跨書目數 | 時代跨度 | 詞曲／出處 | 收錄書目軌跡 |
| :--- | ---: | :--- | :--- | :--- |
| **始政紀念日** | 7 | 1915–1935 | 曲：宮島慎三郎 | [公學校唱歌集(1915)](kogakko_shokashu_1915/5_01_shisei_kinenbi/index.md) → [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_3_4/27_shisei_kinenbi/index.md) → [楊金土唱歌帖](shokacho/vol_01/p125_shisei_kinenbi/index.md) → [標準唱歌學習帖(1927)](hyojun_shoka_gakushucho/grade_1/14_shisei_kinenbi/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_1_2020.006.0847.0001/0_07_shisei_kinenbi/index.md) → [shotoka_ongaku](shotoka_ongaku/v1/0_04_shisei_kinenbi/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/0_09_shisei_kinenbi/index.md) |
| **六氏先生** | 5 | 1915–1938 | 曲：宮島慎三郎 | [公學校唱歌集(1915)](kogakko_shokashu_1915/4_02_rokushi_sensei/index.md) → [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_3_4/32_rokushi_sensei/index.md) → [標準唱歌學習帖(1927)](hyojun_shoka_gakushucho/grade_4/08_rokushi_sensei/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_5_2020.006.0847.0005/3_03_rokushi_sensei/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/grade_5/18_rokushi_sensei/index.md) |
| **にぎみたま** | 4 | 1915–1939 | 曲：芝葛鎮 | [公學校唱歌集(1915)](kogakko_shokashu_1915/5_06_nigimitama/index.md) → [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/koto_1_2/16_nigimitama/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_6_2020.006.0847.0006/2_07_nigimitama/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/grade_6/11_nigimitama/index.md) |
| **鄭成功** | 4 | 1923–1938 | 詞：臺灣總督府《公學校唱歌集》（大正四年三月，索書號 0725 26） ／ 曲：臺灣總督府《公學校唱歌集》（大正四… | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_5_6/09_teiseiko/index.md) → [楊金土唱歌帖](shokacho/vol_10/p217_teiseiko/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_5_2020.006.0847.0005/4_06_teiseiko/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/grade_5/10_teiseiko/index.md) |
| **お祭日** | 4 | 1929–1936 | 作詞：田村富士雄 ／ 作曲：陳華堤 | [臺灣の歌(1929)](taiwan_no_uta/2_omatsuribi/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_3_2020.006.0847.0003/2_04_omatsuribi/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/3_20_omatsuribi/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/grade_3/8_omatsuribi/index.md) |
| **水牛** | 4 | 1929–1936 | 作詞：御船武 ／ 作曲：郭明峯 | [臺灣の歌(1929)](taiwan_no_uta/3_suigyu/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_2_2020.006.0847.0002/2_08_suigyu/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/2_11_suigyu/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/grade_2/6_suigyu/index.md) |
| **臺灣の風景** | 3 | 1915–1930 | 曲：宮島慎三郎（臺灣總督府國語學校助教授） | [公學校唱歌集(1915)](kogakko_shokashu_1915/6_07_taiwan_no_fukei/index.md) → [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_5_6/34_taiwan_no_fukei/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_6_2020.006.0847.0006/4_07_taiwan_no_fukei/index.md) |
| **臺灣の歌** | 3 | 1929–1942 | 作詞：内田隆 ／ 作曲：信時潔 | [臺灣の歌(1929)](taiwan_no_uta/1_taiwan_no_uta/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/koto_boys_2020.006.0848/1_2_09_taiwan_no_uta/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/koto_2/25_taiwan_no_uta/index.md) |
| **南洋の歌** | 3 | 1923–1930 | — | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_5_6/43_nanyo_no_uta/index.md) → [楊金土唱歌帖](shokacho/vol_10/p207_nanyo_no_uta/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_6_2020.006.0847.0006/4_03_nanyo_no_uta/index.md) |
| **これぞ臺灣** | 3 | 1929–1935 | 作詞：川島傳 ／ 作曲：中山常雄 | [臺灣の歌(1929)](taiwan_no_uta/4_korezo_taiwan/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_4_2020.006.0847.0004/2_11_korezo_taiwan/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/5_15_korezo_taiwan/index.md) |
| **常夏の島** | 3 | 1929–1935 | 作詞：萱島保之 ／ 作曲：柚木厚司 | [臺灣の歌(1929)](taiwan_no_uta/5_tokonatsu_no_shima/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_3_2020.006.0847.0003/3_07_tokonatsu_no_shima/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_12_tokonatsu_no_shima/index.md) |
| **臺灣行進歌** | 3 | 1929–1935 | 作詞：山口充一 ／ 作曲：池田玉子 | [臺灣の歌(1929)](taiwan_no_uta/6_taiwan_koshinka/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_3_2020.006.0847.0003/2_07_taiwan_koshinka/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_14_taiwan_koshinka/index.md) |
| **だいしゃ** | 3 | 1930–1936 | 山本奈良男 作詞（懸賞募集入選原題〈臺車〉） | [shotoka_ongaku](shotoka_ongaku/v1/02_daisha/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/4_03_daisha/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/grade_3/2_daisha/index.md) |
| **螢の光** | 2 | 1925–1935 | 詞：稲垣千穎 ／ 曲：蘇格蘭民謠（Auld Lang Syne） | [楊金土唱歌帖](shokacho/vol_03/p042_hotaru_no_hikari/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/0_11_hotaru_no_hikari/index.md) |
| **カアレン（加令／八哥）** | 2 | 1934–1943 | 江尚文 作詞（新竹女子公學校・懸賞募集入選） | [公學校唱歌(1934–42)](kogakko_shoka/grade_1/11_karen/index.md) → [うたのほん下卷(1943)](utanohon/ge_2006.006.0878/9_kaaren/index.md) |
| **花** | 2 | 1915–1923 | 詞：文部省（臺灣總督府改作） ／ 曲：文部省 | [公學校唱歌集(1915)](kogakko_shokashu_1915/2_02_hana/index.md) → [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_1_2/33_hana/index.md) |
| **新高山** | 2 | 1930–1938 | — | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_5_2020.006.0847.0005/2_06_niitakayama/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/grade_5/14_niitakayama/index.md) |
| **カーレンさん** | 2 | 1923–1930 | — | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_1_2/20_karensan/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_1_2020.006.0847.0001/3_03_karensan/index.md) |
| **水牛** | 2 | 1923–1930 | — | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_3_4/44_suigyu/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/grade_1_2020.006.0847.0001/3_05_suigyu/index.md) |
| **淡水河** | 2 | 1923–1930 | — | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/koto_1_2/39_tansuigawa/index.md) → [新定兒童唱歌(1930)](shintei_jido_shoka/koto_girls_2020.006.0849/2_2_09_tansuigawa/index.md) |
| **島の唄** | 2 | 1929–1935 | 作詞：佐野文吾 ／ 作曲：中美春治 | [臺灣の歌(1929)](taiwan_no_uta/10_shima_no_uta/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/7_22_shima_no_uta/index.md) |
| **長いお休** | 2 | 1930–1936 | — | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_3_2020.006.0847.0003/1_09_nagai_oyasumi/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/grade_3/5_nagaioyasumi/index.md) |
| **牛車** | 2 | 1930–1936 | 岡田與志松 作詞（昭和八年懸賞募集入選） | [shotoka_ongaku](shotoka_ongaku/v1/10_gyusha/index.md) → [公學校唱歌(1934–42)](kogakko_shoka/grade_3/4_gyusha/index.md) |
| **いかだかづら** | 2 | 1930–1935 | — | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_4_2020.006.0847.0004/3_03_ikadakazura/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/4_22_ikadakazura/index.md) |
| **林投節** | 2 | 1935–1939 | 作詞：北原白秋 ／ 作曲：藤井清水 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/5_20_rinto_bushi/index.md) → [青年唱歌集(1939)](seinen_shokashu_1939/89_rinto_bushi/index.md) |
| **守れ臺灣** | 2 | 1935–1939 | 詞：小島富太郎 ／ 曲：古關裕而 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_09_mamore_taiwan/index.md) → [青年唱歌集(1939)](seinen_shokashu_1939/43_mamore_taiwan/index.md) |
| **キヤンプの唄** | 2 | 1935–1939 | 詞：石川眞澄 ／ 曲：岩田泉 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_17_kyanpu_no_uta/index.md) → [青年唱歌集(1939)](seinen_shokashu_1939/77_kyanpu_no_uta/index.md) |
| **新高山** | 2 | 1923–1925 | 詞：藤村作（自他冊反查） ／ 曲：ツウィッシッヒ（Alberich Zwyssig，自他冊反查） | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/koto_1_2/17_niitakayama/index.md) → [楊金土唱歌帖](shokacho/vol_10/p202_niitakayama/index.md) |
| **コスズメ（小麻雀）** | 2 | 1934–1935 | 杉内一喜 作詞（懸賞募集入選原題〈子すずめ〉） | [公學校唱歌(1934–42)](kogakko_shoka/grade_1/13_kosuzume/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/2_23_kosuzume/index.md) |
| **メジロ ノ コ（綠繡眼之子）** | 2 | 1934–1935 | 岡田與志松 作詞（懸賞募集入選原題〈木蔭の子目白〉） | [公學校唱歌(1934–42)](kogakko_shoka/grade_1/3_mejiro_no_ko/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/1_27_mejiro_no_ko/index.md) |
| **ジヤンケン（猜拳）** | 2 | 1934–1935 | 竹田英親 作詞（懸賞募集入選原題〈じやんけんぽん〉） | [公學校唱歌(1934–42)](kogakko_shoka/grade_1/9_janken/index.md) → [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/2_07_janken/index.md) |

## 一、山川地誌與臺灣讚歌（35 首） {#landscape}

詠唱臺灣山海風光、新高山、阿里山神木、淡水河、州歌市民歌與環島地誌。

| 曲名 | 初見年代 | 臺灣意象／關鍵詞 | 詞曲／出處 | 收錄書目 |
| :--- | :---: | :--- | :--- | :--- |
| **臺灣周遊唱歌（簡單版・第一～四節）** | 1910 | 專集收錄 | 作詞：宇井英 ／ 作曲：高橋二三四 | [臺灣周遊唱歌](taiwan_shuyu_shoka/1_taiwan_shuyu_shoka/index.md) |
| **臺灣の風景** | 1915 | たかさご、にひたか、臺灣 | 曲：宮島慎三郎（臺灣總督府國語學校助教授） | [公學校唱歌集(1915)](kogakko_shokashu_1915/6_07_taiwan_no_fukei/index.md)、[新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_5_6/34_taiwan_no_fukei/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_6_2020.006.0847.0006/4_07_taiwan_no_fukei/index.md) |
| **臺北市民歌** | 1920 | 專集收錄 | 作詞：山田勇 ／ 作曲：一條愼三郎 | [臺北市民歌](taipei_shiminka/01_taipei_shiminka/index.md) |
| **我等の臺北（民謠）** | 1920 | 專集收錄 | 作詞：北川綾風 ／ 作曲：一條愼三郎 | [臺北市民歌](taipei_shiminka/02_warera_no_taihoku/index.md) |
| **南洋の歌** | 1923 | たいわん、タイワン、臺灣 | — | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_5_6/43_nanyo_no_uta/index.md)、[楊金土唱歌帖](shokacho/vol_10/p207_nanyo_no_uta/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_6_2020.006.0847.0006/4_03_nanyo_no_uta/index.md) |
| **新高山** | 1923 | にひたか、新高山 | 詞：藤村作（自他冊反查） ／ 曲：ツウィッシッヒ（Alberich Zwyssig，自他冊反查） | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/koto_1_2/17_niitakayama/index.md)、[楊金土唱歌帖](shokacho/vol_10/p202_niitakayama/index.md) |
| **淡水河** | 1923 | 淡水 | — | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/koto_1_2/39_tansuigawa/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/koto_girls_2020.006.0849/2_2_09_tansuigawa/index.md) |
| **新高山** | 1927 | にひたか、新高山 | 作歌：藤村作 ／ 作曲：ツウィッシッヒ（Alberich Zwyssig） | [標準唱歌學習帖(1927)](hyojun_shoka_gakushucho/grade_6/10_niitakayama/index.md) |
| **島の唄** | 1929 | にひたか、大屯、新高山、次高山 | 作詞：佐野文吾 ／ 作曲：中美春治 | [臺灣の歌(1929)](taiwan_no_uta/10_shima_no_uta/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/7_22_shima_no_uta/index.md) |
| **蕃山の唄** | 1929 | 專集收錄 | 作詞：山口次郎 ／ 作曲：小林柳美 | [臺灣の歌(1929)](taiwan_no_uta/12_banzan_no_uta/index.md) |
| **臺灣の歌** | 1929 | たかさご、にひたか、常夏、臺灣 | 作詞：内田隆 ／ 作曲：信時潔 | [臺灣の歌(1929)](taiwan_no_uta/1_taiwan_no_uta/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/koto_boys_2020.006.0848/1_2_09_taiwan_no_uta/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/koto_2/25_taiwan_no_uta/index.md) |
| **これぞ臺灣** | 1929 | たいわん、にひたか、タイワン、臺灣 | 作詞：川島傳 ／ 作曲：中山常雄 | [臺灣の歌(1929)](taiwan_no_uta/4_korezo_taiwan/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_4_2020.006.0847.0004/2_11_korezo_taiwan/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/5_15_korezo_taiwan/index.md) |
| **常夏の島** | 1929 | にひたか、常夏、鵞鑾鼻 | 作詞：萱島保之 ／ 作曲：柚木厚司 | [臺灣の歌(1929)](taiwan_no_uta/5_tokonatsu_no_shima/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_3_2020.006.0847.0003/3_07_tokonatsu_no_shima/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_12_tokonatsu_no_shima/index.md) |
| **南の島** | 1929 | 專集收錄 | 作詞：上村一仁 ／ 作曲：中山常雄 | [臺灣の歌(1929)](taiwan_no_uta/7_minami_no_shima/index.md) |
| **新高山** | 1930 | タカサゴ、ニヒタカ、新高山、高砂 | — | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_5_2020.006.0847.0005/2_06_niitakayama/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/grade_5/14_niitakayama/index.md) |
| **蕃山の唄** | 1930 | 專集收錄 | 作歌：山口次郎 ／ 作曲：赤尾寅吉 | [臺灣の歌 審査員作曲(1930)](taiwan_no_uta_1930/01_banzan_no_uta/index.md) |
| **南の島** | 1930 | 專集收錄 | 作歌：上村一仁 ／ 作曲：一條愼三郎（花蓮港紅座社蕃謠改編） | [臺灣の歌 審査員作曲(1930)](taiwan_no_uta_1930/02_minami_no_shima/index.md) |
| **蓬萊小唄** | 1930 | 專集收錄 | 作歌：小松忠文 ／ 作曲：赤尾寅吉 | [臺灣の歌 審査員作曲(1930)](taiwan_no_uta_1930/03_horai_kouta/index.md) |
| **キヤンプの唄** | 1935 | にひたか、ジヤンク、新高山、霧社 | 詞：石川眞澄 ／ 曲：岩田泉 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_17_kyanpu_no_uta/index.md)、[青年唱歌集(1939)](seinen_shokashu_1939/77_kyanpu_no_uta/index.md) |
| **清く明るき** | 1935 | 南の島 | 詞：萱島保之 ／ 曲：高梨寛之助 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/8_06_kiyoku_akaruki/index.md) |
| **臺東小唄** | 1938 | 專集收錄 | 詞：未署（《臺灣鐵道》第 309 號，昭和 13 年 3 月 7 日，頁 43–44，西川榮一〈歌謠調臺灣行腳〉）… | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/01_taito_kouta/index.md) |
| **新港小唄** | 1938 | 專集收錄 | 詞：未署（《臺灣鐵道》第 309 號，昭和 13 年 3 月 7 日，頁 44，西川榮一〈歌謠調臺灣行腳〉）… | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/02_shinko_kouta/index.md) |
| **秀姑巒溪の歌** | 1938 | 專集收錄 | 作詞：岡本新市 ／ 作曲：岡本新市 | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/03_shukorankei_no_uta/index.md) |
| **花蓮港音頭** | 1938 | 專集收錄 | 作曲：岡本新市 | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/04_karenko_ondo/index.md) |
| **花蓮港小唄** | 1938 | 專集收錄 | 作曲：岡本新市 | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/05_karenko_kouta/index.md) |
| **花蓮港名所づくし** | 1938 | 專集收錄 | 作詞：岡本新市 ／ 作曲：岡本新市 | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/06_karenko_meisho_zukushi/index.md) |
| **タロコ探勝の歌** | 1938 | 專集收錄 | 作詞：岡本新市 ／ 作曲：岡本新市 | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/07_taroko_tansho_no_uta/index.md) |
| **三十一里の旅（東海バスの歌）** | 1938 | 專集收錄 | 作詞：瀨野尾翠 ／ 作曲：岡本新市 | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/08_sanjuichiri_no_tabi/index.md) |
| **双溪小唄** | 1938 | 專集收錄 | 作詞：小野正雄 ／ 作曲：赤尾寅吉 | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/09_sokei_kouta/index.md) |
| **瑞芳小唄** | 1938 | 專集收錄 | 作詞：國家慶吉 ／ 作曲：S・O生 | [歌謠調臺灣行腳(1938)](kayocho_taiwan_angya/10_zuiho_kouta/index.md) |
| **神木** | 1938 | 臺灣勝景（阿里山神木） | — | [公學校唱歌(1934–42)](kogakko_shoka/grade_5/4_shinboku/index.md) |
| **臺中州歌** | 1939 | ニヒタカ、臺中 | 詞：臺中州選歌 ／ 曲：東京音樂學校作曲 | [青年唱歌集(1939)](seinen_shokashu_1939/04_taichu_shuka/index.md) |
| **彌生の空に** | 1939 | にひたか | 作詞：山口扶美 | [青年唱歌集(1939)](seinen_shokashu_1939/81_yayoi_no_sora_ni/index.md) |
| **萬綠の島** | 1939 | たいわん、タイワン、臺灣 | 作詞：渡部三星 | [青年唱歌集(1939)](seinen_shokashu_1939/82_banryoku_no_shima/index.md) |
| **高嶺の月** | 1941 | 臺灣勝景（臺灣高山月夜） | — | [公學校唱歌(1934–42)](kogakko_shoka/koto_1/10_takane_no_tsuki/index.md) |

## 二、歷史記憶、神社與殖民儀式（26 首） {#history}

涵蓋鄭成功、六氏先生、芝山巖、臺灣神社、始政紀念日、皇室奉迎歌、警察歌與青年歌。

| 曲名 | 初見年代 | 臺灣意象／關鍵詞 | 詞曲／出處 | 收錄書目 |
| :--- | :---: | :--- | :--- | :--- |
| **六氏先生** | 1915 | 六氏先生 | 曲：宮島慎三郎 | [公學校唱歌集(1915)](kogakko_shokashu_1915/4_02_rokushi_sensei/index.md)、[新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_3_4/32_rokushi_sensei/index.md)、[標準唱歌學習帖(1927)](hyojun_shoka_gakushucho/grade_4/08_rokushi_sensei/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_5_2020.006.0847.0005/3_03_rokushi_sensei/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/grade_5/18_rokushi_sensei/index.md) |
| **始政紀念日** | 1915 | たいわん、始政紀念、臺灣 | 曲：宮島慎三郎 | [公學校唱歌集(1915)](kogakko_shokashu_1915/5_01_shisei_kinenbi/index.md)、[新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_3_4/27_shisei_kinenbi/index.md)、[楊金土唱歌帖](shokacho/vol_01/p125_shisei_kinenbi/index.md)、[標準唱歌學習帖(1927)](hyojun_shoka_gakushucho/grade_1/14_shisei_kinenbi/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_1_2020.006.0847.0001/0_07_shisei_kinenbi/index.md)、[shotoka_ongaku](shotoka_ongaku/v1/0_04_shisei_kinenbi/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/0_09_shisei_kinenbi/index.md) |
| **にぎみたま** | 1915 | たかさご、にぎみたま | 曲：芝葛鎮 | [公學校唱歌集(1915)](kogakko_shokashu_1915/5_06_nigimitama/index.md)、[新編唱歌教材集(1923)](shoka_kyozai_shu_1923/koto_1_2/16_nigimitama/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_6_2020.006.0847.0006/2_07_nigimitama/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/grade_6/11_nigimitama/index.md) |
| **鄭成功** | 1923 | タイワン、鄭成功 | 詞：臺灣總督府《公學校唱歌集》（大正四年三月，索書號 0725 26） ／ 曲：臺灣總督府《公學校唱歌集》（大正四… | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_5_6/09_teiseiko/index.md)、[楊金土唱歌帖](shokacho/vol_10/p217_teiseiko/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_5_2020.006.0847.0005/4_06_teiseiko/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/grade_5/10_teiseiko/index.md) |
| **大國民唱歌** | 1923 | にひたか | 詞：後藤新平（佐佐木信綱校閱，文獻考證） ／ 曲：田村虎藏（文獻考證） | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_5_6/13_daikokumin/index.md) |
| **芝山巖** | 1923 | 芝山巖 | 詞：加部嚴夫 ／ 曲：高橋二三四 | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/koto_1_2/12_shizangan/index.md) |
| **皇太子殿下奉迎の歌** | 1923 | 專集收錄 | 作詞：古山榮三郎 ／ 作曲：一條愼三郎 | [臺灣行啓奉迎歌(1923)](togu_gyokei_1923/01_kotaishi_denka_hogei_no_uta/index.md) |
| **皇太子殿下奉迎歌（臺南第一公學校）** | 1923 | 專集收錄 | 作詞：三屋靜 ／ 作曲：南能衛 | [臺灣行啓奉迎歌(1923)](togu_gyokei_1923/02_tainan_daiichi_hogei_ka/index.md) |
| **皇太子殿下奉迎唱歌（臺中第一小學校）** | 1923 | 專集收錄 | 作詞：大木俊九郎 ／ 作曲：吉田亟雄 | [臺灣行啓奉迎歌(1923)](togu_gyokei_1923/03_taichu_daiichi_hogei_shoka/index.md) |
| **皇太子殿下奉迎の歌（附屬小學校）** | 1923 | 專集收錄 | 作詞：松井實 ／ 作曲：赤尾寅吉 | [臺灣行啓奉迎歌(1923)](togu_gyokei_1923/04_fuzoku_shogakko_hogei_no_uta/index.md) |
| **皇太子殿下奉迎の歌（臺北第三高等女學校）** | 1923 | 專集收錄 | 作詞：臺北第三高等女學校 ／ 作曲：赤尾寅吉 | [臺灣行啓奉迎歌(1923)](togu_gyokei_1923/05_taihoku_daisan_jogakko_hogei_no_uta/index.md) |
| **螢の光** | 1925 | たいわん | 詞：稲垣千穎 ／ 曲：蘇格蘭民謠（Auld Lang Syne） | [楊金土唱歌帖](shokacho/vol_03/p042_hotaru_no_hikari/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/0_11_hotaru_no_hikari/index.md) |
| **皇太子殿下御成婚奉祝提燈行列進行歌** | 1925 | タカサゴ | 曲：不詳 (大正十三年) | [楊金土唱歌帖](shokacho/vol_03/p061_kotaishi_denka_chochin_gyoretsu_shinkoka/index.md) |
| **北白川宮大妃殿下奉迎歌** | 1926 | 專集收錄 | 作詞：古山榮三郎 ／ 作曲：一條愼三郎 | [北白川宮大妃奉迎歌(1926)](kitashirakawanomiya_hogei_1926/01_kitashirakawanomiya_hogei_ka/index.md) |
| **臺灣警察歌** | 1929 | 專集收錄 | 作詞：澤村專太郎 ／ 作曲：一條愼三郎 | [臺灣警察歌(1929)](taiwan_keisatsuka/01_taiwan_keisatsuka/index.md) |
| **蕃界勤務の歌** | 1929 | 專集收錄 | 作詞：瀨野尾寧 ／ 作曲：一條愼三郎 | [臺灣警察歌(1929)](taiwan_keisatsuka/02_bankai_kinmu_no_uta/index.md) |
| **立太子禮奉祝行進歌** | 1930 | 臺灣 | 詞：臺灣總督府國語學校 ／ 曲：臺灣總督府國語學校 | [rittaishirei_1916](rittaishirei_1916/01_rittaishirei_hoshuku_koshinka/index.md) |
| **能久親王** | 1930 | たいわん、タイワン、北白川宮、能久親王 | 詞：本居豐穎 ／ 曲：納所辨次郎 | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_4_2020.006.0847.0004/1_07_yoshihisa_shinno/index.md) |
| **臺灣青年歌** | 1930 | 專集收錄 | 作詞：山口充一 ／ 作曲：一條愼三郎 | [新作臺灣青年歌(1930)](taiwan_seinen_ka_1930/01_taiwan_seinen_ka/index.md) |
| **御製** | 1935 | ニヒタカ | 詞：明治天皇御製 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/5_01_gyosei/index.md) |
| **臺灣青年歌** | 1935 | にひたか、南の島、臺灣、鵝鑾鼻 | lyricist: 北原白秋 ／ composer: 山田耕筰 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_03_taiwan_seinen_ka/index.md) |
| **臺灣女子青年團歌** | 1935 | トコナツ、常夏、臺灣 | lyricist: 中島朝雄 ／ composer: 臺灣教育會 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/7_04_taiwan_joshi_seinendanka/index.md) |
| **赤嵌城** | 1938 | 臺灣史蹟（赤嵌城／赤嵌樓・1933 懸賞） | 詞：木村久（昭和八年公學校唱歌歌詞懸賞入選，原題〈赤崁城懷古〉） | [公學校唱歌(1934–42)](kogakko_shoka/grade_5/12_sekikanjo/index.md) |
| **明治天皇御製** | 1939 | にひたか、新高山、玉山、臺灣 | 詞：明治天皇御製 | [公學校唱歌(1934–42)](kogakko_shoka/grade_6/1_meiji_tenno_gyosei/index.md) |
| **臺中州聯合青年團歌** | 1939 | ニヒタカ、新高山、臺中 | 詞：臺中州選歌 ／ 曲：海軍軍樂隊作曲 | [青年唱歌集(1939)](seinen_shokashu_1939/05_taichu_shu_rengo_seinendanka/index.md) |
| **臺灣神社** | 1941 | 基隆、臺灣 | — | [公學校唱歌(1934–42)](kogakko_shoka/koto_1/13_taiwan_jinja/index.md) |

## 三、臺灣風物、動植物與日常交通（69 首） {#local_life}

以水牛、八哥（カアレン）、白頭翁（ペタコ）、榕樹、九重葛、鳳梨、臺車、戎克船與臺灣校園日常為核心。

| 曲名 | 初見年代 | 臺灣意象／關鍵詞 | 詞曲／出處 | 收錄書目 |
| :--- | :---: | :--- | :--- | :--- |
| **花** | 1915 | ぶっさうげ、佛桑花 | 詞：文部省（臺灣總督府改作） ／ 曲：文部省 | [公學校唱歌集(1915)](kogakko_shokashu_1915/2_02_hana/index.md)、[新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_1_2/33_hana/index.md) |
| **カーレンさん** | 1923 | カーレン、高砂 | — | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_1_2/20_karensan/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_1_2020.006.0847.0001/3_03_karensan/index.md) |
| **水牛** | 1923 | すゐぎう、水牛 | — | [新編唱歌教材集(1923)](shoka_kyozai_shu_1923/grade_3_4/44_suigyu/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_1_2020.006.0847.0001/3_05_suigyu/index.md) |
| **蓬萊小唄** | 1929 | 專集收錄 | 作詞：小松忠文 ／ 作曲：北川義雄 | [臺灣の歌(1929)](taiwan_no_uta/11_horai_kouta/index.md) |
| **お祭日** | 1929 | おんらい、ざぼん、たいわん、臺灣 | 作詞：田村富士雄 ／ 作曲：陳華堤 | [臺灣の歌(1929)](taiwan_no_uta/2_omatsuribi/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_3_2020.006.0847.0003/2_04_omatsuribi/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/3_20_omatsuribi/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/grade_3/8_omatsuribi/index.md) |
| **水牛** | 1929 | すゐぎう、ジャンク、スヰギウ、水牛 | 作詞：御船武 ／ 作曲：郭明峯 | [臺灣の歌(1929)](taiwan_no_uta/3_suigyu/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_2_2020.006.0847.0002/2_08_suigyu/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/2_11_suigyu/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/grade_2/6_suigyu/index.md) |
| **お二人さん** | 1929 | 專集收錄 | 作詞：西村忠三 ／ 作曲：中美春治 | [臺灣の歌(1929)](taiwan_no_uta/8_ofutarisan/index.md) |
| **どんこ節** | 1929 | 專集收錄 | 作詞：山口充一 ／ 作曲：大江田雪太郎 | [臺灣の歌(1929)](taiwan_no_uta/9_donko_bushi/index.md) |
| **臺南州歌** | 1930 | 臺南 | — | [buho_037_1938](buho_037_1938/01_tainan_shuka/index.md) |
| **弔殉難六氏の歌（短篇）** | 1930 | 六氏先生 | 作歌：加部巖夫 ／ 作曲：高橋二三四 | [cho_junnan_rokushi_1900](cho_junnan_rokushi_1900/01_tanpen/index.md) |
| **弔殉難六氏の歌（長編）** | 1930 | 芝山巖 | 作歌：加部巖夫 ／ 作曲：高橋二三四 | [cho_junnan_rokushi_1900](cho_junnan_rokushi_1900/02_chohen/index.md) |
| **基隆市歌** | 1930 | タカサゴ、基隆、高砂 | 作詞：加藤春城 ／ 作曲：一條愼三郎 | [keelung_no_uta_1935](keelung_no_uta_1935/01_keelung_shika/index.md) |
| **基隆小唄（その一）** | 1930 | 基隆 | 作詞：菊地新太郎 ／ 作曲：青木久 | [keelung_no_uta_1935](keelung_no_uta_1935/02_keelung_kouta_1/index.md) |
| **基隆小唄（その二）** | 1930 | 基隆 | 作詞：松橋由於 ／ 作曲：青木久 | [keelung_no_uta_1935](keelung_no_uta_1935/03_keelung_kouta_2/index.md) |
| **農人讚唱** | 1930 | 臺灣 | 詞：片手俊次郎 ／ 曲：一條慎三郎 | [nojin_sansho_1931](nojin_sansho_1931/01_nojin_sansho/index.md) |
| **祝歌** | 1930 | 臺灣 | 詞：三輪義方 ／ 曲：ベリニー（Vincenzo Bellini）原曲 | [nojin_sansho_1931](nojin_sansho_1931/02_shukuka/index.md) |
| **酒專賣行進曲** | 1930 | タカサゴ、高砂 | 作詞：平島一夢 ／ 作曲：一條慎三郎 | [sake_senbai_koshinkyoku_1934](sake_senbai_koshinkyoku_1934/01_sake_senbai_koshinkyoku/index.md) |
| **長いお休** | 1930 | ようじゅ | — | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_3_2020.006.0847.0003/1_09_nagai_oyasumi/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/grade_3/5_nagaioyasumi/index.md) |
| **ジヤンク** | 1930 | ジャンク、ジヤンク | — | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_4_2020.006.0847.0004/1_03_janku/index.md) |
| **いかだかづら** | 1930 | いかだかづら | — | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_4_2020.006.0847.0004/3_03_ikadakazura/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/4_22_ikadakazura/index.md) |
| **鵞鑾鼻** | 1930 | 鵞鑾鼻 | — | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_6_2020.006.0847.0006/1_03_garanbi/index.md) |
| **富士と新高** | 1930 | にひたか | 詞：桑田春風 ／ 曲：獨國風歌 | [新定兒童唱歌(1930)](shintei_jido_shoka/grade_6_2020.006.0847.0006/4_18_fuji_to_niitaka/index.md) |
| **だいしゃ** | 1930 | だいしゃ | 山本奈良男 作詞（懸賞募集入選原題〈臺車〉） | [shotoka_ongaku](shotoka_ongaku/v1/02_daisha/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/4_03_daisha/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/grade_3/2_daisha/index.md) |
| **牛車** | 1930 | 牛車 | 岡田與志松 作詞（昭和八年懸賞募集入選） | [shotoka_ongaku](shotoka_ongaku/v1/10_gyusha/index.md)、[公學校唱歌(1934–42)](kogakko_shoka/grade_3/4_gyusha/index.md) |
| **大行天皇奉悼歌** | 1930 | 臺灣 | 詞：文部省（芳賀矢一） ／ 曲：東京音樂學校 | [taiko_tenno_hotoka_1927](taiko_tenno_hotoka_1927/01_taiko_tenno_hotoka/index.md) |
| **ジヤンク** | 1930 | ジャンク、ジヤンク | 作詞：藤江恭 ／ 作曲：勝山文吾 | [taiwan_doyo_kyokushu_1933](taiwan_doyo_kyokushu_1933/02_janku/index.md) |
| **ガジユマルさん** | 1930 | ガジュマル | 作詞：小松明 ／ 作曲：勝山文吾 | [taiwan_doyo_kyokushu_1933](taiwan_doyo_kyokushu_1933/04_gajumaru_san/index.md) |
| **團欒の歌** | 1930 | 臺灣 | lyricist: 大桑いよ ／ composer: 田中銀之助 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/01_danraku_no_uta/index.md) |
| **歲暮** | 1930 | 臺灣 | lyricist: 犬童球溪 ／ composer: シューベルト | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/02_seibo/index.md) |
| **昭和の光** | 1930 | 臺灣 | — | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/03_showa_no_hikari/index.md) |
| **紅葉狩** | 1930 | 臺灣 | lyricist: 中村秋香 ／ composer: アプト | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/04_momijigari/index.md) |
| **私のうち** | 1930 | 臺灣 | lyricist: 國定教科書より ／ composer: 黑澤隆朝 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/05_watashi_no_uchi/index.md) |
| **臺灣軍軍歌** | 1930 | たいわん、臺灣 | lyricist: 白坂義直 ／ composer: 勝山文吾 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/06_taiwangun_gunka/index.md) |
| **日本産業歌** | 1930 | 臺灣 | lyricist: 山口白陽 ／ composer: 弘田龍太郎 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/07_nihon_sangyoka/index.md) |
| **オリンピツク應援歌** | 1930 | 臺灣 | lyricist: 齋藤龍 ／ composer: 山田耕筰 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/08_olympic_oenka/index.md) |
| **パパヤの子供** | 1930 | 臺灣 | lyricist: 城戸讓二 ／ composer: 弘田龍太郎 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/09_papaya_no_kodomo/index.md) |
| **日本國民の歌** | 1930 | 臺灣 | lyricist: 北原白秋 ／ composer: 山田耕筰 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/10_nihon_kokumin_no_uta/index.md) |
| **キヤンプ小唄** | 1930 | 臺灣 | lyricist: 島田芳文 ／ composer: 古賀政男 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/11_camp_kouta/index.md) |
| **吳鳳公の歌** | 1930 | 吳鳳、臺灣 | lyricist: 賴宗祈 ／ composer: 陳崑福 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/12_goho_ko_no_uta/index.md) |
| **僕等の日本** | 1930 | 臺灣 | lyricist: 根岸千里 ／ composer: 根岸千里 | [taiwan_kyoiku_1931_1934](taiwan_kyoiku_1931_1934/13_bokura_no_nihon/index.md) |
| **臺灣體育協會歌** | 1930 | 臺灣 | lyricist: 峰谷彬 ／ composer: 一條慎三郎 | [taiwan_taiiku_kyokai_1933](taiwan_taiiku_kyokai_1933/01_taiwan_taiiku_kyokai_ka/index.md) |
| **同好會蹴球部應援歌** | 1930 | 大屯、臺灣 | lyricist: 岡部正治 ／ composer: 志水光彦 | [taiwan_tetsudo_210_1929](taiwan_tetsudo_210_1929/01_doko_kai_shukyubu_oenka/index.md) |
| **樂しき農夫** | 1930 | ぺたこ、水牛 | 作詞：岡本新市 ／ 作曲：岡本新市 | [tanoshiki_nofu_1934](tanoshiki_nofu_1934/01_tanoshiki_nofu/index.md) |
| **カアレン（加令／八哥）** | 1934 | カアレン | 江尚文 作詞（新竹女子公學校・懸賞募集入選） | [公學校唱歌(1934–42)](kogakko_shoka/grade_1/11_karen/index.md)、[うたのほん下卷(1943)](utanohon/ge_2006.006.0878/9_kaaren/index.md) |
| **コスズメ（小麻雀）** | 1934 | 臺灣風物（榕樹・1933 懸賞） | 杉内一喜 作詞（懸賞募集入選原題〈子すずめ〉） | [公學校唱歌(1934–42)](kogakko_shoka/grade_1/13_kosuzume/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/2_23_kosuzume/index.md) |
| **メジロ ノ コ（綠繡眼之子）** | 1934 | 臺灣風物（綠繡眼・1933 懸賞） | 岡田與志松 作詞（懸賞募集入選原題〈木蔭の子目白〉） | [公學校唱歌(1934–42)](kogakko_shoka/grade_1/3_mejiro_no_ko/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/1_27_mejiro_no_ko/index.md) |
| **ユフダチ ヤンダ（西北雨停了）** | 1934 | 臺灣風物（午後雷陣雨・1933 懸賞） | 增本光春 作詞（臺南師範學校學寮・懸賞募集入選） | [公學校唱歌(1934–42)](kogakko_shoka/grade_1/4_yudachi_yanda/index.md) |
| **ジヤンケン（猜拳）** | 1934 | オンライ | 竹田英親 作詞（懸賞募集入選原題〈じやんけんぽん〉） | [公學校唱歌(1934–42)](kogakko_shoka/grade_1/9_janken/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/2_07_janken/index.md) |
| **臺車のをぢさん** | 1935 | だいしゃ、臺車 | 詞：小野正雄 ／ 曲：赤尾寅吉 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/3_25_daisha_no_ojisan/index.md) |
| **南の風** | 1935 | たかさご、高砂 | 作詞：山口充一 ／ 作曲：一條慎三郎 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/5_16_minami_no_kaze/index.md) |
| **林投節** | 1935 | たかさご、ジャンク、ジヤンク、タカサゴ | 作詞：北原白秋 ／ 作曲：藤井清水 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/5_20_rinto_bushi/index.md)、[青年唱歌集(1939)](seinen_shokashu_1939/89_rinto_bushi/index.md) |
| **茶摘歌** | 1935 | タカサゴ、トコナツ、常夏、高砂 | 作詞：小谷野鐵五郎 ／ 作曲：宮良長包 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/7_15_chatsumi_uta/index.md) |
| **せんだん** | 1935 | せんだん並木、水牛 | 作詞：豐田繁雄 ／ 作曲：臺灣教育會 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/7_18_sendan/index.md) |
| **なぞなぞ（謎謎）** | 1936 | 臺灣 | — | [公學校唱歌(1934–42)](kogakko_shoka/grade_2/14_nazonazo/index.md) |
| **タケノコ（筍）** | 1936 | 臺灣風物（竹筍・1933 懸賞） | 作詞：吉村守（1933 年公學校唱歌歌詞懸賞募集入選） | [公學校唱歌(1934–42)](kogakko_shoka/grade_2/4_takenoko/index.md) |
| **ペタコ（白頭翁）** | 1936 | ぺたこ、ペタコ、臺灣 | 作詞：岡本新市（1933 年公學校唱歌歌詞懸賞募集入選） | [公學校唱歌(1934–42)](kogakko_shoka/grade_2/5_petako/index.md) |
| **白さぎ（白鷺鷥）** | 1936 | 臺灣風物（白鷺・1933 懸賞） | 岡田與志松 作詞（懸賞募集入選原題〈飛んだ白さぎ〉） | [公學校唱歌(1934–42)](kogakko_shoka/grade_3/15_shirasagi/index.md) |
| **すゐれん（睡蓮）** | 1936 | 臺灣風物（睡蓮・1933 懸賞） | 木本森太郎 作詞（鶯歌庄柑園公學校・懸賞募集入選原題〈睡蓮〉） | [公學校唱歌(1934–42)](kogakko_shoka/grade_3/7_suiren/index.md) |
| **いかだかづら** | 1937 | いかだかづら | — | [公學校唱歌(1934–42)](kogakko_shoka/grade_4/15_ikadakazura/index.md) |
| **南の風** | 1937 | ざぼん | — | [公學校唱歌(1934–42)](kogakko_shoka/grade_4/3_minami_no_kaze/index.md) |
| **せんだん並木** | 1939 | 臺灣植物（苦楝並木・1933 懸賞） | — | [公學校唱歌(1934–42)](kogakko_shoka/grade_6/18_sendan_namiki/index.md) |
| **胡蝶蘭** | 1939 | 臺灣植物（胡蝶蘭・1933 懸賞） | — | [公學校唱歌(1934–42)](kogakko_shoka/grade_6/3_kochoran/index.md) |
| **農夫** | 1941 | 臺灣 | 作詞：平下加賀雄（昭和10年公學校高等科唱歌懸賞募集入選原題〈農夫われ〉） | [公學校唱歌(1934–42)](kogakko_shoka/koto_1/12_nofu/index.md) |
| **風は光る** | 1941 | ジャンク、ジヤンク、トコナツ、常夏 | 作詞：吉村守（昭和10年公學校高等科唱歌懸賞募集入選原題〈光風〉） | [公學校唱歌(1934–42)](kogakko_shoka/koto_1/5_kaze_wa_hikaru/index.md) |
| **日々草** | 1941 | 臺灣植物（日日草・1935 懸賞） | 作詞：岡本新市（昭和10年公學校高等科唱歌懸賞募集入選） | [公學校唱歌(1934–42)](kogakko_shoka/koto_1/6_nichinichiso/index.md) |
| **おんらいの丘** | 1942 | 臺灣風物（鳳梨丘・1935 懸賞） | 作詞：岡田與志松（昭和10年公學校高等科唱歌懸賞募集入選原題〈オンライの丘〉） | [公學校唱歌(1934–42)](kogakko_shoka/koto_2/3_onrai_no_oka/index.md) |
| **ゐなか** | 1942 | 水牛 | — | [公學校唱歌(1934–42)](kogakko_shoka/koto_2/4_inaka/index.md) |
| **ぺたこ（白頭殼仔／白頭翁）** | 1943 | ぺたこ | — | [うたのほん下卷(1943)](utanohon/ge_2006.006.0878/13_petako/index.md) |
| **くも（蜘蛛）** | 1943 | ようじゅ、榕樹 | — | [うたのほん下卷(1943)](utanohon/ge_2006.006.0878/17_kumo/index.md) |

## 四、原住民族音樂採集與相關歌謠（59 首） {#indigenous}

田邊尚雄《蕃人ノ音樂》、臺灣總督府《台灣蕃族の歌》採譜及〈サヨンの鐘〉等。

### 《蕃人ノ音樂》（45 首）

| 曲名 | 年代 | 冊別 | 詞曲／出處 |
| :--- | :---: | :--- | :--- |
| [落成式祝宴ノ歌](banjin_no_ongaku/vol_01_suisha/01_rakuseishiki_shukuen_no_uta/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [來遊ヲ誘フ歌](banjin_no_ongaku/vol_01_suisha/02_raiyu_wo_izanau_uta/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [船漕ギノ歌](banjin_no_ongaku/vol_01_suisha/03_fune_kogi_no_uta/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [歡迎ノ歌](banjin_no_ongaku/vol_01_suisha/04_kangei_no_uta/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [親睦歌](banjin_no_ongaku/vol_01_suisha/05_shinboku_ka/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [耕作ノ歌](banjin_no_ongaku/vol_01_suisha/06_kosaku_no_uta/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [鳥語ヲ聞イテ戻ル](banjin_no_ongaku/vol_01_suisha/07_torigoto_wo_kiki_irazaru/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [出草歌](banjin_no_ongaku/vol_01_suisha/08_shussei_ka/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [敵蕃追擊ノ歌](banjin_no_ongaku/vol_01_suisha/09_tekiban_tsuigeki_no_uta/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [凱旋ノ歌](banjin_no_ongaku/vol_01_suisha/10_gaisen_no_uta/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [看護ノ歌](banjin_no_ongaku/vol_01_suisha/11_kango_no_uta/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [酬神](banjin_no_ongaku/vol_01_suisha/12_koshin/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [拔齒ノ歌](banjin_no_ongaku/vol_01_suisha/13_basshi_no_uta/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [杵舂キ](banjin_no_ongaku/vol_01_suisha/14_kine_tsuki/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [杵ノ音律](banjin_no_ongaku/vol_01_suisha/15_kine_no_onritsu/index.md) | 1922 | 第一集：水社化蕃杵の音と歌謠（張福興採譜） | — |
| [耕作歌の一種（馬蘭社）](banjin_no_ongaku/vol_02_ami/01_kosakuka_no_isshu/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [豐年踴の歌（馬蘭社）](banjin_no_ongaku/vol_02_ami/02_honen_odori_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [若者耕作の歌（馬蘭社）](banjin_no_ongaku/vol_02_ami/03_wakamono_kosaku_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [頭目老蕃歡迎の歌（馬蘭社）](banjin_no_ongaku/vol_02_ami/04_tomoku_roban_kangei_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [酒宴の歌（下朥灣社）](banjin_no_ongaku/vol_02_ami/05_shuen_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [來客歡迎の歌（紅座社）](banjin_no_ongaku/vol_02_ami/06_raikyaku_kangei_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [蕃婦豐年踴の歌（紅座社）](banjin_no_ongaku/vol_02_ami/07_banpu_honen_odori_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [老蕃粟刈祝の歌（紅座社）](banjin_no_ongaku/vol_02_ami/08_roban_awakari_iwi_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [耕作の歌（舞鶴社）](banjin_no_ongaku/vol_02_ami/09_kosaku_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [十五夜祭踴の歌（奇密社）](banjin_no_ongaku/vol_02_ami/10_jugoya_saiodori_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [豐年踴の歌（奇密社）](banjin_no_ongaku/vol_02_ami/11_honen_odori_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [正月踴の歌（太巴塱社）](banjin_no_ongaku/vol_02_ami/12_shogatsu_odori_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [首祭・元日祝の歌（太巴塱社）](banjin_no_ongaku/vol_02_ami/13_kubimatsuri_ganjitsu_iwi_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [宴會の歌（太巴塱社）](banjin_no_ongaku/vol_02_ami/14_enkai_no_uta/index.md) | 1922 | 第二集：アミ族蕃謠歌曲 | — |
| [耕作歌の一種（卑南社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/01_kosakuka_no_isshu/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [護鄉兵凱旋の歌（卑南社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/02_gokyohei_kaisen_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [月（卑南社知本社共通童謠之一）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/03_tsuki/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [集會所（卑南社知本社共通童謠之二）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/04_shukaijo/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [義務苦力の歌（卑南社知本社共通童謠之三）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/05_gimu_kuri_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [粟祭の歌（知本社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/06_awamatsuri_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [首祭酒宴の歌（知本社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/07_kubimatsuri_shuen_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [粟祭結婚式の歌（知本社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/08_awamatsuri_kekkonshiki_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [耕作の歌（知本社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/09_kosaku_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [粟祭結婚式等の歌（知本社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/10_awamatsuri_kekkonshiki_to_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [集會の歌（知本社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/11_shukai_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [粟祭蕃童踴の歌（太麻里社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/12_awamatsuri_bando_odori_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [耕作の歌（太麻里社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/13_kosaku_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [喜びの歌（卓溪社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/14_yorokobi_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [悲しみの歌（卓溪社）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/15_kanashimi_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |
| [耕作、酒宴の歌（太魯閣蕃）](banjin_no_ongaku/vol_03_paiwan_bunun_tayal/16_kosaku_shuen_no_uta/index.md) | 1922 | 第三集：パイワン・ブヌン・タイヤル族蕃謠歌曲 | — |

### 《教育所用 唱歌教材集》（1 首）

| 曲名 | 年代 | 冊別 | 詞曲／出處 |
| :--- | :---: | :--- | :--- |
| [蕃山踊の歌](kyoyusho_shoka_1935/7_21_banzan_odori_no_uta/index.md) | 1935 | 昭和十年（全一冊） | 詞：小野正雄 ／ 曲：赤尾寅吉 |

### 《台灣蕃族の歌》（12 首）

| 曲名 | 年代 | 冊別 | 詞曲／出處 |
| :--- | :---: | :--- | :--- |
| [パタラン](taiwan_banzoku_no_uta_1935/01_pataran/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [サキヨ](taiwan_banzoku_no_uta_1935/02_sakiyo/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [ミトグツ](taiwan_banzoku_no_uta_1935/03_mitogutsu/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [タサエ](taiwan_banzoku_no_uta_1935/04_tasae/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [ヤハエナ I](taiwan_banzoku_no_uta_1935/05_yahaena_1/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [ヤハエナ II](taiwan_banzoku_no_uta_1935/06_yahaena_2/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [パス フム チョイ](taiwan_banzoku_no_uta_1935/07_pasufumuchoi/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [ペアソビ](taiwan_banzoku_no_uta_1935/08_peasobi/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [ヤハエナ III](taiwan_banzoku_no_uta_1935/09_yahaena_3/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [タマコ](taiwan_banzoku_no_uta_1935/10_tamako/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [トイソ](taiwan_banzoku_no_uta_1935/11_toiso/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |
| [イヨオイヨオヘ](taiwan_banzoku_no_uta_1935/12_iyooiyoohe/index.md) | 1935 | 第一集・ツウオ族（昭和十年） | — |

### 《皇國の道》〈サヨンの鐘〉（1 首）

| 曲名 | 年代 | 冊別 | 詞曲／出處 |
| :--- | :---: | :--- | :--- |
| [サヨンの鐘](sayon_no_kane_1942/01_sayon_no_kane/index.md) | 1942 | sayon_no_kane_1942 | 作詞：田淵武吉 ／ 作曲：勝山文吾 |

## 五、戰時臺灣動員與島民歌謠（1935–1944）（20 首） {#wartime}

1930 年代後期至戰時皇民化時期的島民歌謠、防衛歌、總動員歌與國語普及歌。

| 曲名 | 初見年代 | 臺灣意象／關鍵詞 | 詞曲／出處 | 收錄書目 |
| :--- | :---: | :--- | :--- | :--- |
| **臺灣行進歌** | 1929 | にひたか、常夏、臺灣 | 作詞：山口充一 ／ 作曲：池田玉子 | [臺灣の歌(1929)](taiwan_no_uta/6_taiwan_koshinka/index.md)、[新定兒童唱歌(1930)](shintei_jido_shoka/grade_3_2020.006.0847.0003/2_07_taiwan_koshinka/index.md)、[教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_14_taiwan_koshinka/index.md) |
| **臺灣少年行進曲** | 1935 | 水牛、臺灣 | 詞：北原白秋 ／ 曲：山田耕筰 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/4_13_taiwan_shonen_koshinkyoku/index.md) |
| **守れ臺灣** | 1935 | たいわん、タイワン、臺灣 | 詞：小島富太郎 ／ 曲：古關裕而 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_09_mamore_taiwan/index.md)、[青年唱歌集(1939)](seinen_shokashu_1939/43_mamore_taiwan/index.md) |
| **銀翼光る** | 1935 | タイワン、臺灣 | 詞：迎稔 ／ 曲：古關裕而 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_10_ginyoku_hikaru/index.md) |
| **臺灣軍の歌** | 1935 | たいわん、タイワン、臺灣 | 詞：臺灣軍 ／ 曲：陸軍戸山學校軍樂隊 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/6_11_taiwangun_no_uta/index.md) |
| **國語を習ひませう** | 1935 | たいわん、臺灣 | 詞：岡本新市 ／ 曲：岡本新市 | [教育所用唱歌教材集(1935)](kyoyusho_shoka_1935/8_05_kokugo_o_naraimasho/index.md) |
| **島の總動員** | 1939 | 戰時臺灣動員（島之總動員） | 詞：臺中州選歌 ／ 曲：古關祐而作曲 | [青年唱歌集(1939)](seinen_shokashu_1939/06_shima_no_sodoin/index.md) |
| **臺灣防衛の歌** | 1939 | 島民、臺灣 | 作詞：中山脩 ／ 作曲：一條愼三郎 | [青年唱歌集(1939)](seinen_shokashu_1939/42_taiwan_boei_no_uta/index.md) |
| **臺灣行進曲** | 1939 | たいわん、タイワン、島民、臺灣 | — | [青年唱歌集(1939)](seinen_shokashu_1939/58_taiwan_koshinkyoku/index.md) |
| **部落振興會の歌** | 1939 | 臺灣 | — | [青年唱歌集(1939)](seinen_shokashu_1939/65_buraku_shinkokai_no_uta/index.md) |
| **南の島から** | 1940 | 專集收錄 | 作詞：有田黃牛 ／ 作曲：鄧雨賢 | [島民歌謠(1940–41)](tomin_kayo/01_minami_no_shima_kara/index.md) |
| **讚へんかな台灣** | 1940 | 專集收錄 | 作詞：中山ちゑ ／ 作曲：勝山文吾 | [島民歌謠(1940–41)](tomin_kayo/02_tataen_kana_taiwan/index.md) |
| **芽ぐむ大地** | 1940 | 專集收錄 | 作詞：守田千冬 ／ 作曲：富田嘉明 | [島民歌謠(1940–41)](tomin_kayo/04_megumu_daichi/index.md) |
| **島の船出** | 1940 | 專集收錄 | 作詞：久保田與市 ／ 作曲：上原げんと | [島民歌謠(1940–41)](tomin_kayo/05_shima_no_funade/index.md) |
| **なんの非常時この意氣で** | 1940 | 專集收錄 | 作詞：矢口賢之助 ／ 作曲：能代八郎 | [島民歌謠(1940–41)](tomin_kayo/08_nan_no_hijoji_kono_iki_de/index.md) |
| **四季の台灣** | 1940 | 專集收錄 | 作詞：堀切政雄 ／ 作曲：飯田三郎 | [島民歌謠(1940–41)](tomin_kayo/09_shiki_no_taiwan/index.md) |
| **北白川宮能久親王殿下御事蹟奉讚歌** | 1940 | 專集收錄 | 作詞：矢野峰人 ／ 作曲：古賀政男 | [島民歌謠(1940–41)](tomin_kayo/10_kitashirakawanomiya_honsanka/index.md) |
| **島民歌 米英擊滅の歌** | 1943 | 專集收錄 | 作詞：矢野峰人 ／ 作曲：山田耕筰 | [新建設 選定歌(1943–44)](shinkensetsu_1943_1944/01_beiei_gekimetsu_no_uta/index.md) |
| **大詔奉戴日の歌** | 1943 | 專集收錄 | 作詞：矢野峰人 ／ 作曲：南崎晃 | [新建設 選定歌(1943–44)](shinkensetsu_1943_1944/02_taisho_hotaibi_no_uta/index.md) |
| **全島民總蹶起の歌** | 1943 | 專集收錄 | 作詞：長崎浩 ／ 作曲：吉江潤國 | [新建設 選定歌(1943–44)](shinkensetsu_1943_1944/03_zentomin_sokekki_no_uta/index.md) |

## 六、校園記憶：臺灣各校校歌與臺北高等學校歌曲集（65 首） {#campus}

收錄全臺公學校、中學校、師範學校校歌，以及臺北高等學校校歌・寮歌・部歌。

### 《校歌》（38 首）

| 曲名 | 年代 | 冊別 | 詞曲／出處 |
| :--- | :---: | :--- | :--- |
| [太平公學校校歌](koka/01_taihei_kogakko_koka/index.md) | 1925 | koka | — |
| [臺北市太平國民小學校歌（F 大調伴奏手抄譜）](koka/01b_taiping_guoxiao_koka/index.md) | 1925 | koka | — |
| [北投公學校校歌](koka/02_hokuto_kogakko_koka/index.md) | 1925 | koka | 作詞：加藤春城 ／ 作曲：一條愼三郎 |
| [高雄州立高雄中學校校歌](koka/03_takao_chugakko_koka/index.md) | 1925 | koka | — |
| [淡水公學校校歌](koka/04_tansui_kogakko_koka/index.md) | 1925 | koka | 作詞：向山斧太郎 ／ 作曲：赤尾寅吉 |
| [臺中高等女學校校歌](koka/05_taichu_koto_jogakko_koka/index.md) | 1925 | koka | 作詞：葛原𦱳 |
| [臺北第一師範學校校歌](koka/06_taihoku_daiichi_shihan_koka/index.md) | 1925 | koka | 作詞：安藤正次 ／ 作曲：一條愼三郎 |
| [和尚洲公學校校歌](koka/07_oshoshu_kogakko_koka/index.md) | 1925 | koka | — |
| [嘉義中學校校歌](koka/08_kagi_chugakko_koka/index.md) | 1925 | koka | 作詞：三屋靜 ／ 作曲：一條愼三郎 |
| [士林公學校校歌](koka/09_shirin_kogakko_koka/index.md) | 1925 | koka | 作詞：山口透 ／ 作曲：鈴木保羅 |
| [大竹公學校校歌](koka/10_otake_kogakko_koka/index.md) | 1925 | koka | 作詞：松村逸雄 ／ 作曲：庄野敏包 |
| [宜蘭公學校校歌](koka/11_giran_kogakko_koka/index.md) | 1925 | koka | 作詞：加藤春城 ／ 作曲：一條愼三郎 |
| [宜蘭小學校校歌](koka/12_giran_shogakko_koka/index.md) | 1925 | koka | 作詞：中台直記 ／ 作曲：一條愼三郎 |
| [拓殖大學校歌](koka/13_takushoku_daigaku_koka/index.md) | 1925 | koka | 作詞：宮原民平 ／ 作曲：永井健子 |
| [松山公學校校歌](koka/14_matsuyama_kogakko_koka/index.md) | 1925 | koka | 作詞：山口透 ／ 作曲：赤尾寅吉 |
| [松山公學校行進歌](koka/15_matsuyama_kogakko_koshinka/index.md) | 1925 | koka | — |
| [臺北第二師範學校校歌](koka/16_taihoku_daini_shihan_koka/index.md) | 1925 | koka | 作詞：高野辰之 ／ 作曲：岡野貞一 |
| [臺北第一高等女學校校歌](koka/17_taihoku_daiichi_koto_jogakko_koka/index.md) | 1925 | koka | 作詞：清水儀六 ／ 作曲：張福興 |
| [臺北第一高等女學校寮歌](koka/18_taihoku_daiichi_koto_jogakko_ryoka/index.md) | 1925 | koka | 作詞：大村民子 ／ 作曲：小川研一 |
| [長榮中學校校歌](koka/19_choei_chugakko_koka/index.md) | 1925 | koka | 作詞：粟津瀧藏 ／ 作曲：大中寅二 |
| [龍山公學校校歌](koka/20_ryuzan_kogakko_koka/index.md) | 1925 | koka | 作詞：大欣鐵馬 ／ 作曲：赤尾寅吉 |
| [臺北州蕃童教育所校歌（蕃童教育所の歌）](koka/21_taipei_bando_kyoikusho_koka/index.md) | 1925 | koka | 作詞：臺北州理蕃課 ／ 作曲：一條慎三郎 |
| [臺北州立宜蘭農林學校校歌（第二版）](koka/22_giran_norin_koka/index.md) | 1925 | koka | 作詞：井芹善藏 ／ 作曲：一條愼三郎 |
| [臺北州立臺北第二中學校歌](koka/23_taihoku_daini_chugakko_koka/index.md) | 1925 | koka | 作詞：栗原源七 ／ 作曲：一條慎三郎 |
| [花蓮港高等女學校校歌](koka/24_karenko_koto_jogakko_koka/index.md) | 1925 | koka | 作詞：井上正男 ／ 作曲：岡本新市 |
| [花蓮港中學校校歌](koka/25_karenko_chugakko_koka/index.md) | 1925 | koka | 作詞：矢野峰人 |
| [蘭陽高等女學校校歌（附戰後省立蘭女校歌譜）](koka/26_ranyo_koto_jogakko_koka/index.md) | 1925 | koka | 作詞：陳子城（戰後中文詞）；日治時期原詞未署作者 ／ 作曲：省立蘭女中音樂研究會（校刊譜面署名） |
| [彰化高等女學校校歌](koka/27_shoka_koto_jogakko_koka/index.md) | 1925 | koka | — |
| [彰化高等女學校寮歌](koka/28_shoka_koto_jogakko_ryoka/index.md) | 1925 | koka | 作詞：隈部至德 ／ 作曲：清野健 |
| [梧棲公學校校歌（梧棲國小校歌）](koka/29_gosei_kogakko_koka/index.md) | 1925 | koka | 作詞：石原昌秀（原作）、陳翠黛（戰後填詞） ／ 作曲：石原昌秀 |
| [臺南州立臺南專修工業學校々歌（第一校歌）](koka/30_tainan_senshu_kogyo_koka_1/index.md) | 1925 | koka | 作詞：本多正策 ／ 作曲：內藤彰一 |
| [若人の歌（臺南州立臺南專修工業學校第二校歌）](koka/31_tainan_senshu_kogyo_koka_2/index.md) | 1925 | koka | 作詞：本多正策 ／ 作曲：內藤彰一 |
| [臺北州立宜蘭農林學校校歌（第一版）](koka/32_giran_norin_koka_v1/index.md) | 1925 | koka | 作詞：井芹善藏 ／ 作曲：蘇耀邦 |
| [臺東廳立臺東中學校校歌](koka/33_taito_chugakko_koka/index.md) | 1925 | koka | 作詞：矢野峯人 ／ 作曲：勝山文吾 |
| [臺南市港公學校校歌](koka/34_minato_kogakko_koka/index.md) | 1925 | koka | — |
| [新竹中學校第一校歌](koka/35_shinchiku_chugakko_koka_1/index.md) | 1925 | koka | 作詞：大木俊九郎 ／ 作曲：信時潔 |
| [新竹中學校第二校歌](koka/36_shinchiku_chugakko_koka_2/index.md) | 1925 | koka | 作詞：松井實 ／ 作曲：山縣寧 |
| [臺北第一中學校校歌](koka/37_taihoku_daiichi_chugakko_koka/index.md) | 1925 | koka | 作詞：不詳 ／ 作曲：不詳 |

### 《臺北高等學校 歌曲集》（27 首）

| 曲名 | 年代 | 冊別 | 詞曲／出處 |
| :--- | :---: | :--- | :--- |
| [校歌（第一）](taihoku_koko_kashu_1940/01_koko_kashu_koka_1/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：三澤糾（臺北高等學校初代校長、文學博士） ／ 作曲：阿保寬（臺北高等學校教諭、音樂家） |
| [校歌（第二）](taihoku_koko_kashu_1940/02_koko_kashu_koka_2/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：西田正一 ／ 作曲：山田耕筰 |
| [七星寮々歌](taihoku_koko_kashu_1940/03_shichisei_ryoka/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：秋永肇 君 ／ 作曲：三木政輔 君 |
| [新七星寮々歌](taihoku_koko_kashu_1940/04_shin_shichisei_ryoka/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：高畠良雄 ／ 作曲：村橋靖彥 |
| [第四回寮祭歌（旅の子）](taihoku_koko_kashu_1940/05_dai_4_kai_ryosaika_tabi_no_ko/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：藤田福乎 君 ／ 作曲：鈴木茂雄 君 |
| [第五回寮祭歌（春月賦）](taihoku_koko_kashu_1940/06_dai_5_kai_ryosaika_shungetsu_fu/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：新垣宏一 君 ／ 作曲：松原宏 君 |
| [第六回寮祭歌](taihoku_koko_kashu_1940/07_dai_6_kai_ryosaika/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：小山捨月 ／ 作曲：大西安世 |
| [第七回寮祭歌（旅愁）](taihoku_koko_kashu_1940/08_dai_7_kai_ryosaika_ryoshu/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：原田敏夫 ／ 作曲：江上辰郎 |
| [第九回寮祭歌（中天の想）](taihoku_koko_kashu_1940/10_dai_9_kai_ryosaika_chuten_no_omoi/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：保島國彥 君 ／ 作曲：山口房雄 君 |
| [第九回記念祭歌](taihoku_koko_kashu_1940/11_dai_9_kai_kinensaika/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：佐藤忠剛 君 ／ 作曲：大西安世 氏 |
| [第十回記念祭歌](taihoku_koko_kashu_1940/12_dai_10_kai_kinensaika/index.md) | 1940 | 昭和十五年（全一冊） | 作曲：山口房雄 君 |
| [第十三回記念祭歌](taihoku_koko_kashu_1940/13_dai_13_kai_kinensaika/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：藤原登喜夫 君 ／ 作曲：盛銀河 君 |
| [臺高踊歌](taihoku_koko_kashu_1940/14_taiko_odori_uta/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：小山捨月 ／ 作曲：村橋靖彥 |
| [觀月舟行之賦](taihoku_koko_kashu_1940/15_kangetsu_shuko_no_fu/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：小山捨月 氏 ／ 作曲：村橋靖彥 氏 |
| [別離の歌（送る歌）](taihoku_koko_kashu_1940/16_wakare_no_uta/index.md) | 1940 | 昭和十五年（全一冊） | 作曲：伴元俊 君 |
| [劍道部々歌](taihoku_koko_kashu_1940/17_kendo_buka/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：佐鷹 利廣 君 ／ 作曲：赤尾 寅吉 氏 |
| [柔道部々歌](taihoku_koko_kashu_1940/18_judo_buka/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：岩崎 彰一郎 君 ／ 作曲：波部 初雄 氏 |
| [野球部々歌（曲第一）](taihoku_koko_kashu_1940/20_yakyu_buka_kyoku_1/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：永由靖 君 ／ 作曲：花井貞雄 君 |
| [野球部々歌（曲第二）](taihoku_koko_kashu_1940/21_yakyu_buka_kyoku_2/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：永由靖 君 ／ 作曲：村橋靖彥 氏 |
| [競技部々歌](taihoku_koko_kashu_1940/22_kyogi_buka/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：小花三郎 君 ／ 作曲：藤岡保夫 君 |
| [水泳部々歌（第一）](taihoku_koko_kashu_1940/23_suiei_buka_kyoku_1/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：三澤糾 氏 ／ 作曲：赤尾寅吉 氏 |
| [水泳部々歌（第二）](taihoku_koko_kashu_1940/24_suiei_buka_kyoku_2/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：小山捨月 氏 ／ 作曲：村橋靖彥 氏 |
| [水泳部々歌（第三）](taihoku_koko_kashu_1940/25_suiei_buka_kyoku_3/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：松村一雄 氏 ／ 作曲：村橋靖彥 氏 |
| [庭球部々歌](taihoku_koko_kashu_1940/26_teikyu_buka/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：山村光敏 君 ／ 作曲：村橋靖彥 氏 |
| [山岳部々歌](taihoku_koko_kashu_1940/27_sangaku_buka/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：佐藤健兒 君 ／ 作曲：赤尾寅吉 氏 |
| [凱旋歌](taihoku_koko_kashu_1940/28_gaisenka/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：川島梯三郎 君 ／ 作曲：赤尾寅吉 氏 |
| [野球部應援歌](taihoku_koko_kashu_1940/29_yakyu_buka_oenka/index.md) | 1940 | 昭和十五年（全一冊） | 作歌：川島梯三郎 君 ／ 作曲：赤尾寅吉 氏 |

## 七、附錄：日本內地官定教材中的「臺灣」（2 首） {#mainland_view}

文部省《尋常小學唱歌》中自帝國視角提及臺灣與澎湖的曲目。

| 曲名 | 初見年代 | 臺灣意象／關鍵詞 | 詞曲／出處 | 收錄書目 |
| :--- | :---: | :--- | :--- | :--- |
| **同胞すべて六千萬** | 1914 | たいわん、タイワン、澎湖、臺灣 | 詞：文部省（尋常小學讀本卷十一所載） ／ 曲：文部省 | [尋常小學唱歌](jinjo_shogaku_shoka/grade_6_4078/11_doho_subete_rokusenman/index.md) |
| **國産の歌** | 1914 | たいわん、臺灣 | 詞：文部省（尋常小學讀本卷十二所載） ／ 曲：文部省 | [尋常小學唱歌](jinjo_shogaku_shoka/grade_6_4078/16_kokusan_no_uta/index.md) |
