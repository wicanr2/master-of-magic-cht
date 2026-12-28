# 魔法大帝 Master of Magic

本專案為 [Master of Magic 重製引擎](https://github.com/kazzmir/master-of-magic) 加入四語介面、分頁說明和可切換的 HD 畫面。玩家需自備合法的原版遊戲資料。儲存庫提供引擎補丁、譯表與字型，不含原版遊戲檔。

[安裝說明](docs/RELEASE-NOTES.md#怎麼安裝) · [平板操作](docs/porting-difficulty.md#平板測試版) · [操作規格](CONTEXT.md) · [待修清單](docs/worklist.md) · [工作紀錄](WORKLOG.md)

## 遊戲中切換語言

點上方工具列的語言名稱，或按 **F11** 依序切換。即使說明卷軸開著，也能直接換語言。按 Esc 或點選單外可收起選單。程式會記住上次選擇。

| 繁體中文 | 简体中文 |
| --- | --- |
| ![繁體中文的新遊戲設定與難度說明](docs/img/difficulty-zh-TW.png) | ![简体中文的新游戏设置与难度说明](docs/img/difficulty-zh-CN.png) |
| 用工具列或 F11 切換語言，無須重啟。 | 使用工具栏或按 F11 切换语言，无需重启。 |
| **日本語** | **English** |
| ![日本語のゲーム設定と難易度の説明](docs/img/difficulty-ja.png) | ![Game settings and difficulty help in English](docs/img/difficulty-en.png) |
| ツールバーまたは F11 キーで、プレイ中に言語を切り替えられます。 | Use the toolbar or press F11 to switch languages during play. |

四張圖取自同一次 Linux 遊戲執行，使用 CP 1.60 資料。從主選單進入新遊戲，右鍵點難度後按 F11，保留相同選項與開啟的卷軸。簡中仍在校對，日文涵蓋部分畫面，缺譯時優先顯示英文。英文模式沿用原版介面文字，新增提示另附英文。

譯表分為[繁中](docs/strings/zh-TW/)、[簡中](docs/strings/zh-CN/)、[日文](docs/strings/ja/)和[英文](docs/strings/en/)。繁中也會載入[共用目錄](docs/strings/)頂層的既有譯表。

| 語言選單 | 日文地圖大小提示 |
| --- | --- |
| ![遊戲內四語選單](docs/img/toolbar-languages.png) | ![日文地圖大小提示](docs/img/hover-land-ja.png) |

## 桌面操作

**滑鼠停一下就能看重點。** 在新遊戲設定、兵種的五項數值或高等精靈選項上停留，會顯示一到兩行提示。移開就收起。右鍵可看完整說明，長文用滾輪或頁碼兩側翻頁，左鍵點其他位置關閉。

| 停留查看用途 | 右鍵查看細節 |
| --- | --- |
| ![兵種防禦值和簡短提示](docs/img/hover-armor.png) | ![防禦數值的詳細說明卷軸](docs/img/detail-armor.png) |

### 切換原圖與 HD

點上方工具列的 **HD: OFF** 開啟強化，再點 **HD: ON** 回到原圖。每次啟動預設使用原圖。HD 使用 xBR 將支援的單位、地形、背景與圖示放大三倍，平滑斜線與輪廓。字型、畫面比例與 CRT 各自獨立。直接繪製的圖層仍保留原樣。

| 原圖 | HD |
| --- | --- |
| [![原圖與難度提示](docs/img/setup-original.png)](docs/img/setup-original.png) | [![HD 與難度提示](docs/img/setup-hd.png)](docs/img/setup-hd.png) |

| 大地圖原圖 | 大地圖 HD |
| --- | --- |
| ![原版地形](docs/img/terrain-original.png) | ![強化後的森林和山脈](docs/img/terrain-hd.png) |

| 劍士原圖 | 劍士 HD |
| --- | --- |
| ![劍士兵種資料頁原圖](docs/img/unit-original.png) | ![同一隊劍士開啟 HD](docs/img/unit-hd.png) |

在兵種資料頁切換 HD，可比較頭盔、盾牌和腳下的草地。巡邏中的灰階單位也會套用強化。召喚出土等需要裁切的過渡畫面仍沿用原圖。

| 戰場原圖 | 戰場 HD |
| --- | --- |
| ![原版戰場](docs/img/battle-original.png) | ![強化後的戰場](docs/img/battle-hd.png) |

桌面截圖使用 Linux 與 CP 1.60 資料，比例為 16:10，CRT 關閉。遊戲視窗為 1280 × 848。戰場兩圖來自引擎戰鬥測試場景，取自同一幀，大小為 960 × 600。點圖可看原尺寸。

本機完整版 v.0.2.2-20261229 已包含單位 HD。[新版推廣片分鏡](docs/promo-video-plan.md)收錄劍士和戰場近景。macOS 套件以 12.0 為最低版本，未經公證或真機驗證。含原版資料的完整包與新版推廣片只供本機使用。[早期繁中版影片](https://youtu.be/bXf6jDos0ms)展示的是舊介面。

## 平板測試版

Android 提供離線 APK，iPad 使用瀏覽器版。橫向遊玩時，點按選取，按住約 0.7 秒再放開可查說明。右上角的 ↵ 可確認預設名稱。含遊戲資料的版本只供本機使用。

| 長按開啟說明 | 讀檔後的大地圖 |
| --- | --- |
| ![日文難度說明](docs/img/tablet-help.png) | ![日文存檔讀回](docs/img/tablet-restored.png) |

平板截圖取自 v.0.2.1-20261228 的 Linux WebKit 觸控模擬。Android 15 模擬器曾無回應，Android 和 iPad 真機仍待驗證。詳見[平板操作與建置](docs/porting-difficulty.md#平板測試版)。

[操作規格與測試](CONTEXT.md) · [字型授權](assets/Noto-OFL.txt) · [華文遊戲史料](docs/history-chinese-reception.md)

<details>
<summary>早期繁中版畫面、功能與技術說明</summary>

## 中文化成果

早期繁中版的譯文表累積 **3,200+ 條**(13 個 `docs/strings/*.tsv`),涵蓋:

| 範圍 | 量 | 說明 |
|---|---|---|
| 法術 / 神器 / 物品能力 | 528 | 法術名、神器名、附魔能力 |
| 建築名與描述 | 72 | 城市畫面建築、生產說明 |
| **城內百科 (help.lbx)** | 920 | 右鍵任何單位/建築/法術跳出的說明卷軸**本體**全中文 |
| help 卷軸標題 | 753 | 卷軸頂端的條目名(全大寫 headline) |
| 隨機事件 / 災害訊息 | 44 | 隕石、地震、瘟疫、聯姻、捐獻… |
| 動態數值模板 | 139 | 「花費 %v」「人口 %v」「無法對此城市施放 %v」這類組合句 |
| UI / 選單 / 對話 | 357 | 頂列選單、按鈕、確認與驗證對話 |
| 單位名(含種族合成) | 97 | 「蜥蜴人劍士」「高等人族矛兵」逐字合成 |
| **專有名詞 中文(英文)** | 328 | 巫師 14 + 英雄 35 + 城市 280,原文與中文並存 |

幾個玩起來最有感的地方:

**專有名詞保留原文。** 巫師、英雄、城市名走「中文(英文)」格式——你看得到中文,也認得出原文,
而且英文以小字並排、貼齊基線,不喧賓奪主。

![軍隊清單:「奧柏力克(Oberic) 的軍隊」括號內英文以小字並存;合成單位名「高等人族劍士」;Items/Ok 位圖按鈕疊上「物品/確定」](docs/img/armylist-cht-names.png)

![城市清單:標題「荷魯斯(Horus) 的城市」、城市名「烏爾納(Ulna)」中英並存,欄位名稱/種族/人口/金幣/生產/時間全中文](docs/img/citylist-cht-names.png)

**城內百科整本翻完。** 右鍵點任何建築、單位、法術,跳出的說明卷軸**本體**是完整中文,
換行、數值、維護費格式都對。

![右鍵建築跳出 help 卷軸,本體「建築大廳傳授工人精良的建築技術,並使住房專案的效率提升 15%」完整中文,維護費用格式正確](docs/img/help-builder-cht.png)

**連烘進按鈕圖、走哥德花體字的標題都換掉了。** 位圖按鈕用「擦底色 + 疊銳利中文」處理,
help 卷軸標題走引擎本來的華麗標題字渲染中文。

---

## 為什麼是 Go / Ebiten 引擎

這次不像《銀河霸主》那樣改 C 引擎(1oom)。我們站在 kazzmir 用 **Go + Ebiten** 重製的引擎上——
它直接讀原版 `.lbx` 執行,不是模擬器,是把遊戲邏輯乾淨重寫的重製版。選它有一個很實際的理由:**跨平台**。

Ebiten 原生支援 Windows / macOS / Linux / Android / iOS / Web,而且上游**已經把 Web (WASM) 版部署到 itch.io**。
換句話說,語言不是跨平台瓶頸;真正的成本在「打包簽章」與「觸控/檔案存取 UX」,那是換成 C++ 一樣得做、甚至更麻煩的事。
完整評估見 [`docs/porting-difficulty.md`](docs/porting-difficulty.md)。

對中文化來說還有一個甜頭:引擎的字串繪製迴圈本來就走 `for _, c := range text`(rune / UTF-8 迭代),
只是非 ASCII 的字被靜默丟棄。所以我們不必重寫整條點陣管線,只要在 glyph 查找處加一條
「碼點 ≥ 0x80 → 改用 CJK 字形來源」的支線即可。

---

## 繁中版功能與發行紀錄

### 已完成

**Phase 0 — 盤點與骨架**
盤點原版 142 個 LBX 資產、clone 引擎、摸清字型 / LBX / 渲染架構,確立 patch-only 散布原則,
建好 `PLAN.md` / `CONTEXT.md` / ADR 骨架。

**Phase 1 — CJK 渲染注入(已驗證)**
不只在獨立 prototype 把一行中文畫上畫面,更進一步在**真實引擎字型管線**(`lib/font` + 真實 `fonts.lbx`)上,
讓中文走完引擎三條繪字路徑——`doPrint` / `PrintOutline` / `MeasureTextWidth`——全部正確渲染。
英文續用引擎原本的金色花體點陣字,中文用 Noto Sans CJK TC。注入點集中在新增的 `lib/font/cjk.go`
與一份 patch(`patches/0001-cjk-font-injection.patch`),不碰版權檔。技術路線決策見 [ADR 0001](docs/adr/0001-cjk-rendering.md)。

![真實引擎三條繪字路徑都吃中文:標題、神器名、物品能力中英混排,drop shadow 與 shader outline 都正確套到中文 glyph](docs/img/phase1-engine-cjk.png)

*上圖是真實引擎(非 prototype)跑出來的畫面。看「神聖復仇者」「烈焰之劍」這些中文如何和原版金色英文標題並排——這證明三條繪字路徑都吃中文了。也正是這張圖暴露了 `PrintOutline` 一開始漏 patch、以及中文字級偏大導致行距重疊兩個問題。*

跑真畫面的價值就在這裡:CI 編譯全綠不代表畫面對。這一畫面當場逼出兩個必修項——`PrintOutline`
漏 patch(已修)、CJK 字級未對齊引擎字高造成行距重疊。

**Phase 2 第一刀:字級對齊(已完成)。** 把 `cjkGlyphImage` 改成 size-aware——依呼叫端字型的
`GlyphHeight` 決定 CJK 渲染尺寸、以 (rune, height) 為快取 key、各字高一份 face,三條繪字路徑都傳入字高。
結果中文不再溢出行高、與英文基線對齊、各行不再重疊:

![字級對齊後:中文與英文基線一致、行距不再重疊(對比上一張 phase1 的破版)](docs/img/phase2-cjk-aligned.png)

*同一段中英混排,經字級對齊後的樣子。和上一張比,「神聖復仇者」「烈焰之劍」不再壓到下一行,中英文坐在同一條基線上。trade-off:最小字型下中文偏小,密集面板日後可走 hi-res canvas 或固定尺寸點陣補強。*

下面這張是更早的獨立 prototype 截圖,驗證「逐 rune 預渲染 + 快取」這條注入支線本身可行:

![獨立 prototype:標題「工作魔法大帝」加第一批 item 譯文,全部經 CJK glyph 支線渲染](docs/img/phase1-cjk-hello.png)

**版本決策(ADR 0002,已實測)**
目標版本定為 **Community Patch 1.60**(對齊引擎邏輯與測試基準),同時保留 **vanilla 1.31** 相容——
做法是譯文表以「英文原文字串」為 key。我們實際用 MOMDIFFP 把正版 1.31 升級到 1.60、對前後字串做 diff,
得到一個關鍵結論:CP 1.60 維持所有**名稱**字串不變(改的是數值平衡與重寫散文),
所以神器名 / 物品能力 / 法術名的譯文表**一份通吃兩版**;只有 help / 建築描述 / 訊息這類散文須以 1.60 為準重抽。
實測 diff 細節見 [ADR 0002](docs/adr/0002-target-game-version.md)。

**譯文表**
全部譯文以「英文原文 → 繁中」逐行存在 [`docs/strings/`](docs/strings/)(13 個 `.tsv`),
英文原文即 key,所以同一份表 1.31 / 1.60 通用。玩家實測回報的未翻項追蹤在
[`docs/worklist.md`](docs/worklist.md)。

**Phase 2 / 3 — 全面中文化(已完成主體)**
字串覆蓋層(`lib/font/override.go`,載入後 TrimSpace 精確比對,不碰版權 LBX)成形後,
譯文一路鋪到 3,200+ 條:法術 → 神器 → 建築 → **城內百科 help.lbx** → 單位名(含種族合成)→
隨機事件 → 動態數值模板 → 專有名詞中英並存。內嵌字型子集(Noto Sans CJK TC,~1,700 字)
隨打包,出包零外部依賴。20+ 畫面用「擦底色 + 疊銳利中文」處理烘進背景的英文按鈕與標題。
每一批都用 dist AppImage 在 headless 下逐畫面截圖驗證。

**重現經典 + 設定補完(2026-06)**
不只翻譯,也修玩法。玩家回報的 10 個問題逐項處理(6 修 4 證偽,見下方「不只翻譯,也修對遊戲」),
原版設定畫面缺的選項補回 16 項(全自動戰鬥、音效/音樂、隨機事件、法術動畫、敵方施法通知、自動結束回合、
回合總結、自動建議…,全中文),並加了閃退記錄。逐項根因/手冊 oracle/測試見
[`docs/classic-rules-plan.md`](docs/classic-rules-plan.md)。

**三平台打包 + 公開 Release**
早期繁中版提供 Linux AppImage、Windows 和 macOS arm64 套件。
[GitHub Release v0.1](https://github.com/wicanr2/master-of-magic-cht/releases) 提供三平台的 **data-free** 安裝包
(不含版權遊戲檔,玩家自備),白話版說明見 [`docs/RELEASE-NOTES.md`](docs/RELEASE-NOTES.md)。

### 待辦

- **次要邊角**:極少數動態列舉引數、純數值 tooltip,以及城市名池外的玩家自訂名(本就保留原文)。
- **剩餘設定**:Event Music、Expanding Help 兩項原版設定未做(低價值)。
- 平板測試版仍需在 Android 與 iPad 真機核對操作和存檔。

---

## 原版 DOS 觀感切換(讓老玩家更有年代感)

兩個獨立的觀感開關,預設都關(維持重製版現況),想要年代感就打開。**主選單左上角**直接有
「規則」「CRT 質感」兩顆切換鈕;設定畫面(遊戲內)則有完整的「DOS 原版長寬比」「CRT 質感」等開關。

**① DOS 原版長寬比**:重製引擎用方形像素、16:10 視窗;原版《魔法大帝》是 320×200 在 4:3 CRT 上掃描倍增,
像素其實**偏高 1.2 倍**。開啟後把畫面垂直拉伸 1.2 倍還原當年比例。純顯示層,遊戲邏輯與滑鼠座標都有對應校正
(`scale.CursorPosition` 把滑鼠 Y 換算回遊戲座標,點擊不偏)。

下圖是同一張戰略地圖,左為重製版 16:10、右為開啟 DOS 長寬比後的 4:3 觀感(整體變高、回到 CRT 比例):

![重製版 16:10 vs DOS 原版長寬比 4:3 的並排對比:右側畫面整體變高,地形磚、單位、選單列都回到 CRT 比例](docs/img/ui-aspect-compare.png)

**② CRT 質感 shader**:疊上老 CRT 的掃描線、RGB 子像素光罩、暗角。用 Ebiten/Kage 寫的後製 shader,
把遊戲畫到離屏 buffer 再經 shader 貼出;只改顏色不影響遊戲邏輯與滑鼠。掃描線數綁原版 200 行避免摩爾紋。

下圖左為關閉、右為開啟 CRT(整體偏暗、罩上掃描線紋理),下方是 6 倍放大特寫,清楚看到水平掃描線
與 RGB 子像素直條光罩 —— 文字仍清晰可讀(這是 headless 下實跑 shader 的真實輸出,非後製貼圖):

![CRT shader 前後對比:左關閉、右開啟掃描線+RGB 光罩,下方 6 倍放大可見掃描線與子像素直條,標題文字仍可讀](docs/img/crt-compare.png)

從零實作的逐效果教學(第一性原理 + 可運行 Kage code)見 [`docs/crt-shader-guide.md`](docs/crt-shader-guide.md)。

> 關於「版面(layout)能不能切回 DOS」:經逐處對照原始碼,重製版**遊戲內版面就是 DOS 原版**——讀原版 LBX
> 美術、把元件畫在原版座標(頂部選單鈕、右側金/食/法力面板 + Next Turn 都對齊原版),沒有「重製版亂排」可切。
> 兩個常見誤會:① 右側 HUD「不一樣」多半是拿「沒選單位」比「選了單位」的不同**狀態**;
> ② 「開頭底圖不一樣」多半是拿原版**開場標題卡**(`intro.lbx`,重製版照播)比重製版**主選單**(`mainscrn.lbx`)。
> **唯一**真正的非原版介面元素是主選單上重製版自己疊的製作群字幕(MASTER OF MAGIC 2025 / kazzmir…)。
> 完整逐項對照與座標見 [`docs/dos-vs-remake-ui.md`](docs/dos-vs-remake-ui.md)。

---

## 不只翻譯,也修對遊戲

這個專案的目標不只是把字變中文,而是讓它玩起來就是老玩家記憶中的經典。玩家實測回報的玩法疑點,
我們逐項用「原始碼追根因 + 單元測試重現 + 對照原版手冊」處理,且每個會動到戰鬥/數值的修正都用旗標包住,
預設保留重製原版行為、可在主選單切到經典強化版對照。逐項根因、手冊頁碼與測試見
[`docs/classic-rules-plan.md`](docs/classic-rules-plan.md)。

過程中也釐清了幾個「看起來像 bug、其實是原版規則」的情況——這類更要查證,免得把正確機制改錯。最典型的一個:

> **「我只有白綠藍三色書,沒有紅(混亂)書,戰鬥時法術書裡卻出現混亂系法術?」** 這不是洩漏,而是原版設計。
> 法術研究嚴格依持有書系過濾(沒紅書就研究不到任何混亂法術,單元測試可證);你戰鬥中看到的他系法術,
> 來自**召喚到的英雄自帶的法術**。原版手冊第 82 頁的英雄能力「Inherent Spell Knowledge」白紙黑字寫著:
> 這些英雄專屬法術「不必然屬於巫師的法術書,且在戰鬥中出現」。所以一位混亂系英雄帶幾發混亂法術上陣,
> 完全符合原版規則,不該被當成 bug 修掉。

---

</details>

## 儲存庫內容

patch-only。本 repo **不 vendor 引擎本體、不散布任何版權遊戲檔**,玩家自備正版資料即可套用。

| 放 | 不放(版權,列入 `.gitignore`) |
|---|---|
| 計畫 `PLAN.md`、術語 `CONTEXT.md`、決策 `docs/adr/` | 原版遊戲檔(`.lbx` / `.exe` / 手冊) |
| 四語譯表 `docs/strings/` | 引擎本體(由 `scripts/fetch-engine.sh` 取得) |
| CJK 渲染 patch、字型烘製腳本、prototype | 解壓出的任何版權資產 |

譯文表是本專案的衍生資產,版權 LBX 分毫未動。

---

## 文件導覽

| 文件 | 內容 |
|---|---|
| [`PLAN.md`](PLAN.md) | 單一真實計畫來源,階段規劃與進度回填 |
| [`docs/strings/`](docs/strings/) | 繁中基礎譯表與各語言目錄中的介面、短提示及卷軸說明 |
| [`docs/worklist.md`](docs/worklist.md) | 玩家實測回報的未翻項追蹤與修正紀錄 |
| [`docs/RELEASE-NOTES.md`](docs/RELEASE-NOTES.md) | 版本說明(白話:修了什麼、補了哪些設定、怎麼安裝) |
| [`docs/classic-rules-plan.md`](docs/classic-rules-plan.md) | 重現經典:10 個玩法 issue 處理 + 原版 18 項設定狀態(逐項根因/oracle/測試) |
| [`docs/mom-strategy-notes.md`](docs/mom-strategy-notes.md) | MoM 策略筆記(5+ 份攻略歸納)+ 自動建議規則依據 |
| [`docs/dos-vs-remake-ui.md`](docs/dos-vs-remake-ui.md) | 原版 DOS vs 重製引擎的介面差異分析(為何「沒 DOS 感」)+ DOS 長寬比切換對比 |
| [`docs/crt-shader-guide.md`](docs/crt-shader-guide.md) | CRT shader 從零實作教學(Ebiten/Kage,逐效果第一性原理 + 接進本引擎)|
| [`docs/promo-video-plan.md`](docs/promo-video-plan.md) | 推廣影片錄製腳本規劃(沿用 u1-cht pipeline;風格 token / 鏡頭清單 / 分鏡 / 配樂)|
| [`docs/localization-methodology.md`](docs/localization-methodology.md) | **Go/Ebiten 老遊戲繁中化方法論 + 踩雷清單**(可重用 playbook) |
| [`CONTEXT.md`](CONTEXT.md) | 專案術語表(ubiquitous language) |
| [`docs/phase1-cjk-prototype.md`](docs/phase1-cjk-prototype.md) | Phase 1 渲染驗證全紀錄(含真實引擎截圖與必修項) |
| [`docs/porting-difficulty.md`](docs/porting-difficulty.md) | 跨平台移植難度評估(為何維持 Go,不重寫 C++) |
| [`docs/adr/0001-cjk-rendering.md`](docs/adr/0001-cjk-rendering.md) | CJK 渲染路線決策(TTF 為主線,點陣為美術升級選項) |
| [`docs/adr/0002-target-game-version.md`](docs/adr/0002-target-game-version.md) | 目標版本 = CP 1.60,1.31 相容,附實測字串 diff |
| [`docs/history-chinese-reception.md`](docs/history-chinese-reception.md) | 魔法大帝當年在華文電玩圈的譯名考據與接受史 |

---

## 參考

- 引擎:<https://github.com/kazzmir/master-of-magic>
- 銀河霸主(Master of Orion 1, 1oom)繁中化前例:patch-only,24×24 CJK 管線
