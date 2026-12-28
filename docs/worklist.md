# Worklist — 中文化待修清單 (玩家實測回報)

實機遊玩時發現的未翻譯/問題,逐項追蹤。

## 已完成

- [x] **#1 資訊 (Info) → 選擇顧問選單** (2026-06-22)
  - 加 8 條 ui.tsv:Select An Advisor→選擇顧問、Apprentice→見習巫師、Historian→史官、
    Astrologer→占星師、Chancellor→大臣、Tax Collector→稅務官、Grand Vizier→大維齊爾、Mirror→魔鏡。
  - font 路徑 (同已翻的 地形勘查/製圖師);三平台包已重建含此修正。
  - 註:headless 下顧問彈窗難穩定截圖,但機制與同選單已翻項一致,生效無虞。

- [x] **#2 建築名/描述 + help.lbx 百科** (2026-06-22)
  - buildings.tsv 72 條(37 建築名 + 35 描述)+ help.tsv 920 條(help.lbx 全 entries)。
  - 走 font 顯示層覆蓋:城市畫面建築名(住宅…)、生產描述、右鍵建築 help scroll 本體全中文。
  - help body 含 0x14 換行:override.go 載入時把 TSV 字面 `\n` 還原成 0x14,本體換行與數值(15%、金幣/回合)正確。
  - 字型子集擴至 1628 字;AppImage 重建並 headless 驗證(城市畫面 + BUILDER'S HALL help 本體)。

- [x] **#3 隨機事件 / 災害訊息 (events.go)** (2026-06-22)
  - messages.tsv:13 靜態訊息(解咒/凶月/吉月/三交會/魔力短路 + 結束句)+ 13 動態模板(枯竭/聯姻/捐獻/地震/天賜/隕石/新礦/海盜/瘟疫/人口激增/叛亂 + 結束句)+ 11 礦物名。
  - events.go 動態訊息包 `font.TranslateFormat`,內嵌 enum(城市規模/礦物)亦過翻譯;%v 順序與原文一致。
  - 確定性驗證:events.go 全部字面(13 靜態 + 13 模板 + 11 礦物)與 messages.tsv key 100% 精確命中;AppImage 重建 boot 無 regression。

- [x] **#4 合成單位名 (race + unit) + 軍隊清單** (2026-06-22)
  - armyview/view.go:種族名與單位名各自過 `font.TranslateFormat` 後再合成(中文不需空格),
    避免合成英文整串無對應 key;標題 "The Armies Of %v" 走模板翻譯。
  - unitview/ui.go:解散/遣散確認對話框模板化翻譯。
  - ui.tsv 新增 3 模板;headless 驗證軍隊清單:標題「Oberic 的軍隊」+ 合成名「蜥蜴人劍士」全中文。
  - 已知殘留:單位名 "Hero" 與既有 "Hero→召回英雄" 同 key 衝突(英雄單位 highlight 罕見,暫不處理)。

- [x] **#5 help 彈窗標題 + 資源 tooltip + Hero 衝突** (2026-06-22)
  - **help 標題**:help.lbx 的 headline 全大寫(HOUSING/BUILDER'S HALL),原 TSV key 是混合大小寫故配不上。
    正規化(小寫去標點)自動回填 346 條,4 個 agent 新譯 410 條 → headlines.tsv 753 條。
    HelpTitleFont 走 translateForDisplay 且能渲染 CJK,headless 確認 help scroll 標題「建築選項」中文。
  - **資源 tooltip**:city-screen.go 6 個 `Sprintf("X %v")` 包 TranslateFormat;headless 確認「金幣盈餘 2/食物盈餘 4」。
    資源對話框標題在繪製點翻譯;`Power` 與既有「力量戒指」衝突 → 該 call site 改獨立 key `Magic Power`→魔力。
  - **Hero 衝突**:armyview 對英雄略過種族前綴(避開 `Hero`→「召回英雄」同 key 衝突)。
  - 字型子集 1657 字,AppImage 重建驗證。

- [x] **#6 動態數值模板 / 組合句(模板大隊)** (2026-06-22)
  - 7 個 agent 分檔掃出玩家面 `fmt.Sprintf` 模板,包 `font.TranslateFormat`,共 **162 個 call site**
    (game.go 25、magicview/artifact/abilities/new-wizard 48、surveyor/treasure/vault/hero 24、cast 18、
    cityview 16、combat 16、misc[hero/unitview/spellbook/settings/summon] 15)。
  - templates.tsv **139 條**:建造完成/拾獲/解散/城市放棄/前哨/勘查/寶物/法術回饋(無法對此城市施放/施法失敗)/
    戰鬥結算/人口/農民工人叛民 tooltip/城市清單欄位等。佔位符數量英中 100% 一致。
  - treasure/model/item/abilities/hero/cast-select-wizard 補 font import;`font.Translate`(不存在)修為 `TranslateFormat`。
  - `%v of %s` 城市標題的 size 引數補翻;headless 驗證:「村落 的 Xanten」「Lo Pan 的城市」「獸人 農民 4」。
  - 全引擎 build 通過(45 檔變更),字型子集 1659 字,AppImage 重建驗證。

- [x] **#7 專有名詞 中文(英文) + A 顯示缺口 + B 位圖按鈕** (2026-06-22)
  - **專有名詞**:names.tsv 49 條(巫師 14 + 英雄 35)走「中文(英文)」格式,原文與中文並存;
    直接列印處(mirror/overworld)自動生效,Sprintf 引數處(軍隊/城市標題、diplomacy、hero 全名)補 wrap。
    headless 驗證「羅潘(Lo Pan) 的軍隊」。英雄名 names.tsv 因字母序先載入勝過 units.tsv 舊純中文。
  - **A 顯示缺口**:misc-ui.tsv 28 條(節點/結界 enum、神器鍛造/巫師建立/戰鬥/復活對話、施法目標提示);
    undead/road 2 模板補 wrap。56 個 enum(Bless/Haste…)早已被 spells.tsv 覆蓋。
  - **B 位圖按鈕**:armyview Items/Ok → 疊「物品」「確定」(util.ChtLabel);headless 驗證。
  - 字型子集 1670 字,全引擎 build 通過(47 檔),AppImage 重建驗證。

- [x] **#8 城市名 中文(英文)** (2026-06-22)
  - cityname.lbx 280 名(德/英/古典/奇幻)→ citynames.tsv 279 條(去 Bremen 重複),真實地名通用譯、奇幻名意譯/音譯。
  - cities list 直接列印自動生效;城市標題 `%v of %s`、Outpost、事件訊息的 city.Name 引數補 wrap。
  - headless 驗證:城市清單「烏爾納(Ulna)」、標題「荷魯斯(Horus) 的城市」。
  - **[雷] 新增 TSV 檔需清 GOCACHE**:go:embed 增量 build 不重嵌新檔名 → 清 cache 才生效。

- [x] **#9 專有名詞英文小字 + 軍隊按鈕放大** (2026-06-22)
  - **英文小字**:override.go 對 names/citynames 的「中文(英文)」把尾端「(英文)」包進控制碼
    `\x0e..\x0f`(SmallStart/SmallEnd);font.go doPrint/MeasureTextWidth 遇標記降字級
    `smallScaleFactor=0.65` 並下移對齊基線(不繪標記)。scoped 不影響其他括號文字。
    headless 驗證:奧柏力克(Oberic)、烏爾納(Ulna) 的英文部分明顯變小。
  - **按鈕放大**:armyview Items/Ok 的「物品/確定」改 BigFont。
  - 純 .go 改動(標記 runtime 插入,英文字母已在基礎字型),無需 TSV/字型重生。

- [x] **#10 零星次要畫面字串** (2026-06-22)
  - Damage %v / Cost %v / Building / Upkeep / %v Charges of %v 補翻補 wrap;%v of %s 寬度量測配合標題。
- [x] **#11 三平台重新打包(含全部最新譯文)** (2026-06-22)
  - Linux AppImage(40.2MB,1739 字字型)boot 驗證;Windows x64(33.5MB,magic.exe 只依賴 kernel32.dll 免外部 DLL);
    macOS arm64(32.8MB,GitHub Actions 建 + 本地加 game160 + wrapper 帶 -data)。
  - 三包同源 /tmp/mom-engine + 0099 patch;macOS 走 CI checkout 最新 repo(0099+assets+strings)。

## 待修

### 輔助顯示與四語支援

- [x] HELP-HOVER 四語各十條短提示。Linux 已抽驗難度、地圖大小、護甲及生命，右鍵仍可開卷軸。高等精靈已從主選單進入種族選擇，核對短提示、摘要與第二頁。
- [x] HD-TOGGLE 工具列可即時切換原圖與 xBR 三倍放大。已核對新遊戲設定、兵種資料與來回切換，見 [README 對照圖](../README.md#切換原圖與-hd)。
- [x] HD-UNIT 兵種資料頁和戰場單位共用 HD 切換。已檢查 Linux 劍士、日文 WebKit 觸控模擬、戰場同幀還原與四種著色狀態。
- [ ] HD-COVERAGE 地形快取已接上 HD，戰場同幀切回原圖已驗證。尚待抽查戰鬥特效、直接繪製的按鈕和長局記憶體。

- [x] HELP-TOOLBAR Linux 桌面頂欄可直接選四語、切換全螢幕、比例與 CRT。已抽驗主選單、難度卷軸及讀檔後的大地圖。
- [ ] HELP-TOOLBAR-PORT Windows 版在 Wine 已進入主選單。待在實體 Windows 和 macOS 核對頂欄、全螢幕、縮放與滑鼠位置。

- [x] HELP-DIFFICULTY 新遊戲的難度、對手、魔法可右鍵查看說明。關閉後選值不變。難度卷軸已實測四語循環。
- [x] HELP-MAP 右鍵地圖大小顯示三種實際尺寸。列間空白不觸發，左鍵仍可改值。
- [x] HELP-WIZARD 巫師選擇頁 14 位巫師與自訂按鈕均按原始名稱開啟說明。關閉後仍停在選擇頁。
- [ ] HELP-STATS 兵種資料五列均通過右鍵與關閉測試。已從大地圖查看劍士近戰並在卷軸內切換語言。待從城市生產、軍隊和戰鬥畫面逐頁抽驗欄位與圖示，核對可見範圍及標題。
- [ ] HELP-READABILITY 高等精靈改為摘要與分頁。待校對其餘種族的長文、縮寫及多語斷行。
- [ ] HELP-LANG 設定頁與 F11 支援四語即時切換。逐頁查未譯內容、寫死的繁中字串與切換後仍保留舊語言的文字，分開記錄介面與說明。簡中轉換稿待校對，日文缺譯待補。

### 其他

- [ ] **零星 enum 引數/純數值 tooltip** — 次要畫面若實測見英文再個案補(主要畫面已涵蓋)。
- [x] HELP-JA-EXPERIENCE 補齊日文兵種、英雄經驗等級和經驗值格式。Linux 完整包讀檔後檢查劍士資料頁。
- [x] TABLET-WEB 平板瀏覽器版可短按選取及長按開說明。WebKit 已驗證語言偏好、讀回第一欄、寫入第二欄。
- [ ] TABLET-ANDROID Android 15 模擬器離線安裝後可見遊戲主選單，但遊戲與系統都曾無回應。待用實機核對 WebView 啟動、輸入延遲與記憶體使用。
- [ ] TABLET-DEVICE 在 Android、iPad 實機驗證長局記憶體、背景恢復、輸入自訂名稱與更新後讀檔。見[平板測試版](porting-difficulty.md#平板測試版)。
