(function () {
  var VARIANT_MAP = {
    "臺":"台","櫻":"桜","國":"国","學":"学","廣":"広","澤":"沢","龜":"亀",
    "樂":"楽","鐵":"鉄","繪":"絵","邊":"辺","兒":"児","實":"実","萬":"万",
    "寶":"宝","聲":"声","歲":"歳","會":"会","體":"体","舊":"旧","歸":"帰",
    "讀":"読","賣":"売","寫":"写","圖":"図","壽":"寿","靜":"静","龍":"竜",
    "濱":"浜","淺":"浅","滿":"満","總":"総","繼":"継","續":"続","經":"経",
    "綠":"緑","絲":"糸","縣":"県","榮":"栄","藥":"薬","藏":"蔵","蟲":"虫",
    "螢":"蛍","蟬":"蝉","點":"点","黑":"黒","齊":"斉","齋":"斎","辨":"弁",
    "辭":"辞","豐":"豊","雙":"双","雜":"雑","靈":"霊","靑":"青","圓":"円",
    "當":"当","戰":"戦","數":"数","斷":"断","晝":"昼","曉":"暁","條":"条",
    "樣":"様","氣":"気","溫":"温","燈":"灯","燒":"焼","營":"営","獨":"独",
    "獸":"獣","獻":"献","發":"発","眞":"真","碎":"砕","禮":"礼","稻":"稲",
    "穗":"穂","穩":"穏","窗":"窓","粹":"粋","聽":"聴","肅":"粛","腦":"脳",
    "與":"与","藝":"芸","號":"号","觀":"観","覺":"覚","覽":"覧","譯":"訳",
    "變":"変","讚":"賛","貳":"弐","轉":"転","輕":"軽","遞":"逓","遲":"遅",
    "鄉":"郷","醉":"酔","釋":"釈","鑛":"鉱","錢":"銭","錄":"録","鎭":"鎮",
    "關":"関","險":"険","隱":"隠","顏":"顔","餘":"余","驛":"駅","驅":"駆",
    "驗":"験","髮":"髪","麥":"麦","黃":"黄","默":"黙","齒":"歯","來":"来",
    "傳":"伝","價":"価","兩":"両","劍":"剣","勸":"勧","勞":"労","勵":"励",
    "區":"区","醫":"医","卷":"巻","參":"参","敘":"叙","嚴":"厳","圍":"囲",
    "壓":"圧","鹽":"塩","壯":"壮","壹":"壱","奧":"奥","獎":"奨","孃":"嬢",
    "對":"対","專":"専","將":"将","屆":"届","屬":"属","峽":"峡","峯":"峰",
    "嶽":"岳","巖":"岩","帶":"帯","廳":"庁","廢":"廃","彈":"弾","徑":"径",
    "從":"従","德":"徳","應":"応","懷":"懐","戀":"恋","戲":"戯","拂":"払",
    "拔":"抜","拜":"拝","據":"拠","擴":"拡","攝":"摂","收":"収","殘":"残",
    "殼":"殻","每":"毎","濟":"済","瀧":"滝","灣":"湾","爲":"為","疊":"畳",
    "畫":"画","盡":"尽","稱":"称","繩":"縄","纖":"繊","罐":"缶","處":"処",
    "衞":"衛","裝":"装","觸":"触","譽":"誉","讓":"譲","豫":"予","贊":"賛",
    "踐":"践","遙":"遥","鄰":"隣","鑄":"鋳","顯":"顕","類":"類","鷄":"鶏",
    "ゑ":"え","ゐ":"い","を":"お"
  };

  function normalize(str) {
    if (!str) return "";
    var s = str.normalize("NFKC").toLowerCase();
    var out = "";
    for (var i = 0; i < s.length; i++) {
      var code = s.charCodeAt(i);
      var ch = (code >= 0x30A1 && code <= 0x30F6)
        ? String.fromCharCode(code - 0x60)
        : s[i];
      out += VARIANT_MAP[ch] || ch;
    }
    return out
      .replace(/ー/g, "")
      .replace(/[\s\-_/／・、，。,.()（）「」『』【】〜～!！?？:：;；]+/g, " ")
      .trim();
  }

  function esc(s) {
    return String(s || "").replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  var resolvedSiteRoot = null;

  function getBaseUrl(rootEl) {
    if (resolvedSiteRoot) return resolvedSiteRoot;
    var raw = (rootEl && rootEl.getAttribute("data-base-url")) || ".";
    if (raw === ".") {
      resolvedSiteRoot = new URL("./", window.location.href).href;
    } else {
      if (!raw.endsWith("/")) raw += "/";
      resolvedSiteRoot = new URL(raw, window.location.href).href;
    }
    return resolvedSiteRoot;
  }

  var cachedData = null;
  var loadingPromise = null;
  var colMap = {};

  function loadData(baseHref) {
    if (cachedData) return Promise.resolve(cachedData);
    if (loadingPromise) return loadingPromise;
    var url = new URL("data/song_search.json", baseHref).href;
    loadingPromise = fetch(url)
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .then(function (data) {
        cachedData = data;
        colMap = {};
        if (data.collections) {
          for (var i = 0; i < data.collections.length; i++) {
            colMap[data.collections[i].id] = data.collections[i];
          }
        }
        return data;
      })
      .catch(function (err) {
        loadingPromise = null;
        throw err;
      });
    return loadingPromise;
  }

  function closeSearch() {
    var toggle = document.getElementById("__search");
    if (toggle) toggle.checked = false;
  }

  function initSmartSearchBar() {
    var root = document.querySelector("[data-reshoka-search]");
    if (!root) return;

    // Update base URL dynamically on instant navigation
    var baseHref = getBaseUrl(root);
    root.__reshokaBaseHref = baseHref;

    if (root.dataset.reshokaReady === "true") {
      closeSearch();
      return;
    }
    root.dataset.reshokaReady = "true";

    var form = root.querySelector("[data-reshoka-search-form]");
    var input = root.querySelector("[data-reshoka-search-input]");
    var resetBtn = root.querySelector("[data-reshoka-search-reset]");
    var metaEl = root.querySelector("[data-reshoka-search-meta]");
    var listEl = root.querySelector("[data-reshoka-search-list]");
    var toggle = document.getElementById("__search");
    if (!form || !input || !metaEl || !listEl) return;

    var MAX_DROPDOWN = 12;
    var activeIdx = -1;
    var debounceTimer = null;

    function searchPageUrl(q) {
      var u = new URL("search/index.html", root.__reshokaBaseHref);
      if (q) u.searchParams.set("q", q);
      return u.href;
    }

    function songUrl(songId) {
      return new URL(encodeURI(songId) + "/", root.__reshokaBaseHref).href;
    }

    function renderIdle() {
      activeIdx = -1;
      var totalText = cachedData ? "（全庫共 " + cachedData.total + " 首）" : "";
      metaEl.textContent = "輸入曲名、歌詞或作者即時搜尋" + totalText;
      listEl.innerHTML =
        '<li class="md-search-result__item rs-more-item">' +
        '<a class="md-search-result__link rs-more-link" href="' + esc(searchPageUrl("")) + '">' +
        "🔎 開啟完整智慧曲目搜尋頁（支援多條件篩選與線上試聽） →" +
        "</a></li>";
    }

    function updateActive() {
      var links = listEl.querySelectorAll("a.md-search-result__link");
      for (var i = 0; i < links.length; i++) {
        if (i === activeIdx) {
          links[i].classList.add("rs-active");
          links[i].scrollIntoView({ block: "nearest" });
        } else {
          links[i].classList.remove("rs-active");
        }
      }
    }

    function performSearch() {
      var rawQ = input.value.trim();
      if (!rawQ) {
        renderIdle();
        return;
      }

      if (!cachedData) {
        metaEl.textContent = "正在載入曲目索引…";
        loadData(root.__reshokaBaseHref)
          .then(function () { performSearch(); })
          .catch(function () {
            metaEl.textContent = "索引載入失敗，請按 Enter 前往完整搜尋頁。";
          });
        return;
      }

      var normQ = normalize(rawQ);
      var tokens = normQ ? normQ.split(" ").filter(Boolean) : [];
      var scored = [];
      var songs = cachedData.songs || [];

      for (var i = 0; i < songs.length; i++) {
        var s = songs[i];
        var allHit = true;
        for (var j = 0; j < tokens.length; j++) {
          if (!s.q || s.q.indexOf(tokens[j]) === -1) {
            allHit = false;
            break;
          }
        }
        if (!allHit) continue;

        var score = 0;
        var nt = normalize(s.t);
        var ncr = s.cr ? normalize(s.cr) : "";
        if (nt === normQ) score += 100;
        else if (nt.indexOf(normQ) === 0) score += 60;
        else {
          var allInTitle = true;
          var someInTitle = false;
          for (var k = 0; k < tokens.length; k++) {
            if (nt.indexOf(tokens[k]) !== -1) someInTitle = true;
            else allInTitle = false;
          }
          if (allInTitle) score += 40;
          else if (someInTitle) score += 20;
        }
        if (ncr) {
          for (var m = 0; m < tokens.length; m++) {
            if (ncr.indexOf(tokens[m]) !== -1) {
              score += 18;
              break;
            }
          }
        }
        scored.push({ s: s, score: score });
      }

      scored.sort(function (a, b) {
        return b.score - a.score || a.s.y - b.s.y || a.s.t.localeCompare(b.s.t, "ja");
      });

      var total = scored.length;
      activeIdx = -1;

      if (total === 0) {
        metaEl.textContent = "找不到符合「" + rawQ + "」的曲目";
        listEl.innerHTML =
          '<li class="md-search-result__item rs-more-item">' +
          '<a class="md-search-result__link rs-more-link" href="' + esc(searchPageUrl(rawQ)) + '">' +
          "🔎 前往智慧曲目搜尋頁嘗試進階篩選 →" +
          "</a></li>";
        return;
      }

      metaEl.textContent = "找到 " + total + " 首曲目（顯示前 " + Math.min(total, MAX_DROPDOWN) + " 筆，按 Enter 查看全部）";

      var html = "";
      var limit = Math.min(total, MAX_DROPDOWN);
      for (var idx = 0; idx < limit; idx++) {
        var item = scored[idx].s;
        var col = colMap[item.c]
          ? (colMap[item.c].title || colMap[item.c].short || item.c)
          : item.c;
        var metaParts = [col + "（" + item.y + "）"];
        if (item.cr) metaParts.push(item.cr);
        var lySnippet = item.ly
          ? (item.ly.length > 48 ? item.ly.slice(0, 48) + "…" : item.ly)
          : "";

        html +=
          '<li class="md-search-result__item">' +
          '<a class="md-search-result__link rs-item-link" href="' + esc(songUrl(item.id)) + '">' +
          '<article class="md-search-result__article rs-article">' +
          '<div class="rs-title">' + esc(item.t) + "</div>" +
          '<div class="rs-meta">' + esc(metaParts.join(" · ")) + "</div>" +
          (lySnippet ? '<div class="rs-lyric">' + esc(lySnippet) + "</div>" : "") +
          "</article></a></li>";
      }

      html +=
        '<li class="md-search-result__item rs-more-item">' +
        '<a class="md-search-result__link rs-more-link" href="' + esc(searchPageUrl(rawQ)) + '">' +
        "🔎 在智慧曲目搜尋頁查看全部 " + total + " 筆結果（含試聽與篩選） →" +
        "</a></li>";

      listEl.innerHTML = html;
    }

    input.addEventListener("focus", function () {
      if (toggle) toggle.checked = true;
      loadData(root.__reshokaBaseHref).then(function () {
        if (input.value.trim()) performSearch();
        else renderIdle();
      }).catch(function () {});
      if (!input.value.trim()) renderIdle();
    });

    input.addEventListener("input", function () {
      clearTimeout(debounceTimer);
      debounceTimer = setTimeout(performSearch, 90);
    });

    input.addEventListener("keydown", function (e) {
      var links = listEl.querySelectorAll("a.md-search-result__link");
      if (e.key === "ArrowDown") {
        if (!links.length) return;
        e.preventDefault();
        activeIdx = (activeIdx + 1) % links.length;
        updateActive();
      } else if (e.key === "ArrowUp") {
        if (!links.length) return;
        e.preventDefault();
        activeIdx = activeIdx <= 0 ? links.length - 1 : activeIdx - 1;
        updateActive();
      } else if (e.key === "Escape") {
        e.preventDefault();
        input.blur();
        closeSearch();
      } else if (e.key === "Enter") {
        e.preventDefault();
        if (activeIdx >= 0 && links[activeIdx]) {
          closeSearch();
          window.location.href = links[activeIdx].href;
        } else {
          closeSearch();
          window.location.href = searchPageUrl(input.value.trim());
        }
      }
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      closeSearch();
      window.location.href = searchPageUrl(input.value.trim());
    });

    if (resetBtn) {
      resetBtn.addEventListener("click", function () {
        input.value = "";
        renderIdle();
        input.focus();
      });
    }

    listEl.addEventListener("click", function (e) {
      if (e.target.closest("a.md-search-result__link")) {
        closeSearch();
      }
    });

    // Global "/" shortcut to focus search bar
    if (!window.__reshokaSearchKeyBound) {
      window.__reshokaSearchKeyBound = true;
      document.addEventListener("keydown", function (e) {
        if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey) return;
        var tag = (document.activeElement && document.activeElement.tagName || "").toLowerCase();
        if (tag === "input" || tag === "textarea" || tag === "select" || (document.activeElement && document.activeElement.isContentEditable)) {
          return;
        }
        var inp = document.querySelector("[data-reshoka-search-input]");
        if (!inp) return;
        e.preventDefault();
        var tgl = document.getElementById("__search");
        if (tgl) tgl.checked = true;
        inp.focus();
        inp.select();
      });
    }

    renderIdle();
  }

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(function () {
      initSmartSearchBar();
    });
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initSmartSearchBar);
  } else {
    initSmartSearchBar();
  }
})();
