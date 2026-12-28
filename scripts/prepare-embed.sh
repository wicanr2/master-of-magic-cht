#!/usr/bin/env bash
# 把中文化內嵌資產 (CJK 字型子集 + 譯文表) 放進引擎 lib/font/,供 go:embed 編譯。
# 套用 patches/0099-all-engine-cht.patch 之後、go build 之前執行。
# 用法:./scripts/prepare-embed.sh <engine 目錄,預設 ./engine>
set -euo pipefail

REPO="$(cd "$(dirname "$0")/.." && pwd)"
ENGINE="${1:-engine}"
DST="$ENGINE/lib/font"

if [ ! -d "$DST" ]; then
  echo "[prepare-embed] 找不到 $DST,請先 fetch-engine 並確認路徑" >&2
  exit 1
fi

# 1) CJK 字型子集 (go:embed cht_font.otf)
cp "$REPO/assets/cht-subset.otf" "$DST/cht_font.otf"
cp "$REPO/assets/zh-CN.otf" "$DST/cn_font.otf"
cp "$REPO/assets/ja.otf" "$DST/ja_font.otf"

# 2) 各語言分開載入。舊版頂層表只有繁中使用。
for locale in zh-TW zh-CN ja en; do
  mkdir -p "$DST/cht_strings/$locale"
  cp "$REPO"/docs/strings/"$locale"/*.tsv "$DST/cht_strings/$locale/"
done
cp "$REPO"/docs/strings/*.tsv "$DST/cht_strings/zh-TW/"

# 3) CRT shader 原始碼 (game/magic/main.go 的 //go:embed crt.kage 需要它;
#    .kage 非 *.go,無法由 patches/*.go 帶入,故在此複製)。
cp "$REPO/assets/shaders/crt.kage" "$ENGINE/game/magic/crt.kage"

echo "[prepare-embed] 已放置:"
echo "  $DST/cht_font.otf ($(wc -c < "$DST/cht_font.otf") bytes)"
echo "  $DST/cht_strings/ ($(find "$DST/cht_strings" -mindepth 2 -name '*.tsv' | wc -l) 個 tsv)"
echo "  $ENGINE/game/magic/crt.kage ($(wc -c < "$ENGINE/game/magic/crt.kage") bytes)"
echo "[prepare-embed] 接著:cd $ENGINE && go build -buildvcs=false ./game/magic"
