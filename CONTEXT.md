# CONTEXT — 魔法大帝 (Master of Magic) 繁中化 Ubiquitous Language

本檔為專案 domain glossary。命名變數、寫文件、討論時優先使用以下術語;遇新概念先登錄再用。
格式:`Term — definition. _Avoid_: forbidden synonyms`。

## 2026-12-28 輔助顯示規格

以下 READY 行為以引擎 `0c7669b` 的實際選項為準。只補顯示與右鍵事件，保留左鍵、原有游標提示、遊戲規則與存檔。驗收狀態見[待修清單](docs/worklist.md)。

| 操作 | 顯示依據 |
|---|---|
| 右鍵新遊戲的標籤或選值按鈕 | 開啟對應卷軸。左鍵關閉後選值不變。列間空白不觸發。範圍沿用 `game/magic/setup/new-game.go` 的標籤與按鈕矩形。 |
| 難度 | `maplib/map.go` 與 `maplib/node.go` 的守軍生成預算依六級設定調整。以困難為基準，依序為 25%、50%、75%、100%、125%、150%。不代表單兵能力倍率。 |
| 對手、陸地大小、魔法 | `main.go` 依選值建立一至四名對手。`maplib/map.go:getLandSize` 的三種尺寸為 50×50、100×100、200×150 格。`game/model.go` 的節點法力倍率為 0.5、1、1.5。 |
| 右鍵兵種資料列 | `unitview/unit.go:CreateUnitInfoStatsElements` 的近戰、遠程、護甲、抗性、生命各自開啟說明。以 CP 1.60 本機 HELP.LBX 第 2 區段索引 383、387、393、394、395 核對標題與用途。關閉後仍在原視窗。 |
| 選擇巫師 | `setup/new-wizard.go:MakeSelectWizardUI` 的 14 個巫師按鈕及自訂按鈕按原始名稱查 CP 1.60 的 HELP.LBX 條目 659 至 673。畫面順序與資料順序不同。右鍵不選人。 |
| 長文卷軸 | 高等精靈先列重點，保留後續各段。用滾輪或頁碼左右兩側翻頁，其餘位置左鍵關閉。切換語言時重新排版並回到第一頁。 |
| 切換語言 | 主選單、設定頁與 F11 共用同一個切換動作。當下生效並以使用者設定目錄下的 `master-of-magic-cht/language` 記住選擇。遊戲存檔不寫入語言。 |

CP 1.60 的 HELP.LBX 條目 642 至 656 使用五級難度與陸地比例。這些分級和重製引擎不同。英文保留既有原文，重製版獨有的設定另寫符合實作的說明。未驗證的電腦加成不列入。

### 語言資料與驗證

平板觸控 READY 規格沿用 `game/magic/ui/ui.go` 短按左鍵、長按右鍵的行為。單點選取，按住約 2/3 秒後放開查說明。拖曳超過門檻改送拖曳，不再觸發右鍵。頂欄與卷軸翻頁沿用原點擊區。瀏覽器保存語言與八個存檔欄，與桌面共用存檔內容。Android 平板使用內嵌網頁，iPad 從同一來源的網頁啟動。

桌面工具列的 READY 規格參考本機 `~/cht/mm45/docs/images/native-menu.webp`。固定頂欄獨立於遊戲畫面，語言選單能直接選四語，和 F11 共用設定。選單開啟時點外部或按 Esc 只收起選單。一般與 DOS 比例都先扣除頂欄高度，再換算遊戲座標。頂欄不套用 CRT。

- `docs/strings/{zh-TW,zh-CN,ja,en}/` 分開存放 UTF-8 TSV。頂層舊表只屬於繁中。`scripts/prepare-embed.sh` 將資料複製到乾淨引擎的 `lib/font/cht_strings/<語言>/`。表內第一欄是查找鍵，第二欄是顯示文字。英文目錄只補充新增說明，其他文字沿用英文來源。
- 開發覆蓋可指定 `MOM_CHT_STRINGS` 指向含語言子目錄的根目錄。同語言先讀外部表，再讀內嵌表，最後查英文。資料夾內按檔名排序，先讀的同鍵譯文優先。舊式不分語言的外部目錄只套用於繁中。
- 簡中字型 `assets/zh-CN.otf` 和日文字型 `assets/ja.otf` 分別取自 NotoSansCJK-Regular.ttc 的索引 2 與 0，以各語言譯文字元製作子集。新增文字時一併檢查字型。授權見 [Noto-OFL.txt](assets/Noto-OFL.txt)。
- 在專案 Docker 容器內套用完整補丁並執行嵌入腳本。從引擎根目錄使用以下命令。將本機 CP 1.60 資料唯讀掛到 `/data`，使用獨立的設定與存檔目錄。缺少 `MOM_TEST_DATA` 時，資料相依測試會略過。

```sh
export MOM_TEST_DATA=/data
xvfb-run -a go test -buildvcs=false -count=1 -v \
  ./game/magic/setup ./game/magic/unitview ./game/magic/settings \
  ./game/magic ./game/magic/ui ./lib/font -run 'Test(Toolbar|NewGameHelp|UnitStatHelp|Language|HelpPages)'
```

## 專案

- **MoM / 魔法大帝** — Master of Magic (MicroProse, 1994),本專案中文化標的。奇幻 4X,巫師爭奪 Arcanus / Myrror 雙位面霸權。
- **kazzmir 引擎** — [kazzmir/master-of-magic](https://github.com/kazzmir/master-of-magic),Go + Ebiten 重製引擎,直接讀原版 `.lbx` 執行。 _Avoid_: 「模擬器」(它是重製,非 emulator)。
- **patch-only repo** — `master-of-magic-cht` 只放譯文表 + 字型 + patch + 文件 + 腳本,**不 vendor 引擎本體、不散布版權遊戲檔**。
- **CHT / 繁中化** — 繁體中文化。範圍見 PLAN.md。
- **vanilla 1.31** — 官方最終 DOS 版 (Simtex/MicroProse, 1995);本專案目前手上的原版資料,翻譯 baseline。
- **Community Patch / CP 1.60** — 社群現行非官方版;**引擎邏輯對齊的目標版本**,本專案主翻譯目標。見 ADR 0002。
- **MOMDIFFP** — drake178 的差分補丁器,可在 1.20~1.60 間互轉正版資料 (不需 Slitherine launcher)。玩家升級到 1.60 的工具,非版權資料本身。

## 資料格式

- **LBX** — MoM 的資源封裝格式 (`.lbx`),內含文字、點陣圖、字型、音樂。中文化主戰場之一。
- **itemdata.lbx** — 250 筆**預設神器名** (Black Asp、Sword of Mallana…)。
- **itempow.lbx** — 64 筆**物品能力 / 附魔** (+N Attack、Flaming、Vampiric…),神器與自製物品的詞綴。
- **itemisc.lbx / items.lbx** — 物品 sprite 圖,**不翻**。
- **fonts.lbx** — 8 種尺寸點陣字型,每尺寸 96 個 ASCII glyph (32–127)。CJK 渲染改此路徑或新增 atlas。
- **字串來源 (string source)** — 分兩處:(a) LBX 內字串、(b) hardcode 在 Go source (尤其 `units/unit.go` 單位名)。翻譯需同時覆蓋。 _Avoid_: 假設「文字全在 LBX」。

## 中文化技術

- **CJK glyph 分流** — 在 `lib/font/font.go` glyph 查找處,碼點 < 0x80 走原 ASCII glyph,≥ 0x80 改用 CJK 字形來源。引擎字串迴圈本就走 rune,是低風險注入點。
- **CJK 點陣字 (路線 A)** — 24×24 點陣中文,`build_cjk_font.py` 從自由授權 TTF 子集烘出。維持 pixel-art 風格一致。
- **TTF 即時渲染 (路線 B)** — 利用引擎已有 `golang.org/x/image/font` 直接畫 TTF。快但風格略不一致。A/B 決策見 ADR 0001。
- **覆蓋層 (override layer)** — 引擎於 LBX 載入後用本專案譯文表即時替換字串的機制,避免散布改過的版權 LBX。
- **hi-res canvas / pixel scaling** — 不縮小中文塞低解析;拉高有效解析度、底圖 nearest-neighbor 放大,CJK 字畫在放大層。見全域規則 `81-retro-cjk-hires-canvas`。
- **破版 (layout overflow)** — UI widget 座標需 `mapX()/mapY()` 比例映射,否則溢出/錯位。
- **譯文表 (string table)** — 原文 → 譯文對照,放 `docs/strings/*.tsv`,翻譯與注入的單一真實來源。

## 引擎子系統 (engine 內路徑)

- **lib/font** — 字型載入與繪製 (`font.go` / `read.go`),CJK 渲染入口。
- **lib/lbx** — LBX 讀取 (`lbx.go`),`readStringsSection()` 解析字串區。
- **game/magic** — 主程式與遊戲邏輯;`data/data.go` 含 320×200 畫布常數,`scale/scale.go` 含 `ScaleAmount`。
- **util/** — `fontviewer`、`fonteditor`、`lbxdump`、`lbxviewer`、`make-lbx`,觀察/編輯字型與 LBX 的現成工具。

## 物品詞彙 (item domain)

- **神器 (artifact)** — 玩家用 create artifact 法術製作、或地城掉落的具名強力物品。250 筆預設名在 itemdata.lbx。 _Avoid_: 「文物」。
- **物品能力 (item power)** — 附在物品上的數值加成或特殊效果 (+N 攻擊、烈焰、吸血…),64 筆在 itempow.lbx。
- **附魔 (enchantment)** — 此處作 item power 的同義語境用;城市/單位上的持續法術另稱「結界」。

## Flagged ambiguities (待釐清)

- 文字渲染路線 A (點陣) vs B (TTF) — ADR 0001 prototype 後定案。
- CJK logical 字高與原版 UI 框整合方式 (拉高內部畫布 vs 獨立高解析文字層) — Phase 1 實測後定。
- override layer 注入點:在 `lib/lbx` 載入處 vs 在各 `game/` 取字串處 — Phase 2 定。

### READY　短提示與原圖強化

依玩家回報與四語 `00-display.tsv` 的設定、兵種及高等精靈說明，懸停時只解釋用途，兵種保留數值。最多兩行。移開後消失，右鍵仍可查閱卷軸。空白區不觸發。
桌面工具列可在原圖和 HD 間切換。以引擎 `lib/xbr` 處理原版圖像，保留原圖尺寸作為命中範圍。字型、CRT、遊戲規則及存檔各自獨立。

### READY　單位 HD

沿用頂欄 HD 開關。以原圖計算編隊、腳底位置、命中框與附魔輪廓。單位實體在繪製前選用三倍 xBR 圖，保留旗色、灰階、透明度、傷亡變色與原動畫索引。以同一幀切回原圖，逐像素核對可還原性。部分出土時維持原有露出高度。
