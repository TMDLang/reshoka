# Re:shōka — 日治時期唱歌教材純文字樂譜資料集

本儲存庫為 **Re:shōka** 的原始資料集與工具鏈，收錄 1892–1945 年間臺灣、日本與朝鮮唱歌教材、教師手抄本、校歌與原住民族歌謠採譜，共計 **28 套叢書、74 冊、2,119 首（次）曲目**（去重後 1,499 首）。

全庫以純文字 [TMD（Timebase Mark Down）](https://tmdlang.github.io/) 樂譜檔（`.tmd`）作為**單一事實來源（SSOT）**，可程式化轉換為音訊、MIDI、五線譜與多種音樂學統計資料。

- 🌐 **線上閱讀與試聽網站**：<https://tmdlang.github.io/reshoka/>（一般讀者導覽請見 [`docs/index.md`](docs/index.md) 與 [`docs/sources.md`](docs/sources.md)）
- 🛠️ **完整工具參數手冊**：[`docs/tooling_and_scripts.md`](docs/tooling_and_scripts.md)

---

## 1. 需要安裝的工具

本資料集的樂譜編譯與音訊合成以 **macOS** 環境為主（`tmd` 依賴 macOS 原生 `AVAudioEngine` 與內建 Apple DLS 音源；純資料分析與統計腳本則可跨平台於 Python 3 執行）。

### 核心必備工具

```bash
# 1. TMD CLI 編譯器（樂譜驗證、格式轉換、WAV 渲染）
brew tap TMDLang/tmd
brew install tmd

# 2. FFmpeg（將 WAV 轉為 MP3 與混音）
brew install ffmpeg

# 3. Python 3 虛擬環境與網站／腳本相依套件
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 選配工具

| 工具 | 用途 | 安裝方式 |
| :--- | :--- | :--- |
| **AWS CLI** | 同步或還原 Cloudflare R2 媒體資產（透過 S3-compatible API） | `brew install awscli` |
| **STUDIO NEUTRINO** | 由 `*_piano.tmd` 合成日文歌聲並混音 | 下載 macOS 版解壓至 `/Applications/NEUTRINO`（[官網](https://studio-neutrino.com/)） |
| **LilyPond** | 透過 `tmd --pdf-output` 匯出排版 PDF 樂譜 | `brew install lilypond` |

---

## 2. 媒體資產（Asset）不在 Git 中，存放於 Cloudflare R2

為了保持 Git 儲存庫輕量，**所有二進位媒體檔皆不在 Git 中保存**，而是由 `.gitignore` 排除並統一託管於 **Cloudflare R2**（路徑 `s3://<bucket>/reshoka/`）：

- **Git 儲存庫內保存（純文字 SSOT 與衍生文字檔）**：
  - `docs/**/*.tmd`：原始主旋律譜（`<song>.tmd`）與雙手鋼琴伴奏譜（`<song>_piano.tmd`）
  - `docs/**/*.abc`：ABC 記譜法五線譜
  - `docs/**/*.md`：單曲頁面、各冊總覽與史料考證
  - `docs/**/*.json`：全站曲庫、去重、同名／同曲／同詞等結構化索引
- **Cloudflare R2 保存（`.gitignore` 排除之媒體檔）**：
  - `*.jpg`、`*.jpeg`、`*.png`（原書高解析掃描圖檔）
  - `*.mp3`、`*.wav`、`*.mid`（伴奏音訊、NEUTRINO 歌聲混音、MIDI）
  - `*.pdf`（原書掃描 PDF）

因此剛 `git clone` 下來的本機目錄**不會包含掃描圖檔與 MP3**：
- 若只需音訊檔，可直接依下方第 3 節由 `.tmd` 重新合成。
- 若具 R2 存取權限，可使用 `scripts/sync_media_to_r2.sh` 上傳或透過 `aws s3 sync` 還原媒體；完整架構與環境變數設定請見 [`ASSET_ARCHITECTURE.md`](ASSET_ARCHITECTURE.md)。

---

## 3. 從 `.tmd` 原始檔產生 MP3 與其他格式

每首曲目目錄下通常包含兩支 `.tmd`：
- `<song>.tmd`：忠實還原原書之主旋律譜（保留歷史假名遣、舊字體與原書 Metadata 標籤）。
- `<song>_piano.tmd`：雙手鋼琴伴奏譜（歌詞改寫為現代純發音假名，供 NEUTRINO 人聲合成使用）。

### 單曲轉檔（直接使用 `tmd` CLI）

```bash
# 直接在 macOS 播放試聽
tmd --play docs/kogakko_shoka/grade_1/1_hinomaru_no_hata/hinomaru_no_hata_piano.tmd

# 產生 WAV 並以 ffmpeg 轉成 MP3
tmd -w out.wav docs/kogakko_shoka/grade_1/1_hinomaru_no_hata/hinomaru_no_hata_piano.tmd
ffmpeg -y -i out.wav -codec:a libmp3lame -qscale:a 2 out.mp3

# 匯出為其他常見音樂交換格式
tmd -m out.mid  song.tmd          # MIDI
tmd -a out.abc  song.tmd          # ABC 五線譜
tmd -x out.xml  song.tmd          # MusicXML（可匯入 MuseScore / Dorico / Finale）
tmd -l out.ly   song.tmd          # LilyPond
tmd --pdf-output out.pdf song.tmd # PDF 樂譜（需安裝 LilyPond）
tmd -u out.ust  song.tmd          # UTAU / OpenUtau 歌聲工程檔
tmd -b out.brl  song.tmd          # Music Braille 點字樂譜
```

> 若要指定自訂 SoundFont（`.sf2` / `.dls`），可加上 `--soundfont path/to/soundfont.sf2`。

### 專案批次轉換與建站腳本

```bash
# 批次從 .tmd 產生 .abc、.mp3、單曲 index.md、各冊總覽與 mkdocs.yml（支援指定單曲或整冊目錄）
python3 scripts/generate_song_markdown.py docs/taisho_yonen_shoka/gappon_987580
python3 scripts/generate_song_markdown.py --no-audio --force docs/kogakko_shoka/koto_1

# 批次使用 NEUTRINO 合成日文人聲並與鋼琴伴奏混音輸出 *_neutrino.mp3
python3 scripts/render_neutrino_mix.py docs/kogakko_shoka/grade_3

# 一鍵重建全站頁面、所有跨冊索引並同步媒體至 R2
./rebuild_all.sh

# 啟動本地 MkDocs 網站預覽
./run.sh
```

---

## 4. 可用於計算、音樂學分析與驗證的工具

### 現成結構化 JSON 資料集（免解析 `.tmd` 即可直接分析）

| 檔案 | 內容說明 |
| :--- | :--- |
| [`docs/data/songs.json`](docs/data/songs.json) | 全站非儀式歌清單（1,847 首，含曲名、叢書、冊別與 URL） |
| [`docs/duplicate_songs.json`](docs/duplicate_songs.json) | 跨冊同曲去重分組（1,388 首不重複曲、313 組重複群組） |
| [`docs/same_title_songs.json`](docs/same_title_songs.json) | 同一歌名多版本對照（175 組） |
| [`docs/same_melody_songs.json`](docs/same_melody_songs.json) | 同曲異詞對照（17 組） |
| [`docs/same_lyrics_songs.json`](docs/same_lyrics_songs.json) | 同詞異曲對照（29 組） |

### 音樂學統計與專題分析腳本

```bash
# 調性、拍號、五聲音階（四七拔／律音階／都節）統計（支援 --collection 與 --deduplicate）
python3 scripts/stats_tonality.py --collection shintei_jido_shoka --deduplicate
python3 scripts/stats_meter.py --collection shintei_jido_shoka --deduplicate
python3 scripts/stats_pentatonic.py --collection shintei_jido_shoka --deduplicate

# 旋律動機（motif）跨曲檢索
python3 scripts/find_tmd_motifs.py

# 《公學校唱歌》vs《教育所用 唱歌教材集》多維度對照與 SVG 圖表生成
python3 scripts/generate_kogakko_vs_kyoyusho.py
```

### 跨冊關聯索引重建腳本

```bash
python3 scripts/generate_duplicate_songs.py    # 跨冊重複歌曲去重
python3 scripts/generate_same_title_songs.py   # 同名多版本
python3 scripts/generate_same_melody_songs.py  # 同曲異詞
python3 scripts/generate_same_lyrics_songs.py  # 同詞異曲
python3 scripts/generate_credits_index.py      # 作詞／作曲／編曲人名索引
python3 scripts/generate_proofreading.py       # 全站校對進度清單（docs/proofreading.md）
```

### 樂譜與資料品質驗證工具

```bash
# 驗證單曲或批次 .tmd 語法、小節拍數與歌詞對齊
tmd check path/to/song.tmd

# 檢視單曲音域（tessitura）、調性變化與配器密度報告
tmd inspect path/to/song.tmd

# 檢查全庫 1,951 首主旋律 .tmd 的 Metadata 標籤、作者格式與軌道規範
python3 scripts/lint_metadata.py
python3 scripts/lint_metadata.py --json   # 輸出機器可讀 JSON 報告

# 檢查異常大跳、童聲音域界限與字音 1:1 平衡（歷史樂譜防幻覺審查）
python3 .agents/skills/shoka-score-grounding/scripts/audit_score.py path/to/song.tmd

# 檢查鋼琴伴奏和聲與聲部衝突
python3 scripts/audit_piano_harmony.py path/to/song_piano.tmd
```

---

## 專案定位與授權

- **專案定位**：Re:shōka 是 [TMD 電腦音樂語言](https://tmdlang.github.io/) 的民間子計畫，由個人／社群維護，並非政府機關、博物館或任何官方計畫；資料整理自公開典藏與公版歷史教材。
- **授權條款**：本儲存庫中的 `.tmd` 樂譜檔（含主旋律與伴奏譜）及程式碼均以 [MIT License](https://opensource.org/license/mit/) 釋出。
- **AI 輔助說明**：原書掃描影像判讀、日文歷史假名轉錄、TMD 編碼與鋼琴伴奏編配係由 **Google Antigravity / Gemini** 輔助並搭配自動化驗證腳本完成。
