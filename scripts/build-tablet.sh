#!/bin/bash
# 在容器內從已套用 0099 的引擎複本建置。輸出只供本機使用。
set -euo pipefail
if [[ $# != 4 || ! "$1" =~ ^v\.[0-9]+\.[0-9]+\.[0-9]+-[0-9]{8}$ ]]; then
  echo "用法：build-tablet.sh 版號 引擎目錄 遊戲資料目錄 輸出工作目錄" >&2
  exit 2
fi
version=$1
src=$(realpath -e "$2")
data=$(realpath -e "$3")
dest=$(realpath -e "$4")
scripts=$(dirname "$(readlink -f "$0")")
test -f "$src/game/magic/toolbar.go"
test -d "$data"
test ! -e "$dest/web"
shopt -s nullglob
files=("$data"/*.[Ll][Bb][Xx])
[[ ${#files[@]} == 101 ]] || { echo "請核對 CP 1.60 的 101 個 LBX 檔案" >&2;exit 1; }
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
mkdir "$scratch/engine" "$scratch/web"
(cd "$src"; tar --exclude=.git -cf - .) | tar -xf - -C "$scratch/engine"
cd "$scratch/engine"
bash "$scripts/prepare-embed.sh" .
cp "${files[@]}" data/data/
cp "$(go env GOROOT)/lib/wasm/wasm_exec.js" "$scripts"/tablet/{index.html,tablet.js} "$scratch/web/"
GOOS=js GOARCH=wasm CGO_ENABLED=0 go build -buildvcs=false -ldflags="-s -w -X main.buildVersion=$version" -o "$scratch/web/magic.wasm" ./game/magic
mv "$scratch/web" "$dest/web"
