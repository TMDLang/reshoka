(function () {
  if (window.__reshokaAudioAnalyticsBound) return;
  window.__reshokaAudioAnalyticsBound = true;

  function track(eventName, params) {
    if (typeof window.gtag !== "function") return;
    window.gtag("event", eventName, params || {});
  }

  window.reshokaTrackEvent = track;

  function resolveAudioSrc(audio) {
    var raw = audio.currentSrc || audio.getAttribute("src") || "";
    if (!raw) {
      var source = audio.querySelector("source[src]");
      if (source) raw = source.getAttribute("src") || "";
    }
    return raw;
  }

  function extractFileName(src) {
    if (!src) return "";
    try {
      var url = new URL(src, window.location.href);
      var parts = url.pathname.split("/");
      return decodeURIComponent(parts[parts.length - 1] || "");
    } catch (e) {
      return src.split("/").pop() || src;
    }
  }

  function inferAudioType(fileName) {
    var lower = fileName.toLowerCase();
    if (lower.indexOf("neutrino") !== -1) return "neutrino";
    if (lower.indexOf("piano") !== -1) return "piano";
    return "accompaniment";
  }

  function getSongTitle() {
    var h1 = document.querySelector("article h1, h1");
    if (h1 && h1.textContent) {
      return h1.textContent.replace(/¶$/, "").trim();
    }
    return document.title || "";
  }

  // 1. Audio play & complete (capture phase required: media events do not bubble)
  document.addEventListener(
    "play",
    function (event) {
      var target = event.target;
      if (!target || target.tagName !== "AUDIO") return;

      var src = resolveAudioSrc(target);
      if (!src) return;

      // Avoid firing duplicate events on pause/resume or scrubbing within the same playback session.
      if (target.dataset.gaPlayedSrc === src) return;
      target.dataset.gaPlayedSrc = src;

      var fileName = extractFileName(src);
      track("audio_play", {
        audio_file: fileName,
        audio_src: src,
        audio_type: inferAudioType(fileName),
        song_title: getSongTitle(),
        page_path: window.location.pathname,
      });
    },
    true
  );

  document.addEventListener(
    "ended",
    function (event) {
      var target = event.target;
      if (!target || target.tagName !== "AUDIO") return;

      var src = resolveAudioSrc(target);
      delete target.dataset.gaPlayedSrc;
      if (!src) return;

      var fileName = extractFileName(src);
      track("audio_complete", {
        audio_file: fileName,
        audio_src: src,
        audio_type: inferAudioType(fileName),
        song_title: getSongTitle(),
        page_path: window.location.pathname,
      });
    },
    true
  );

  // 2. Delegated click tracking: TMD Studio, score downloads, lucky song, header search results
  document.addEventListener("click", function (event) {
    var target = event.target;
    if (!target || !target.closest) return;

    // Homepage "隨機聽見一段歷史" button
    var luckyBtn = target.closest("[data-lucky-song-button]");
    if (luckyBtn) {
      setTimeout(function () {
        var resultEl = document.querySelector("[data-lucky-song-result] a");
        track("lucky_song_click", {
          song_title: resultEl ? resultEl.textContent.trim() : "",
          target_url: resultEl ? resultEl.getAttribute("href") || "" : "",
          page_path: window.location.pathname,
        });
      }, 0);
      return;
    }

    var link = target.closest("a[href]");
    if (!link) return;

    var href = link.getAttribute("href") || "";

    // Header smart-search result click
    if (link.closest("[data-reshoka-search]") && link.classList.contains("rs-item-link")) {
      var headerInput = document.querySelector("[data-reshoka-search-input]");
      var titleEl = link.querySelector(".rs-title");
      track("search_result_click", {
        search_source: "header",
        search_term: headerInput ? headerInput.value.trim() : "",
        song_title: titleEl ? titleEl.textContent.trim() : link.textContent.trim(),
        target_url: href,
      });
      return;
    }

    // TMD Studio external editor link
    if (href.indexOf("tmdlang.github.io/Tmd-TS") !== -1) {
      var liText = link.closest("li") ? link.closest("li").textContent : "";
      var tmdType = liText.indexOf("伴奏") !== -1 ? "piano" : "main";
      track("tmd_studio_open", {
        tmd_type: tmdType,
        song_title: getSongTitle(),
        page_path: window.location.pathname,
      });
      return;
    }

    // Score file download (.tmd / .abc / .mid / .xml)
    var extMatch = href.match(/\.((?:tmd|abc|mid|xml))(?:[?#]|$)/i);
    if (extMatch) {
      var fileName = extractFileName(href);
      track("score_download", {
        file_ext: extMatch[1].toLowerCase(),
        file_name: fileName,
        song_title: getSongTitle(),
        page_path: window.location.pathname,
      });
    }
  });

  // 3. Header smart-search query tracking (debounced)
  var headerSearchTimer = null;
  var lastHeaderQuery = "";
  document.addEventListener("input", function (event) {
    var target = event.target;
    if (!target || !target.matches || !target.matches("[data-reshoka-search-input]")) return;
    clearTimeout(headerSearchTimer);
    headerSearchTimer = setTimeout(function () {
      var q = target.value.trim();
      if (q.length < 1 || q === lastHeaderQuery) return;
      lastHeaderQuery = q;
      track("site_search", {
        search_term: q,
        search_source: "header",
        page_path: window.location.pathname,
      });
    }, 800);
  });
})();
