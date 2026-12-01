---
title: "《公學校唱歌》與《教育所用唱歌教材集》曲目結構對照與視覺化"
description: "以數據與圖表比較臺灣總督府文教局《公學校唱歌》（1934–1942，155 首）與警務局《教育所用唱歌教材集》（1935，不含式日用共 195 首）之曲目重複率、十大曲源、學段結構與四大教學面向。"
---

# 《公學校唱歌》與《教育所用唱歌教材集》曲目結構對照

> 本頁由 `scripts/generate_kogakko_vs_kyoyusho.py` 依據全庫 `.tmd` 標籤與 `duplicate_songs.json` 自動計算生成。為維持同口徑比較，已排除《教育所用 唱歌教材集》卷首「式日用」儀式歌 11 首（《公學校唱歌》各冊正文亦不收錄式日歌）。

1934–1936 年臺灣總督府文教局陸續發行《公學校唱歌》（全 8 冊，共 **155 首**）；同一時期（昭和 10 年／1935 年），總督府警務局理蕃課亦為山地蕃童教育所編印《教育所用 唱歌教材集》（全 1 冊，全書 206 首，扣除卷首式日用 11 首後，一般教學與青年／夜學會曲目共 **195 首**）。兩套官定教材幾乎同步成書，但選曲結構呈現明顯差異。

---

## 一、重複與不重複歌曲比例

<svg viewBox="0 0 740 205" width="100%" role="img" aria-label="公學校唱歌與教育所用唱歌教材集重複與不重複歌曲比例圖" xmlns="http://www.w3.org/2000/svg" style="max-width:740px;font-family:-apple-system,BlinkMacSystemFont,'Noto Sans TC',sans-serif;">
  <text x="16" y="24" font-size="15" font-weight="700" fill="currentColor">重複與不重複歌曲比例（以曲目數計）</text>
  <rect x="16" y="38" width="12" height="12" rx="2" fill="#0D9488"/>
  <text x="34" y="48" font-size="12" fill="currentColor">兩書重複曲目</text>
  <rect x="132" y="38" width="12" height="12" rx="2" fill="#3B82F6"/>
  <text x="150" y="48" font-size="12" fill="currentColor">《公學校唱歌》獨有</text>
  <rect x="284" y="38" width="12" height="12" rx="2" fill="#8B5CF6"/>
  <text x="302" y="48" font-size="12" fill="currentColor">《教育所用唱歌教材集》獨有</text>
  
  <text x="171" y="82" text-anchor="end" font-size="13.5" font-weight="600" fill="currentColor">公學校唱歌 (1934–42)</text>
  <text x="171" y="98" text-anchor="end" font-size="11.5" fill="currentColor" opacity="0.7">共 155 首</text>
  <rect x="185" y="66" width="104.0" height="38" rx="4" fill="#0D9488"/>
  <rect x="289.0" y="66" width="416.0" height="38" rx="4" fill="#3B82F6"/>
  <text x="237.0" y="89" text-anchor="middle" font-size="12" font-weight="600" fill="#FFFFFF">31 (20.0%)</text>
  <text x="497.0" y="89" text-anchor="middle" font-size="12.5" font-weight="600" fill="#FFFFFF">獨有 124 首 (80.0%)</text>
  
  <text x="171" y="136" text-anchor="end" font-size="13.5" font-weight="600" fill="currentColor">教育所用唱歌 (1935)</text>
  <text x="171" y="152" text-anchor="end" font-size="11.5" fill="currentColor" opacity="0.7">共 195 首</text>
  <rect x="185" y="120" width="82.7" height="38" rx="4" fill="#0D9488"/>
  <rect x="267.7" y="120" width="437.3" height="38" rx="4" fill="#8B5CF6"/>
  <text x="226.3" y="143" text-anchor="middle" font-size="12" font-weight="600" fill="#FFFFFF">31 (15.9%)</text>
  <text x="486.3" y="143" text-anchor="middle" font-size="12.5" font-weight="600" fill="#FFFFFF">獨有 164 首 (84.1%)</text>
  <text x="16" y="188" font-size="12" fill="currentColor" opacity="0.8">兩書合計聯集 320 首獨特曲目，交集 30 首（Jaccard 相似度 9.4%）；逾八成曲目各自獨立。</text>
</svg>

| 教材 | 總曲數 | 與另一書重複 | 占該書比例 | 該書獨有曲目 | 獨有比例 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **《公學校唱歌》（1934–1942）** | 155 | 31 | 20.0% | 124 | 80.0% |
| **《教育所用 唱歌教材集》（1935）** | 195 | 31 | 15.9% | 164 | 84.1% |

- 兩書實質同曲交集共 **30 組**（兩書各對應 31 筆條目：〈子守唄／子守歌〉於《公學校唱歌》收錄 2 筆、〈日の丸の旗〉於《教育所用》收錄 2 筆；聯集 320 首，Jaccard 相似度 **9.4%**）。
- 另有 4 組同名曲（〈せみ〉、〈つゆと虫〉、〈いかだかづら〉、〈南の風〉）屬同名異曲或同詞異曲，未計入重複曲。

---

## 二、曲源分類比例對比（十大細分）

將兩書曲目細分為以下十類曲源進行統計：

1. **文部省唱歌**：`origin:monbusho` 或與《尋常小學唱歌》同源之曲目。
2. **1933/35年徵稿**：`origin:taiwan_contest_1933`（昭和 8 年普通科懸賞募集）與 `origin:taiwan_contest_1935`（昭和 10 年高等科懸賞募集）。
3. **1929臺灣之歌**：出自昭和 4 年臺灣教育會《臺灣の歌》及昭和 5 年審查員發表曲目。
4. **大正唱歌**：`origin:taisho_showa_mainland` 或與《大正幼年唱歌》同源之大正至昭和初期內地新童謠／新式唱歌。
5. **一條慎三郎＋赤尾創作**：詞曲標註為一條（宮島）慎三郎或赤尾寅吉作曲／作詞之原創曲。
6. **1915公學校唱歌集**：承襲自大正 4 年臺灣總督府《公學校唱歌集》（`kogakko_shokashu_1915`）之曲目（於多重來源欄呈現完整承襲數，於互斥主歸類則保留非文部省／非一條創作之 1915 承襲曲）。
7. **明治教科書**：`origin:meiji_textbook`（明治民間唱歌教科書、言文一致唱歌、軍歌等）。
8. **西洋曲**：`origin:western_melody`（歐美民謠與西洋古典改編曲）。
9. **總督府他作**：`origin:taiwan_official`／`taiwan_teacher` 中，除上述 1933/35 徵稿、1929《臺灣の歌》、一條／赤尾作品與 1915《公學校唱歌集》外之官定／在臺原創教材。
10. **待考**：`origin:unidentified`（原書未署詞曲且尚未比對出母本之曲目）。

> 註：部分歌曲兼具多重屬性（例如 1915《公學校唱歌集》承襲曲多數同時屬文部省唱歌或宮島慎三郎創作）。上方 100% 堆疊圖採**互斥主歸類**（優先序：1933/35年徵稿 → 1929臺灣之歌 → 一條慎三郎＋赤尾創作 → 文部省唱歌 → 大正唱歌 → 明治教科書 → 西洋曲 → 1915公學校唱歌集 → 總督府他作 → 待考），下方並排長條圖與表格則同步呈現**多重來源涵蓋數**。

<svg viewBox="0 0 740 348" width="100%" role="img" aria-label="五大曲源分類 100% 堆疊比例圖" xmlns="http://www.w3.org/2000/svg" style="max-width:740px;font-family:-apple-system,BlinkMacSystemFont,'Noto Sans TC',sans-serif;">
  <text x="16" y="22" font-size="15" font-weight="700" fill="currentColor">十大曲源分類比例結構（互斥主歸類，100% 堆疊）</text>
  <rect x="16" y="32" width="11" height="11" rx="2" fill="#2563EB"/><text x="32" y="42" font-size="11.5" fill="currentColor">文部省唱歌</text>
  <rect x="109.0" y="32" width="11" height="11" rx="2" fill="#D97706"/><text x="125.0" y="42" font-size="11.5" fill="currentColor">1933/35年徵稿</text>
  <rect x="263.0" y="32" width="11" height="11" rx="2" fill="#059669"/><text x="279.0" y="42" font-size="11.5" fill="currentColor">1929臺灣之歌</text>
  <rect x="392.6" y="32" width="11" height="11" rx="2" fill="#7C3AED"/><text x="408.6" y="42" font-size="11.5" fill="currentColor">大正唱歌</text>
  <rect x="473.40000000000003" y="32" width="11" height="11" rx="2" fill="#DC2626"/><text x="489.40000000000003" y="42" font-size="11.5" fill="currentColor">一條慎三郎＋赤尾創作</text>
  <rect x="16" y="52" width="11" height="11" rx="2" fill="#EA580C"/><text x="32" y="62" font-size="11.5" fill="currentColor">1915公學校唱歌集</text>
  <rect x="170.0" y="52" width="11" height="11" rx="2" fill="#0891B2"/><text x="186.0" y="62" font-size="11.5" fill="currentColor">明治教科書</text>
  <rect x="263.0" y="52" width="11" height="11" rx="2" fill="#DB2777"/><text x="279.0" y="62" font-size="11.5" fill="currentColor">西洋曲</text>
  <rect x="331.6" y="52" width="11" height="11" rx="2" fill="#65A30D"/><text x="347.6" y="62" font-size="11.5" fill="currentColor">總督府他作</text>
  <rect x="424.6" y="52" width="11" height="11" rx="2" fill="#94A3B8"/><text x="440.6" y="62" font-size="11.5" fill="currentColor">待考</text>
  <text x="183" y="107" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">《公學校唱歌》全集</text><text x="183" y="121" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 155</text>
  <rect x="195.0" y="94" width="169.5" height="30" fill="#2563EB"><title>《公學校唱歌》全集 — 文部省唱歌: 51 首 (32.9%)</title></rect>
  <text x="279.7" y="113" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">32.9%</text>
  <rect x="364.5" y="94" width="69.8" height="30" fill="#D97706"><title>《公學校唱歌》全集 — 1933/35年徵稿: 21 首 (13.5%)</title></rect>
  <text x="399.3" y="113" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">13.5%</text>
  <rect x="434.2" y="94" width="10.0" height="30" fill="#059669"><title>《公學校唱歌》全集 — 1929臺灣之歌: 3 首 (1.9%)</title></rect>
  <rect x="444.2" y="94" width="36.5" height="30" fill="#7C3AED"><title>《公學校唱歌》全集 — 大正唱歌: 11 首 (7.1%)</title></rect>
  <rect x="480.7" y="94" width="10.0" height="30" fill="#DC2626"><title>《公學校唱歌》全集 — 一條慎三郎＋赤尾創作: 3 首 (1.9%)</title></rect>
  <rect x="490.7" y="94" width="6.6" height="30" fill="#EA580C"><title>《公學校唱歌》全集 — 1915公學校唱歌集: 2 首 (1.3%)</title></rect>
  <rect x="497.4" y="94" width="29.9" height="30" fill="#0891B2"><title>《公學校唱歌》全集 — 明治教科書: 9 首 (5.8%)</title></rect>
  <rect x="527.3" y="94" width="6.6" height="30" fill="#DB2777"><title>《公學校唱歌》全集 — 西洋曲: 2 首 (1.3%)</title></rect>
  <rect x="533.9" y="94" width="86.4" height="30" fill="#65A30D"><title>《公學校唱歌》全集 — 總督府他作: 26 首 (16.8%)</title></rect>
  <text x="577.1" y="113" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">16.8%</text>
  <rect x="620.3" y="94" width="89.7" height="30" fill="#94A3B8"><title>《公學校唱歌》全集 — 待考: 27 首 (17.4%)</title></rect>
  <text x="665.1" y="113" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">17.4%</text>
  <text x="183" y="153" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">《教育所用》全集</text><text x="183" y="167" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 195</text>
  <rect x="195.0" y="140" width="73.9" height="30" fill="#2563EB"><title>《教育所用》全集 — 文部省唱歌: 28 首 (14.4%)</title></rect>
  <text x="232.0" y="159" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">14.4%</text>
  <rect x="268.9" y="140" width="15.8" height="30" fill="#D97706"><title>《教育所用》全集 — 1933/35年徵稿: 6 首 (3.1%)</title></rect>
  <rect x="284.8" y="140" width="15.8" height="30" fill="#059669"><title>《教育所用》全集 — 1929臺灣之歌: 6 首 (3.1%)</title></rect>
  <rect x="300.6" y="140" width="232.4" height="30" fill="#7C3AED"><title>《教育所用》全集 — 大正唱歌: 88 首 (45.1%)</title></rect>
  <text x="416.8" y="159" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">45.1%</text>
  <rect x="533.1" y="140" width="26.4" height="30" fill="#DC2626"><title>《教育所用》全集 — 一條慎三郎＋赤尾創作: 10 首 (5.1%)</title></rect>
  <rect x="559.5" y="140" width="5.3" height="30" fill="#EA580C"><title>《教育所用》全集 — 1915公學校唱歌集: 2 首 (1.0%)</title></rect>
  <rect x="564.7" y="140" width="37.0" height="30" fill="#0891B2"><title>《教育所用》全集 — 明治教科書: 14 首 (7.2%)</title></rect>
  <rect x="601.7" y="140" width="7.9" height="30" fill="#DB2777"><title>《教育所用》全集 — 西洋曲: 3 首 (1.5%)</title></rect>
  <rect x="609.6" y="140" width="63.4" height="30" fill="#65A30D"><title>《教育所用》全集 — 總督府他作: 24 首 (12.3%)</title></rect>
  <text x="641.3" y="159" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">12.3%</text>
  <rect x="673.0" y="140" width="37.0" height="30" fill="#94A3B8"><title>《教育所用》全集 — 待考: 14 首 (7.2%)</title></rect>
  <text x="183" y="199" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">兩書重複曲</text><text x="183" y="213" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 31</text>
  <rect x="195.0" y="186" width="249.2" height="30" fill="#2563EB"><title>兩書重複曲 — 文部省唱歌: 15 首 (48.4%)</title></rect>
  <text x="319.6" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">48.4%</text>
  <rect x="444.2" y="186" width="99.7" height="30" fill="#D97706"><title>兩書重複曲 — 1933/35年徵稿: 6 首 (19.4%)</title></rect>
  <text x="494.0" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">19.4%</text>
  <rect x="543.9" y="186" width="33.2" height="30" fill="#059669"><title>兩書重複曲 — 1929臺灣之歌: 2 首 (6.5%)</title></rect>
  <rect x="577.1" y="186" width="49.8" height="30" fill="#7C3AED"><title>兩書重複曲 — 大正唱歌: 3 首 (9.7%)</title></rect>
  <text x="602.0" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">9.7%</text>
  <rect x="626.9" y="186" width="33.2" height="30" fill="#EA580C"><title>兩書重複曲 — 1915公學校唱歌集: 2 首 (6.5%)</title></rect>
  <rect x="660.2" y="186" width="16.6" height="30" fill="#0891B2"><title>兩書重複曲 — 明治教科書: 1 首 (3.2%)</title></rect>
  <rect x="676.8" y="186" width="33.2" height="30" fill="#65A30D"><title>兩書重複曲 — 總督府他作: 2 首 (6.5%)</title></rect>
  <text x="183" y="245" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">《公學校唱歌》獨有</text><text x="183" y="259" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 124</text>
  <rect x="195.0" y="232" width="153.7" height="30" fill="#2563EB"><title>《公學校唱歌》獨有 — 文部省唱歌: 37 首 (29.8%)</title></rect>
  <text x="271.8" y="251" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">29.8%</text>
  <rect x="348.7" y="232" width="62.3" height="30" fill="#D97706"><title>《公學校唱歌》獨有 — 1933/35年徵稿: 15 首 (12.1%)</title></rect>
  <text x="379.8" y="251" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">12.1%</text>
  <rect x="411.0" y="232" width="4.2" height="30" fill="#059669"><title>《公學校唱歌》獨有 — 1929臺灣之歌: 1 首 (0.8%)</title></rect>
  <rect x="415.1" y="232" width="33.2" height="30" fill="#7C3AED"><title>《公學校唱歌》獨有 — 大正唱歌: 8 首 (6.5%)</title></rect>
  <rect x="448.3" y="232" width="8.3" height="30" fill="#DC2626"><title>《公學校唱歌》獨有 — 一條慎三郎＋赤尾創作: 2 首 (1.6%)</title></rect>
  <rect x="456.7" y="232" width="4.2" height="30" fill="#EA580C"><title>《公學校唱歌》獨有 — 1915公學校唱歌集: 1 首 (0.8%)</title></rect>
  <rect x="460.8" y="232" width="33.2" height="30" fill="#0891B2"><title>《公學校唱歌》獨有 — 明治教科書: 8 首 (6.5%)</title></rect>
  <rect x="494.0" y="232" width="8.3" height="30" fill="#DB2777"><title>《公學校唱歌》獨有 — 西洋曲: 2 首 (1.6%)</title></rect>
  <rect x="502.3" y="232" width="95.5" height="30" fill="#65A30D"><title>《公學校唱歌》獨有 — 總督府他作: 23 首 (18.5%)</title></rect>
  <text x="550.1" y="251" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">18.5%</text>
  <rect x="597.9" y="232" width="112.1" height="30" fill="#94A3B8"><title>《公學校唱歌》獨有 — 待考: 27 首 (21.8%)</title></rect>
  <text x="653.9" y="251" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">21.8%</text>
  <text x="183" y="291" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">《教育所用》獨有</text><text x="183" y="305" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 164</text>
  <rect x="195.0" y="278" width="40.8" height="30" fill="#2563EB"><title>《教育所用》獨有 — 文部省唱歌: 13 首 (7.9%)</title></rect>
  <text x="215.4" y="297" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">7.9%</text>
  <rect x="235.8" y="278" width="12.6" height="30" fill="#059669"><title>《教育所用》獨有 — 1929臺灣之歌: 4 首 (2.4%)</title></rect>
  <rect x="248.4" y="278" width="266.9" height="30" fill="#7C3AED"><title>《教育所用》獨有 — 大正唱歌: 85 首 (51.8%)</title></rect>
  <text x="381.8" y="297" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">51.8%</text>
  <rect x="515.3" y="278" width="31.4" height="30" fill="#DC2626"><title>《教育所用》獨有 — 一條慎三郎＋赤尾創作: 10 首 (6.1%)</title></rect>
  <rect x="546.7" y="278" width="40.8" height="30" fill="#0891B2"><title>《教育所用》獨有 — 明治教科書: 13 首 (7.9%)</title></rect>
  <text x="567.1" y="297" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">7.9%</text>
  <rect x="587.5" y="278" width="9.4" height="30" fill="#DB2777"><title>《教育所用》獨有 — 西洋曲: 3 首 (1.8%)</title></rect>
  <rect x="597.0" y="278" width="69.1" height="30" fill="#65A30D"><title>《教育所用》獨有 — 總督府他作: 22 首 (13.4%)</title></rect>
  <text x="631.5" y="297" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">13.4%</text>
  <rect x="666.0" y="278" width="44.0" height="30" fill="#94A3B8"><title>《教育所用》獨有 — 待考: 14 首 (8.5%)</title></rect>
  <text x="688.0" y="297" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">8.5%</text>
</svg>

<svg viewBox="0 0 740 536" width="100%" role="img" aria-label="各曲源分類在兩書中的涵蓋比例對比" xmlns="http://www.w3.org/2000/svg" style="max-width:740px;font-family:-apple-system,BlinkMacSystemFont,'Noto Sans TC',sans-serif;">
  <text x="16" y="22" font-size="15" font-weight="700" fill="currentColor">各曲源分類在兩書中的涵蓋比例對比（含多重來源）</text>
  <rect x="16" y="34" width="12" height="12" rx="2" fill="#3B82F6"/>
  <text x="34" y="44" font-size="12" fill="currentColor">《公學校唱歌》（N=155）</text>
  <rect x="210" y="34" width="12" height="12" rx="2" fill="#8B5CF6"/>
  <text x="228" y="44" font-size="12" fill="currentColor">《教育所用唱歌教材集》（N=195）</text>
  <line x1="175.0" y1="60" x2="175.0" y2="502" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="175.0" y="520" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">0%</text>
  <line x1="271.0" y1="60" x2="271.0" y2="502" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="271.0" y="520" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">10%</text>
  <line x1="367.0" y1="60" x2="367.0" y2="502" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="367.0" y="520" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">20%</text>
  <line x1="463.0" y1="60" x2="463.0" y2="502" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="463.0" y="520" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">30%</text>
  <line x1="559.0" y1="60" x2="559.0" y2="502" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="559.0" y="520" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">40%</text>
  <line x1="655.0" y1="60" x2="655.0" y2="502" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="655.0" y="520" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">50%</text>
  <text x="163" y="88" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">文部省唱歌</text>
  <rect x="175" y="70" width="322.1" height="14" rx="2" fill="#3B82F6"/>  <text x="503.1" y="81" font-size="11" fill="currentColor">52 首 (33.5%)</text>
  <rect x="175" y="87" width="137.8" height="14" rx="2" fill="#8B5CF6"/>  <text x="318.8" y="98" font-size="11" fill="currentColor">28 首 (14.4%)</text>
  <text x="163" y="132" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">1933/35年徵稿</text>
  <rect x="175" y="114" width="130.1" height="14" rx="2" fill="#3B82F6"/>  <text x="311.1" y="125" font-size="11" fill="currentColor">21 首 (13.5%)</text>
  <rect x="175" y="131" width="29.5" height="14" rx="2" fill="#8B5CF6"/>  <text x="210.5" y="142" font-size="11" fill="currentColor">6 首 (3.1%)</text>
  <text x="163" y="176" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">1929臺灣之歌</text>
  <rect x="175" y="158" width="18.6" height="14" rx="2" fill="#3B82F6"/>  <text x="199.6" y="169" font-size="11" fill="currentColor">3 首 (1.9%)</text>
  <rect x="175" y="175" width="29.5" height="14" rx="2" fill="#8B5CF6"/>  <text x="210.5" y="186" font-size="11" fill="currentColor">6 首 (3.1%)</text>
  <text x="163" y="220" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">大正唱歌</text>
  <rect x="175" y="202" width="111.5" height="14" rx="2" fill="#3B82F6"/>  <text x="292.5" y="213" font-size="11" fill="currentColor">18 首 (11.6%)</text>
  <rect x="175" y="219" width="462.8" height="14" rx="2" fill="#8B5CF6"/>  <text x="643.8" y="230" font-size="11" fill="currentColor">94 首 (48.2%)</text>
  <text x="163" y="264" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">一條慎三郎＋赤尾創作</text>
  <rect x="175" y="246" width="18.6" height="14" rx="2" fill="#3B82F6"/>  <text x="199.6" y="257" font-size="11" fill="currentColor">3 首 (1.9%)</text>
  <rect x="175" y="263" width="49.2" height="14" rx="2" fill="#8B5CF6"/>  <text x="230.2" y="274" font-size="11" fill="currentColor">10 首 (5.1%)</text>
  <text x="163" y="308" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">1915公學校唱歌集</text>
  <rect x="175" y="290" width="86.7" height="14" rx="2" fill="#3B82F6"/>  <text x="267.7" y="301" font-size="11" fill="currentColor">14 首 (9.0%)</text>
  <rect x="175" y="307" width="64.0" height="14" rx="2" fill="#8B5CF6"/>  <text x="245.0" y="318" font-size="11" fill="currentColor">13 首 (6.7%)</text>
  <text x="163" y="352" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">明治教科書</text>
  <rect x="175" y="334" width="154.8" height="14" rx="2" fill="#3B82F6"/>  <text x="335.8" y="345" font-size="11" fill="currentColor">25 首 (16.1%)</text>
  <rect x="175" y="351" width="118.2" height="14" rx="2" fill="#8B5CF6"/>  <text x="299.2" y="362" font-size="11" fill="currentColor">24 首 (12.3%)</text>
  <text x="163" y="396" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">西洋曲</text>
  <rect x="175" y="378" width="37.2" height="14" rx="2" fill="#3B82F6"/>  <text x="218.2" y="389" font-size="11" fill="currentColor">6 首 (3.9%)</text>
  <rect x="175" y="395" width="29.5" height="14" rx="2" fill="#8B5CF6"/>  <text x="210.5" y="406" font-size="11" fill="currentColor">6 首 (3.1%)</text>
  <text x="163" y="440" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">總督府他作</text>
  <rect x="175" y="422" width="173.4" height="14" rx="2" fill="#3B82F6"/>  <text x="354.4" y="433" font-size="11" fill="currentColor">28 首 (18.1%)</text>
  <rect x="175" y="439" width="123.1" height="14" rx="2" fill="#8B5CF6"/>  <text x="304.1" y="450" font-size="11" fill="currentColor">25 首 (12.8%)</text>
  <text x="163" y="484" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">待考</text>
  <rect x="175" y="466" width="167.2" height="14" rx="2" fill="#3B82F6"/>  <text x="348.2" y="477" font-size="11" fill="currentColor">27 首 (17.4%)</text>
  <rect x="175" y="483" width="68.9" height="14" rx="2" fill="#8B5CF6"/>  <text x="249.9" y="494" font-size="11" fill="currentColor">14 首 (7.2%)</text>
</svg>

### 各分類詳細統計表

| 曲源分類 | 《公學校唱歌》互斥主歸類 | 《公學校唱歌》多重來源 | 《教育所用》互斥主歸類 | 《教育所用》多重來源 | 兩書重複曲（31 筆） |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **文部省唱歌** | 51 (32.9%) | 52 (33.5%) | 28 (14.4%) | 28 (14.4%) | 15 (48.4%) |
| **1933/35年徵稿** | 21 (13.5%) | 21 (13.5%) | 6 (3.1%) | 6 (3.1%) | 6 (19.4%) |
| **1929臺灣之歌** | 3 (1.9%) | 3 (1.9%) | 6 (3.1%) | 6 (3.1%) | 2 (6.5%) |
| **大正唱歌** | 11 (7.1%) | 18 (11.6%) | 88 (45.1%) | 94 (48.2%) | 3 (9.7%) |
| **一條慎三郎＋赤尾創作** | 3 (1.9%) | 3 (1.9%) | 10 (5.1%) | 10 (5.1%) | 0 (0.0%) |
| **1915公學校唱歌集** | 2 (1.3%) | 14 (9.0%) | 2 (1.0%) | 13 (6.7%) | 2 (6.5%) |
| **明治教科書** | 9 (5.8%) | 25 (16.1%) | 14 (7.2%) | 24 (12.3%) | 1 (3.2%) |
| **西洋曲** | 2 (1.3%) | 6 (3.9%) | 3 (1.5%) | 6 (3.1%) | 0 (0.0%) |
| **總督府他作** | 26 (16.8%) | 28 (18.1%) | 24 (12.3%) | 25 (12.8%) | 2 (6.5%) |
| **待考** | 27 (17.4%) | 27 (17.4%) | 14 (7.2%) | 14 (7.2%) | 0 (0.0%) |

### 數據觀察

- **《公學校唱歌》偏向文部省官定骨幹與總督府懸賞徵稿**：文部省唱歌占 **33.5%**（52 首），1933/35 年總督府徵稿占 **13.5%**（21 首：普通科 16 首＋高等科 5 首），大正內地童謠僅占 **11.6%**（18 首）。
- **《教育所用 唱歌教材集》大量採用大正新童謠與在臺教諭創作**：大正唱歌涵蓋 **48.2%**（94 首，互斥主歸類 88 首／45.1%），遠高於文部省唱歌（28 首／14.4%）；此外並收錄 **10 首**一條慎三郎與赤尾寅吉作品（5.1%）及 **6 首** 1929《臺灣の歌》曲目（3.1%）。
- **兩書交集集中於共通核心教材**：31 筆重複曲中，文部省唱歌占 **15 筆（48.4%）**、1933/35 年徵稿占 **6 筆（19.4%）**、1929《臺灣の歌》占 **2 筆**（〈水牛〉、〈おまつり日〉）。

---

## 三、依學段拆解：低年級／高等科 vs 教育所學年／男女青年

將兩書按教學對象拆分為六個學段（不含卷首式日用）：《公學校唱歌》拆為**尋常科 1–4 年**（對應教育所學齡）、**尋常科 5–6 年**、**高等科 1–2 年**；《教育所用 唱歌教材集》拆為**1–4 學年（單元 1–4）**、**男女青年用（單元 5–7：男女青年、男子青年、女子青年）**、**國語夜學會（單元 8）**。

<svg viewBox="0 0 740 394" width="100%" role="img" aria-label="五大曲源分類 100% 堆疊比例圖" xmlns="http://www.w3.org/2000/svg" style="max-width:740px;font-family:-apple-system,BlinkMacSystemFont,'Noto Sans TC',sans-serif;">
  <text x="16" y="22" font-size="15" font-weight="700" fill="currentColor">分學段十大曲源比例：低／中年級、高等科 vs 教育所學年、男女青年（100% 堆疊）</text>
  <rect x="16" y="32" width="11" height="11" rx="2" fill="#2563EB"/><text x="32" y="42" font-size="11.5" fill="currentColor">文部省唱歌</text>
  <rect x="109.0" y="32" width="11" height="11" rx="2" fill="#D97706"/><text x="125.0" y="42" font-size="11.5" fill="currentColor">1933/35年徵稿</text>
  <rect x="263.0" y="32" width="11" height="11" rx="2" fill="#059669"/><text x="279.0" y="42" font-size="11.5" fill="currentColor">1929臺灣之歌</text>
  <rect x="392.6" y="32" width="11" height="11" rx="2" fill="#7C3AED"/><text x="408.6" y="42" font-size="11.5" fill="currentColor">大正唱歌</text>
  <rect x="473.40000000000003" y="32" width="11" height="11" rx="2" fill="#DC2626"/><text x="489.40000000000003" y="42" font-size="11.5" fill="currentColor">一條慎三郎＋赤尾創作</text>
  <rect x="16" y="52" width="11" height="11" rx="2" fill="#EA580C"/><text x="32" y="62" font-size="11.5" fill="currentColor">1915公學校唱歌集</text>
  <rect x="170.0" y="52" width="11" height="11" rx="2" fill="#0891B2"/><text x="186.0" y="62" font-size="11.5" fill="currentColor">明治教科書</text>
  <rect x="263.0" y="52" width="11" height="11" rx="2" fill="#DB2777"/><text x="279.0" y="62" font-size="11.5" fill="currentColor">西洋曲</text>
  <rect x="331.6" y="52" width="11" height="11" rx="2" fill="#65A30D"/><text x="347.6" y="62" font-size="11.5" fill="currentColor">總督府他作</text>
  <rect x="424.6" y="52" width="11" height="11" rx="2" fill="#94A3B8"/><text x="440.6" y="62" font-size="11.5" fill="currentColor">待考</text>
  <text x="183" y="107" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">公學校 尋常科 1–4年</text><text x="183" y="121" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 65</text>
  <rect x="195.0" y="94" width="221.8" height="30" fill="#2563EB"><title>公學校 尋常科 1–4年 — 文部省唱歌: 28 首 (43.1%)</title></rect>
  <text x="305.9" y="113" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">43.1%</text>
  <rect x="416.8" y="94" width="103.0" height="30" fill="#D97706"><title>公學校 尋常科 1–4年 — 1933/35年徵稿: 13 首 (20.0%)</title></rect>
  <text x="468.3" y="113" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">20.0%</text>
  <rect x="519.8" y="94" width="15.8" height="30" fill="#059669"><title>公學校 尋常科 1–4年 — 1929臺灣之歌: 2 首 (3.1%)</title></rect>
  <rect x="535.7" y="94" width="31.7" height="30" fill="#7C3AED"><title>公學校 尋常科 1–4年 — 大正唱歌: 4 首 (6.2%)</title></rect>
  <rect x="567.4" y="94" width="7.9" height="30" fill="#DC2626"><title>公學校 尋常科 1–4年 — 一條慎三郎＋赤尾創作: 1 首 (1.5%)</title></rect>
  <rect x="575.3" y="94" width="7.9" height="30" fill="#EA580C"><title>公學校 尋常科 1–4年 — 1915公學校唱歌集: 1 首 (1.5%)</title></rect>
  <rect x="583.2" y="94" width="7.9" height="30" fill="#0891B2"><title>公學校 尋常科 1–4年 — 明治教科書: 1 首 (1.5%)</title></rect>
  <rect x="591.2" y="94" width="118.8" height="30" fill="#65A30D"><title>公學校 尋常科 1–4年 — 總督府他作: 15 首 (23.1%)</title></rect>
  <text x="650.6" y="113" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">23.1%</text>
  <text x="183" y="153" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">公學校 尋常科 5–6年</text><text x="183" y="167" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 40</text>
  <rect x="195.0" y="140" width="218.9" height="30" fill="#2563EB"><title>公學校 尋常科 5–6年 — 文部省唱歌: 17 首 (42.5%)</title></rect>
  <text x="304.4" y="159" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">42.5%</text>
  <rect x="413.9" y="140" width="38.6" height="30" fill="#D97706"><title>公學校 尋常科 5–6年 — 1933/35年徵稿: 3 首 (7.5%)</title></rect>
  <rect x="452.5" y="140" width="38.6" height="30" fill="#7C3AED"><title>公學校 尋常科 5–6年 — 大正唱歌: 3 首 (7.5%)</title></rect>
  <rect x="491.1" y="140" width="25.8" height="30" fill="#DC2626"><title>公學校 尋常科 5–6年 — 一條慎三郎＋赤尾創作: 2 首 (5.0%)</title></rect>
  <rect x="516.9" y="140" width="12.9" height="30" fill="#EA580C"><title>公學校 尋常科 5–6年 — 1915公學校唱歌集: 1 首 (2.5%)</title></rect>
  <rect x="529.8" y="140" width="64.4" height="30" fill="#0891B2"><title>公學校 尋常科 5–6年 — 明治教科書: 5 首 (12.5%)</title></rect>
  <text x="561.9" y="159" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">12.5%</text>
  <rect x="594.1" y="140" width="115.9" height="30" fill="#65A30D"><title>公學校 尋常科 5–6年 — 總督府他作: 9 首 (22.5%)</title></rect>
  <text x="652.1" y="159" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">22.5%</text>
  <text x="183" y="199" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">公學校 高等科 1–2年</text><text x="183" y="213" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 50</text>
  <rect x="195.0" y="186" width="61.8" height="30" fill="#2563EB"><title>公學校 高等科 1–2年 — 文部省唱歌: 6 首 (12.0%)</title></rect>
  <text x="225.9" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">12.0%</text>
  <rect x="256.8" y="186" width="51.5" height="30" fill="#D97706"><title>公學校 高等科 1–2年 — 1933/35年徵稿: 5 首 (10.0%)</title></rect>
  <text x="282.6" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">10.0%</text>
  <rect x="308.3" y="186" width="10.3" height="30" fill="#059669"><title>公學校 高等科 1–2年 — 1929臺灣之歌: 1 首 (2.0%)</title></rect>
  <rect x="318.6" y="186" width="41.2" height="30" fill="#7C3AED"><title>公學校 高等科 1–2年 — 大正唱歌: 4 首 (8.0%)</title></rect>
  <text x="339.2" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">8.0%</text>
  <rect x="359.8" y="186" width="30.9" height="30" fill="#0891B2"><title>公學校 高等科 1–2年 — 明治教科書: 3 首 (6.0%)</title></rect>
  <rect x="390.7" y="186" width="20.6" height="30" fill="#DB2777"><title>公學校 高等科 1–2年 — 西洋曲: 2 首 (4.0%)</title></rect>
  <rect x="411.3" y="186" width="20.6" height="30" fill="#65A30D"><title>公學校 高等科 1–2年 — 總督府他作: 2 首 (4.0%)</title></rect>
  <rect x="431.9" y="186" width="278.1" height="30" fill="#94A3B8"><title>公學校 高等科 1–2年 — 待考: 27 首 (54.0%)</title></rect>
  <text x="571.0" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">54.0%</text>
  <text x="183" y="245" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">教育所 1–4學年</text><text x="183" y="259" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 128</text>
  <rect x="195.0" y="232" width="104.6" height="30" fill="#2563EB"><title>教育所 1–4學年 — 文部省唱歌: 26 首 (20.3%)</title></rect>
  <text x="247.3" y="251" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">20.3%</text>
  <rect x="299.6" y="232" width="24.1" height="30" fill="#D97706"><title>教育所 1–4學年 — 1933/35年徵稿: 6 首 (4.7%)</title></rect>
  <rect x="323.8" y="232" width="8.0" height="30" fill="#059669"><title>教育所 1–4學年 — 1929臺灣之歌: 2 首 (1.6%)</title></rect>
  <rect x="331.8" y="232" width="241.4" height="30" fill="#7C3AED"><title>教育所 1–4學年 — 大正唱歌: 60 首 (46.9%)</title></rect>
  <text x="452.5" y="251" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">46.9%</text>
  <rect x="573.2" y="232" width="8.0" height="30" fill="#DC2626"><title>教育所 1–4學年 — 一條慎三郎＋赤尾創作: 2 首 (1.6%)</title></rect>
  <rect x="581.2" y="232" width="8.0" height="30" fill="#EA580C"><title>教育所 1–4學年 — 1915公學校唱歌集: 2 首 (1.6%)</title></rect>
  <rect x="589.3" y="232" width="48.3" height="30" fill="#0891B2"><title>教育所 1–4學年 — 明治教科書: 12 首 (9.4%)</title></rect>
  <text x="613.4" y="251" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">9.4%</text>
  <rect x="637.6" y="232" width="28.2" height="30" fill="#65A30D"><title>教育所 1–4學年 — 總督府他作: 7 首 (5.5%)</title></rect>
  <rect x="665.7" y="232" width="44.3" height="30" fill="#94A3B8"><title>教育所 1–4學年 — 待考: 11 首 (8.6%)</title></rect>
  <text x="687.9" y="251" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">8.6%</text>
  <text x="183" y="291" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">教育所 男女青年用</text><text x="183" y="305" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 60</text>
  <rect x="195.0" y="278" width="17.2" height="30" fill="#2563EB"><title>教育所 男女青年用 — 文部省唱歌: 2 首 (3.3%)</title></rect>
  <rect x="212.2" y="278" width="34.3" height="30" fill="#059669"><title>教育所 男女青年用 — 1929臺灣之歌: 4 首 (6.7%)</title></rect>
  <rect x="246.5" y="278" width="240.3" height="30" fill="#7C3AED"><title>教育所 男女青年用 — 大正唱歌: 28 首 (46.7%)</title></rect>
  <text x="366.7" y="297" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">46.7%</text>
  <rect x="486.8" y="278" width="51.5" height="30" fill="#DC2626"><title>教育所 男女青年用 — 一條慎三郎＋赤尾創作: 6 首 (10.0%)</title></rect>
  <text x="512.6" y="297" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">10.0%</text>
  <rect x="538.3" y="278" width="17.2" height="30" fill="#0891B2"><title>教育所 男女青年用 — 明治教科書: 2 首 (3.3%)</title></rect>
  <rect x="555.5" y="278" width="25.8" height="30" fill="#DB2777"><title>教育所 男女青年用 — 西洋曲: 3 首 (5.0%)</title></rect>
  <rect x="581.2" y="278" width="103.0" height="30" fill="#65A30D"><title>教育所 男女青年用 — 總督府他作: 12 首 (20.0%)</title></rect>
  <text x="632.8" y="297" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">20.0%</text>
  <rect x="684.2" y="278" width="25.8" height="30" fill="#94A3B8"><title>教育所 男女青年用 — 待考: 3 首 (5.0%)</title></rect>
  <text x="183" y="337" text-anchor="end" font-size="12.5" font-weight="600" fill="currentColor">教育所 國語夜學會</text><text x="183" y="351" text-anchor="end" font-size="11" fill="currentColor" opacity="0.7">N = 7</text>
  <rect x="195.0" y="324" width="147.1" height="30" fill="#DC2626"><title>教育所 國語夜學會 — 一條慎三郎＋赤尾創作: 2 首 (28.6%)</title></rect>
  <text x="268.6" y="343" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">28.6%</text>
  <rect x="342.1" y="324" width="367.9" height="30" fill="#65A30D"><title>教育所 國語夜學會 — 總督府他作: 5 首 (71.4%)</title></rect>
  <text x="526.1" y="343" text-anchor="middle" font-size="11" font-weight="600" fill="#FFFFFF">71.4%</text>
</svg>

### 分學段曲源分布表（互斥主歸類）

| 學段 | 曲數 | 文部省 | 1933/35徵稿 | 1929臺灣之歌 | 大正唱歌 | 一條＋赤尾 | 1915唱歌集 | 明治教科書 | 西洋曲 | 總督府他作 | 待考 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **公學校 尋常科 1–4年** | 65 | 28 (43%) | 13 (20%) | 2 (3%) | 4 (6%) | 1 (2%) | 1 (2%) | 1 (2%) | — | 15 (23%) | — |
| **公學校 尋常科 5–6年** | 40 | 17 (42%) | 3 (8%) | — | 3 (8%) | 2 (5%) | 1 (2%) | 5 (12%) | — | 9 (22%) | — |
| **公學校 高等科 1–2年** | 50 | 6 (12%) | 5 (10%) | 1 (2%) | 4 (8%) | — | — | 3 (6%) | 2 (4%) | 2 (4%) | 27 (54%) |
| **教育所 1–4學年** | 128 | 26 (20%) | 6 (5%) | 2 (2%) | 60 (47%) | 2 (2%) | 2 (2%) | 12 (9%) | — | 7 (5%) | 11 (9%) |
| **教育所 男女青年用** | 60 | 2 (3%) | — | 4 (7%) | 28 (47%) | 6 (10%) | — | 2 (3%) | 3 (5%) | 12 (20%) | 3 (5%) |
| **教育所 國語夜學會** | 7 | — | — | — | — | 2 (29%) | — | — | — | 5 (71%) | — |

### 學段對比重點

- **學齡低中年級（公學校 1–4 年 vs 教育所 1–4 學年）**：兩者對應相同學齡，但選曲方向截然相反——公學校 1–4 年以**文部省唱歌（43%）＋總督府他作（25%）＋1933 徵稿（20%）**為骨幹，大正唱歌僅 6%；教育所 1–4 學年則以**大正唱歌（47%，60 首）**為主體，文部省唱歌降至 20%。
- **高等科（50 首）vs 教育所男女青年用（60 首）**：公學校高等科幾乎重新編寫（27 首待考＋5 首 1935 高等科徵稿，一條＋赤尾 0 首）；教育所男女青年用則幾乎不用文部省唱歌（僅 2 首／3%），轉而大量採用**大正唱歌（47%，28 首）**、**總督府他作（20%，12 首）**、**一條慎三郎＋赤尾寅吉創作（10%，6 首）**與 **1929《臺灣の歌》（7%，4 首）**。
- **國語夜學會（7 首）**：100% 為臺灣總督府與在臺教諭體系作品（總督府他作 5 首＋一條慎三郎／赤尾寅吉 2 首），文部省與大正童謠皆為 0。

### 跨學段重複曲目矩陣（31 筆重疊分布）

| 公學校學段 \ 教育所學段 | 1–4學年 | 男女青年用 | 國語夜學會 | 合計 |
| :--- | ---: | ---: | ---: | ---: |
| **公學校 尋常科 1–4年** | 27 | — | — | **27** |
| **公學校 尋常科 5–6年** | 1 | 1 | — | **2** |
| **公學校 高等科 1–2年** | — | 2 | — | **2** |
| **合計** | **28** | **3** | — | **31** |

---

## 四、八大教學功能與主題面向對比

為檢驗兩套教材在教學功能、音樂技巧與意識形態結構上的差異，依以下八項指標自動判定每首歌曲（可複選）：

1. **純童謠**：非愛國軍事、非歷史典故、非文語體讀本，以自然景物、動植物、童話、日常童趣為主題之口語兒歌／童謠。
2. **語文教學延伸（讀本聯動／文語體歌詞）**：標頭或說明明確載有《國語讀本》／《國民讀本》／御製／古歌等古典文獻聯動，或歌詞正文使用明確文語體語法。
3. **運動／遊戲／行進／體操／舞蹈類**：曲名或主題標記屬於運動會、體操、行進曲、遊戲歌或盆踊／舞蹈曲目。
4. **愛國教育類**：標註 `theme:imperial`、`theme:military` 或 `theme:ceremonial`（皇室、國家象徵、祝祭儀式、軍事愛國歌曲）。
5. **歷史類**：標註 `theme:history`（歷史人物、戰史、史蹟與歷史故事曲目）。
6. **團歌**：青年團、女子青年團、健兒、夜學會、校歌等組織動員與團體歌。
7. **音樂技巧（輪唱／合唱）**：具備二部輪唱、二部合唱、三部合唱／重音等多聲部編制之曲目。
8. **鄉土教育類**：歌詞或題目明確描寫臺灣風物、地名、物產、動植物或地方生活（含 1933／1935 臺灣題材懸賞徵稿）。

<svg viewBox="0 0 740 448" width="100%" role="img" aria-label="八大教學功能與主題面向比例對比" xmlns="http://www.w3.org/2000/svg" style="max-width:740px;font-family:-apple-system,BlinkMacSystemFont,'Noto Sans TC',sans-serif;">
  <text x="16" y="22" font-size="15" font-weight="700" fill="currentColor">八大教學功能與主題面向比例對比（全集，可複選）</text>
  <rect x="16" y="34" width="12" height="12" rx="2" fill="#3B82F6"/>
  <text x="34" y="44" font-size="12" fill="currentColor">《公學校唱歌》（N=155）</text>
  <rect x="210" y="34" width="12" height="12" rx="2" fill="#8B5CF6"/>
  <text x="228" y="44" font-size="12" fill="currentColor">《教育所用唱歌教材集》（不含式日用，N=195）</text>
  <line x1="185.0" y1="60" x2="185.0" y2="414" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="185.0" y="432" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">0%</text>
  <line x1="250.0" y1="60" x2="250.0" y2="414" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="250.0" y="432" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">10%</text>
  <line x1="315.0" y1="60" x2="315.0" y2="414" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="315.0" y="432" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">20%</text>
  <line x1="380.0" y1="60" x2="380.0" y2="414" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="380.0" y="432" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">30%</text>
  <line x1="445.0" y1="60" x2="445.0" y2="414" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="445.0" y="432" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">40%</text>
  <line x1="510.0" y1="60" x2="510.0" y2="414" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="510.0" y="432" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">50%</text>
  <line x1="575.0" y1="60" x2="575.0" y2="414" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="575.0" y="432" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">60%</text>
  <line x1="640.0" y1="60" x2="640.0" y2="414" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="3,3"/>
  <text x="640.0" y="432" text-anchor="middle" font-size="11" fill="currentColor" opacity="0.7">70%</text>
  <text x="173" y="88" text-anchor="end" font-size="12" font-weight="600" fill="currentColor">純童謠</text>
  <rect x="185" y="70" width="268.4" height="14" rx="2" fill="#3B82F6"/>  <text x="459.4" y="81" font-size="11" fill="currentColor">64 首 (41.3%)</text>
  <rect x="185" y="87" width="386.7" height="14" rx="2" fill="#8B5CF6"/>  <text x="577.7" y="98" font-size="11" fill="currentColor">116 首 (59.5%)</text>
  <text x="173" y="132" text-anchor="end" font-size="12" font-weight="600" fill="currentColor">語文教學延伸</text>
  <rect x="185" y="114" width="297.7" height="14" rx="2" fill="#3B82F6"/>  <text x="488.7" y="125" font-size="11" fill="currentColor">71 首 (45.8%)</text>
  <rect x="185" y="131" width="123.3" height="14" rx="2" fill="#8B5CF6"/>  <text x="314.3" y="142" font-size="11" fill="currentColor">37 首 (19.0%)</text>
  <text x="173" y="176" text-anchor="end" font-size="12" font-weight="600" fill="currentColor">運動／遊戲類</text>
  <rect x="185" y="158" width="16.8" height="14" rx="2" fill="#3B82F6"/>  <text x="207.8" y="169" font-size="11" fill="currentColor">4 首 (2.6%)</text>
  <rect x="185" y="175" width="73.3" height="14" rx="2" fill="#8B5CF6"/>  <text x="264.3" y="186" font-size="11" fill="currentColor">22 首 (11.3%)</text>
  <text x="173" y="220" text-anchor="end" font-size="12" font-weight="600" fill="currentColor">愛國教育類</text>
  <rect x="185" y="202" width="117.4" height="14" rx="2" fill="#3B82F6"/>  <text x="308.4" y="213" font-size="11" fill="currentColor">28 首 (18.1%)</text>
  <rect x="185" y="219" width="106.7" height="14" rx="2" fill="#8B5CF6"/>  <text x="297.7" y="230" font-size="11" fill="currentColor">32 首 (16.4%)</text>
  <text x="173" y="264" text-anchor="end" font-size="12" font-weight="600" fill="currentColor">歷史類</text>
  <rect x="185" y="246" width="46.1" height="14" rx="2" fill="#3B82F6"/>  <text x="237.1" y="257" font-size="11" fill="currentColor">11 首 (7.1%)</text>
  <rect x="185" y="263" width="3.3" height="14" rx="2" fill="#8B5CF6"/>  <text x="194.3" y="274" font-size="11" fill="currentColor">1 首 (0.5%)</text>
  <text x="173" y="308" text-anchor="end" font-size="12" font-weight="600" fill="currentColor">團歌</text>
  <rect x="185" y="290" width="4.2" height="14" rx="2" fill="#3B82F6"/>  <text x="195.2" y="301" font-size="11" fill="currentColor">1 首 (0.6%)</text>
  <rect x="185" y="307" width="33.3" height="14" rx="2" fill="#8B5CF6"/>  <text x="224.3" y="318" font-size="11" fill="currentColor">10 首 (5.1%)</text>
  <text x="173" y="352" text-anchor="end" font-size="12" font-weight="600" fill="currentColor">音樂技巧（輪唱／合唱）</text>
  <rect x="185" y="334" width="58.7" height="14" rx="2" fill="#3B82F6"/>  <text x="249.7" y="345" font-size="11" fill="currentColor">14 首 (9.0%)</text>
  <rect x="185" y="351" width="6.7" height="14" rx="2" fill="#8B5CF6"/>  <text x="197.7" y="362" font-size="11" fill="currentColor">2 首 (1.0%)</text>
  <text x="173" y="396" text-anchor="end" font-size="12" font-weight="600" fill="currentColor">鄉土教育類</text>
  <rect x="185" y="378" width="134.2" height="14" rx="2" fill="#3B82F6"/>  <text x="325.2" y="389" font-size="11" fill="currentColor">32 首 (20.6%)</text>
  <rect x="185" y="395" width="113.3" height="14" rx="2" fill="#8B5CF6"/>  <text x="304.3" y="406" font-size="11" fill="currentColor">34 首 (17.4%)</text>
</svg>

| 教材／學段 | 曲數 | 純童謠 | 語文延伸 | 運動遊戲 | 愛國教育 | 歷史 | 團歌 | 輪唱合唱 | 鄉土教育 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **《公學校唱歌》全集** | 155 | 64 (41.3%) | 71 (45.8%) | 4 (2.6%) | 28 (18.1%) | 11 (7.1%) | 1 (0.6%) | 14 (9.0%) | 32 (20.6%) |
| **《教育所用》全集** | 195 | 116 (59.5%) | 37 (19.0%) | 22 (11.3%) | 32 (16.4%) | 1 (0.5%) | 10 (5.1%) | 2 (1.0%) | 34 (17.4%) |
| **公學校 尋常科 1–4年** | 65 | 38 (58.5%) | 15 (23.1%) | 3 (4.6%) | 6 (9.2%) | 1 (1.5%) | — | — | 18 (27.7%) |
| **公學校 尋常科 5–6年** | 40 | 11 (27.5%) | 24 (60.0%) | — | 11 (27.5%) | 7 (17.5%) | — | 3 (7.5%) | 6 (15.0%) |
| **公學校 高等科 1–2年** | 50 | 15 (30.0%) | 32 (64.0%) | 1 (2.0%) | 11 (22.0%) | 3 (6.0%) | 1 (2.0%) | 11 (22.0%) | 8 (16.0%) |
| **教育所 1–4學年** | 128 | 89 (69.5%) | 11 (8.6%) | 13 (10.2%) | 10 (7.8%) | — | — | 2 (1.6%) | 12 (9.4%) |
| **教育所 男女青年用** | 60 | 23 (38.3%) | 25 (41.7%) | 9 (15.0%) | 22 (36.7%) | 1 (1.7%) | 9 (15.0%) | — | 19 (31.7%) |
| **教育所 國語夜學會** | 7 | 4 (57.1%) | 1 (14.3%) | — | — | — | 1 (14.3%) | — | 3 (42.9%) |

### 教學功能差異觀察

- **純童謠與語文延伸的結構反轉**：《教育所用》（不含式日用）純童謠高達 **116 首（59.5%）**（1–4 學年達 69.5%），語文延伸僅 **37 首（19.0%）**；反觀《公學校唱歌》隨年級強化語文延伸（尋常科 5–6 年 60.0%、高等科 64.0%），純童謠在 5–6 年降至 27.5%。
- **音樂技巧（輪唱／合唱）vs 運動遊戲與團歌**：《公學校唱歌》高度重視多聲部音樂訓練（輪唱／合唱 **14 首／9.0%**，高等科高達 **22.0%**），但運動遊戲僅 4 首、團歌僅 1 首；《教育所用》幾乎不練多聲部（輪唱／合唱僅 **2 首／1.0%**，男女青年用 0 首），改以運動／遊戲／盆踊（**22 首／11.3%**）與青年團／夜學會團歌（**10 首／5.1%**，男女青年用占 15.0%）為主。
- **歷史清零與鄉土教育學段倒掛**：《公學校唱歌》歷史類 **11 首（7.1%）**、鄉土教育集中於低中年級 1–4 年；《教育所用》歷史類僅 **1 首（0.5%）**，鄉土教育反而在低年級偏低，到了**男女青年用**與**國語夜學會**才大幅拉高。
- **愛國教育結構**：兩書總比例接近（18.1% vs 16.4%），但《公學校唱歌》結合歷史典故分布於高年級與高等科，《教育所用》則高度集中於**男女青年用（36.7%，22 首）**。

---

## 五、兩書重複曲目完整清單（共 31 筆／30 組同曲）

| # | 《教育所用》曲名 | 《公學校唱歌》曲名 | 主歸類 |
| ---: | :--- | :--- | :--- |
| 1 | [日の丸の旗](../../kyoyusho_shoka_1935/1_01_hinomaru_no_hata/index.md) | [ヒノマル ノ ハタ（日之丸旗）](../../kogakko_shoka/grade_1/1_hinomaru_no_hata/index.md) | 文部省唱歌 |
| 2 | [はと](../../kyoyusho_shoka_1935/1_03_hato/index.md) | [ハト（鴿子）](../../kogakko_shoka/grade_1/2_hato/index.md) | 文部省唱歌 |
| 3 | [夕立やんだ](../../kyoyusho_shoka_1935/1_13_yudachi_yanda/index.md) | [ユフダチ ヤンダ（西北雨停了）](../../kogakko_shoka/grade_1/4_yudachi_yanda/index.md) | 1933/35年徵稿 |
| 4 | [かたつむり](../../kyoyusho_shoka_1935/1_15_katatsumuri/index.md) | [カタツムリ（蝸牛）](../../kogakko_shoka/grade_1/6_katatsumuri/index.md) | 文部省唱歌 |
| 5 | [ひよこ](../../kyoyusho_shoka_1935/1_16_hiyoko/index.md) | [ヒヨコ（小雞）](../../kogakko_shoka/grade_1/5_hiyoko/index.md) | 文部省唱歌 |
| 6 | [つき](../../kyoyusho_shoka_1935/1_17_tsuki/index.md) | [ツキ（月亮）](../../kogakko_shoka/grade_1/7_tsuki/index.md) | 文部省唱歌 |
| 7 | [めじろのこ](../../kyoyusho_shoka_1935/1_27_mejiro_no_ko/index.md) | [メジロ ノ コ（綠繡眼之子）](../../kogakko_shoka/grade_1/3_mejiro_no_ko/index.md) | 1933/35年徵稿 |
| 8 | [じやんけんぽん](../../kyoyusho_shoka_1935/2_07_janken/index.md) | [ジヤンケン（猜拳）](../../kogakko_shoka/grade_1/9_janken/index.md) | 1933/35年徵稿 |
| 9 | [いぬ](../../kyoyusho_shoka_1935/2_10_inu/index.md) | [イヌ（小狗）](../../kogakko_shoka/grade_1/14_inu/index.md) | 文部省唱歌 |
| 10 | [水牛](../../kyoyusho_shoka_1935/2_11_suigyu/index.md) | [スヰギウ（水牛）](../../kogakko_shoka/grade_2/6_suigyu/index.md) | 1929臺灣之歌 |
| 11 | [ひかうき](../../kyoyusho_shoka_1935/2_12_hikoki/index.md) | [ヒカウキ（飛機）](../../kogakko_shoka/grade_1/12_hikoki/index.md) | 大正唱歌 |
| 12 | [人形](../../kyoyusho_shoka_1935/2_14_ningyo/index.md) | [ニンギヤウ（人偶）](../../kogakko_shoka/grade_1/10_ningyo/index.md) | 文部省唱歌 |
| 13 | [夕立](../../kyoyusho_shoka_1935/2_16_yudachi/index.md) | [夕立](../../kogakko_shoka/grade_4/7_yudachi/index.md) | 1915公學校唱歌集 |
| 14 | [こすずめ](../../kyoyusho_shoka_1935/2_23_kosuzume/index.md) | [コスズメ（小麻雀）](../../kogakko_shoka/grade_1/13_kosuzume/index.md) | 1933/35年徵稿 |
| 15 | [木の葉](../../kyoyusho_shoka_1935/2_27_ki_no_ha/index.md) | [キ ノ ハ（樹葉）](../../kogakko_shoka/grade_1/8_ki_no_ha/index.md) | 文部省唱歌 |
| 16 | [春が來た](../../kyoyusho_shoka_1935/3_01_haru_ga_kita/index.md) | [はる が きた（春が來た）](../../kogakko_shoka/grade_2/15_haru_ga_kita/index.md) | 文部省唱歌 |
| 17 | [浦島太郎](../../kyoyusho_shoka_1935/3_09_urashima_taro/index.md) | [うらしまたらう（浦島太郎）](../../kogakko_shoka/grade_2/12_urashimataro/index.md) | 文部省唱歌 |
| 18 | [運動會](../../kyoyusho_shoka_1935/3_10_undokai/index.md) | [うんどうくわい（運動會）](../../kogakko_shoka/grade_3/10_undokai/index.md) | 1915公學校唱歌集 |
| 19 | [おまつり日](../../kyoyusho_shoka_1935/3_20_omatsuribi/index.md) | [おまつり日（祭典之日）](../../kogakko_shoka/grade_3/8_omatsuribi/index.md) | 1929臺灣之歌 |
| 20 | [桃太郎](../../kyoyusho_shoka_1935/3_21_momotaro/index.md) | [モモタラウ（桃太郎）](../../kogakko_shoka/grade_1/15_momotaro/index.md) | 文部省唱歌 |
| 21 | [ラヂオ](../../kyoyusho_shoka_1935/3_29_rajio/index.md) | [ラヂオ（ラジオ）](../../kogakko_shoka/grade_2/11_rajio/index.md) | 總督府他作 |
| 22 | [臺車](../../kyoyusho_shoka_1935/4_03_daisha/index.md) | [だいしゃ（台車）](../../kogakko_shoka/grade_3/2_daisha/index.md) | 1933/35年徵稿 |
| 23 | [日の丸の旗](../../kyoyusho_shoka_1935/4_08_hinomaru_no_hata/index.md) | [ヒノマル ノ ハタ（日之丸旗）](../../kogakko_shoka/grade_1/1_hinomaru_no_hata/index.md) | 文部省唱歌 |
| 24 | [かかし](../../kyoyusho_shoka_1935/4_16_kakashi/index.md) | [カカシ（案山子）](../../kogakko_shoka/grade_2/9_kakashi/index.md) | 文部省唱歌 |
| 25 | [白さぎ](../../kyoyusho_shoka_1935/4_23_shirasagi/index.md) | [白さぎ（白鷺鷥）](../../kogakko_shoka/grade_3/15_shirasagi/index.md) | 1933/35年徵稿 |
| 26 | [すみやき](../../kyoyusho_shoka_1935/4_26_sumiyaki/index.md) | [すみやき（燒炭）](../../kogakko_shoka/grade_3/14_sumiyaki/index.md) | 總督府他作 |
| 27 | [大日本](../../kyoyusho_shoka_1935/4_33_dainippon/index.md) | [大日本](../../kogakko_shoka/grade_3/12_dainippon/index.md) | 文部省唱歌 |
| 28 | [何事も精神](../../kyoyusho_shoka_1935/4_34_nanigoto_mo_seishin/index.md) | [何事も精神](../../kogakko_shoka/grade_6/14_nanigoto_mo_seishin/index.md) | 文部省唱歌 |
| 29 | [樂しき我が家](../../kyoyusho_shoka_1935/5_09_tanoshiki_wagaya/index.md) | [樂しき我が家](../../kogakko_shoka/grade_6/15_tanoshiki_wagaya/index.md) | 明治教科書 |
| 30 | [青年の歌](../../kyoyusho_shoka_1935/6_01_seinen_no_uta/index.md) | [青年の歌](../../kogakko_shoka/koto_1/23_seinen_no_uta/index.md) | 大正唱歌 |
| 31 | [子守唄](../../kyoyusho_shoka_1935/7_08_komoriuta/index.md) | [子守歌](../../kogakko_shoka/koto_1/20_komoriuta/index.md) | 大正唱歌 |

---

## 六、特定曲源與分類曲目對照

### 1. 一條慎三郎＋赤尾寅吉創作

- **《公學校唱歌》（3 首）**：[夕立](../../kogakko_shoka/grade_4/7_yudachi/index.md)、[農商工](../../kogakko_shoka/grade_5/9_no_sho_ko/index.md)、[六氏先生](../../kogakko_shoka/grade_5/18_rokushi_sensei/index.md)
- **《教育所用 唱歌教材集》（10 首）**：[人形](../../kyoyusho_shoka_1935/1_29_ningyo/index.md)、[臺車のをぢさん](../../kyoyusho_shoka_1935/3_25_daisha_no_ojisan/index.md)、[農村の歌](../../kyoyusho_shoka_1935/5_08_noson_no_uta/index.md)、[南の風](../../kyoyusho_shoka_1935/5_16_minami_no_kaze/index.md)、[南國健兒](../../kyoyusho_shoka_1935/6_07_nangoku_kenji/index.md)、[食前の反省](../../kyoyusho_shoka_1935/7_07_shokuzen_no_hansei/index.md)、[エンヤラヤ節](../../kyoyusho_shoka_1935/7_20_enyaraya_bushi/index.md)、[蕃山踊の歌](../../kyoyusho_shoka_1935/7_21_banzan_odori_no_uta/index.md)、[國語おぼえて](../../kyoyusho_shoka_1935/8_01_kokugo_oboete/index.md)、[國語夜學會の歌](../../kyoyusho_shoka_1935/8_07_kokugo_yagakukai_no_uta/index.md)

### 2. 1929《臺灣の歌》

- **《公學校唱歌》（3 首）**：[スヰギウ（水牛）](../../kogakko_shoka/grade_2/6_suigyu/index.md)、[おまつり日（祭典之日）](../../kogakko_shoka/grade_3/8_omatsuribi/index.md)、[臺灣の歌](../../kogakko_shoka/koto_2/25_taiwan_no_uta/index.md)
- **《教育所用 唱歌教材集》（6 首）**：[水牛](../../kyoyusho_shoka_1935/2_11_suigyu/index.md)、[おまつり日](../../kyoyusho_shoka_1935/3_20_omatsuribi/index.md)、[これぞ臺灣](../../kyoyusho_shoka_1935/5_15_korezo_taiwan/index.md)、[常夏の島](../../kyoyusho_shoka_1935/6_12_tokonatsu_no_shima/index.md)、[臺灣行進歌](../../kyoyusho_shoka_1935/6_14_taiwan_koshinka/index.md)、[島の唄](../../kyoyusho_shoka_1935/7_22_shima_no_uta/index.md)

### 3. 1915 年《公學校唱歌集》承襲曲（多重來源完整清單）

- **《公學校唱歌》（14 首）**：[ヒノマル ノ ハタ（日之丸旗）](../../kogakko_shoka/grade_1/1_hinomaru_no_hata/index.md)、[ツキ（月亮）](../../kogakko_shoka/grade_1/7_tsuki/index.md)、[ニンギヤウ（人偶）](../../kogakko_shoka/grade_1/10_ningyo/index.md)、[イヌ（小狗）](../../kogakko_shoka/grade_1/14_inu/index.md)、[フジサン（富士山）](../../kogakko_shoka/grade_2/8_fujisan/index.md)、[うんどうくわい（運動會）](../../kogakko_shoka/grade_3/10_undokai/index.md)、[きしゃ（火車）](../../kogakko_shoka/grade_3/11_kisha/index.md)、[夕立](../../kogakko_shoka/grade_4/7_yudachi/index.md)、[漁船](../../kogakko_shoka/grade_4/8_gyosen/index.md)、[金剛石・水はうつは](../../kogakko_shoka/grade_5/1_kongoseki_mizu_wa_utsuwa/index.md)、[農商工](../../kogakko_shoka/grade_5/9_no_sho_ko/index.md)、[六氏先生](../../kogakko_shoka/grade_5/18_rokushi_sensei/index.md)、[明治天皇御製](../../kogakko_shoka/grade_6/1_meiji_tenno_gyosei/index.md)、[にぎみたま](../../kogakko_shoka/grade_6/11_nigimitama/index.md)
- **《教育所用 唱歌教材集》（13 首）**：[日の丸の旗](../../kyoyusho_shoka_1935/1_01_hinomaru_no_hata/index.md)、[つき](../../kyoyusho_shoka_1935/1_17_tsuki/index.md)、[人形](../../kyoyusho_shoka_1935/1_29_ningyo/index.md)、[いぬ](../../kyoyusho_shoka_1935/2_10_inu/index.md)、[人形](../../kyoyusho_shoka_1935/2_14_ningyo/index.md)、[時計の歌](../../kyoyusho_shoka_1935/2_15_tokei_no_uta/index.md)、[夕立](../../kyoyusho_shoka_1935/2_16_yudachi/index.md)、[運動會](../../kyoyusho_shoka_1935/3_10_undokai/index.md)、[花咲爺](../../kyoyusho_shoka_1935/3_22_hanasaka_jijii/index.md)、[親の恩](../../kyoyusho_shoka_1935/3_30_oya_no_on/index.md)、[日の丸の旗](../../kyoyusho_shoka_1935/4_08_hinomaru_no_hata/index.md)、[港](../../kyoyusho_shoka_1935/4_15_minato/index.md)、[數へ歌](../../kyoyusho_shoka_1935/4_35_kazoeuta/index.md)

### 4. 運動／遊戲／行進／體操／舞蹈類曲目清單

- **《公學校唱歌》（4 首）**：[ジヤンケン（猜拳）](../../kogakko_shoka/grade_1/9_janken/index.md)、[うんどうくわい（運動會）](../../kogakko_shoka/grade_3/10_undokai/index.md)、[お手玉](../../kogakko_shoka/grade_4/2_otedama/index.md)、[水泳](../../kogakko_shoka/koto_1/7_suiei/index.md)
- **《教育所用 唱歌教材集》（22 首）**：[水遊び](../../kyoyusho_shoka_1935/1_05_mizuasobi/index.md)、[渦卷行進](../../kyoyusho_shoka_1935/1_30_uzumaki_koshin/index.md)、[じやんけんぽん](../../kyoyusho_shoka_1935/2_07_janken/index.md)、[しやぼん玉](../../kyoyusho_shoka_1935/2_08_shabondama/index.md)、[雀をどり](../../kyoyusho_shoka_1935/2_20_suzume_odori/index.md)、[おじぎ](../../kyoyusho_shoka_1935/2_29_ojigi/index.md)、[十字行進](../../kyoyusho_shoka_1935/2_30_juji_koshin/index.md)、[めくら鬼](../../kyoyusho_shoka_1935/3_05_mekura_oni/index.md)、[運動會](../../kyoyusho_shoka_1935/3_10_undokai/index.md)、[相撲とり人形](../../kyoyusho_shoka_1935/3_16_sumotori_ningyo/index.md)、[臺灣少年行進曲](../../kyoyusho_shoka_1935/4_13_taiwan_shonen_koshinkyoku/index.md)、[綱引](../../kyoyusho_shoka_1935/4_18_tsunahiki/index.md)、[ラヂオ體操 伴奏曲](../../kyoyusho_shoka_1935/4_36_rajio_taiso_bansokyoku/index.md)、[ラヂオ體操の歌](../../kyoyusho_shoka_1935/5_10_rajio_taiso_no_uta/index.md)、[豐年踊](../../kyoyusho_shoka_1935/5_18_honen_odori/index.md)、[日の丸音頭](../../kyoyusho_shoka_1935/5_19_hinomaru_ondo/index.md)、[青年團行進歌](../../kyoyusho_shoka_1935/6_05_seinendan_koshinka/index.md)、[進め健兒](../../kyoyusho_shoka_1935/6_06_susume_kenji/index.md)、[臺灣行進歌](../../kyoyusho_shoka_1935/6_14_taiwan_koshinka/index.md)、[大日本行進曲](../../kyoyusho_shoka_1935/6_15_dainippon_koshinkyoku/index.md)、[さつき踊](../../kyoyusho_shoka_1935/7_16_satsuki_odori/index.md)、[蕃山踊の歌](../../kyoyusho_shoka_1935/7_21_banzan_odori_no_uta/index.md)

### 5. 歷史類曲目清單（`theme:history`）

- **《公學校唱歌》（11 首）**：[櫻井の訣別](../../kogakko_shoka/grade_4/9_sakurai_no_ketsubetsu/index.md)、[鄭成功](../../kogakko_shoka/grade_5/10_teiseiko/index.md)、[赤嵌城](../../kogakko_shoka/grade_5/12_sekikanjo/index.md)、[六氏先生](../../kogakko_shoka/grade_5/18_rokushi_sensei/index.md)、[廣瀨中佐](../../kogakko_shoka/grade_5/19_hirose_chusa/index.md)、[明治天皇御製](../../kogakko_shoka/grade_6/1_meiji_tenno_gyosei/index.md)、[水師營の會見](../../kogakko_shoka/grade_6/12_suishiei_no_kaiken/index.md)、[天照大神](../../kogakko_shoka/grade_6/16_amaterasu_omikami/index.md)、[去年今夜](../../kogakko_shoka/koto_1/14_kyonen_konya/index.md)、[紫式部](../../kogakko_shoka/koto_1/15_murasaki_shikibu/index.md)、[滿洲の野](../../kogakko_shoka/koto_1/17_manshu_no_no/index.md)
- **《教育所用 唱歌教材集》（1 首）**：[帝國青年の歌](../../kyoyusho_shoka_1935/6_16_teikoku_seinen_no_uta/index.md)

### 6. 團歌清單

- **《公學校唱歌》（1 首）**：[青年の歌](../../kogakko_shoka/koto_1/23_seinen_no_uta/index.md)
- **《教育所用 唱歌教材集》（10 首）**：[青年の歌](../../kyoyusho_shoka_1935/6_01_seinen_no_uta/index.md)、[日本青年の歌](../../kyoyusho_shoka_1935/6_02_nihon_seinen_no_uta/index.md)、[臺灣青年歌](../../kyoyusho_shoka_1935/6_03_taiwan_seinen_ka/index.md)、[青年團行進歌](../../kyoyusho_shoka_1935/6_05_seinendan_koshinka/index.md)、[進め健兒](../../kyoyusho_shoka_1935/6_06_susume_kenji/index.md)、[南國健兒](../../kyoyusho_shoka_1935/6_07_nangoku_kenji/index.md)、[帝國青年の歌](../../kyoyusho_shoka_1935/6_16_teikoku_seinen_no_uta/index.md)、[女子青年團歌](../../kyoyusho_shoka_1935/7_03_joshi_seinendanka/index.md)、[臺灣女子青年團歌](../../kyoyusho_shoka_1935/7_04_taiwan_joshi_seinendanka/index.md)、[國語夜學會の歌](../../kyoyusho_shoka_1935/8_07_kokugo_yagakukai_no_uta/index.md)

### 7. 音樂技巧（輪唱／合唱）清單

- **《公學校唱歌》（14 首）**：[船子](../../kogakko_shoka/grade_5/17_funako/index.md)、[雨上り](../../kogakko_shoka/grade_6/5_ameagari/index.md)、[曉景](../../kogakko_shoka/grade_6/17_gyokei/index.md)、[鐘が鳴る](../../kogakko_shoka/koto_1/8_kane_ga_naru/index.md)、[駒の蹄](../../kogakko_shoka/koto_1/16_koma_no_hizume/index.md)、[御代の榮](../../kogakko_shoka/koto_1/18_miyo_no_sakae/index.md)、[朝風](../../kogakko_shoka/koto_1/24_asakaze/index.md)、[羽衣](../../kogakko_shoka/koto_2/2_hagoromo/index.md)、[落日](../../kogakko_shoka/koto_2/5_rakujitsu/index.md)、[夕立そゝぐ](../../kogakko_shoka/koto_2/7_yudachi_sosogu/index.md)、[蓑虫](../../kogakko_shoka/koto_2/12_minomushi/index.md)、[菊](../../kogakko_shoka/koto_2/17_kiku/index.md)、[川](../../kogakko_shoka/koto_2/18_kawa/index.md)、[高嶺](../../kogakko_shoka/koto_2/24_takane/index.md)
- **《教育所用 唱歌教材集》（2 首）**：[せみ](../../kyoyusho_shoka_1935/3_11_semi/index.md)、[春の風](../../kyoyusho_shoka_1935/4_31_haru_no_kaze/index.md)

