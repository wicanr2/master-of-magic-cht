"""從建置工作目錄組裝本機版。輸入為同版本的執行檔與唯讀 CP 1.60 資料。"""
import sys, re, os, zipfile, plistlib, shutil
from pathlib import Path

version, kind = sys.argv[1:]
if not re.fullmatch(r"v\.\d+\.\d+\.\d+-\d{8}", version):
    raise SystemExit("請指定完整版號")
repo = Path(__file__).resolve().parents[1]
build = Path.cwd()
root = Path("/out") / version
out = root / "full-local"
engine = build.parent / "engine"
data = sorted(p for p in Path("/w/game160").iterdir() if p.suffix.lower()==".lbx")
assert len(data)==101 and all(p.is_file() for p in data)
notes = f"""魔法大帝 {version}
本機測試版，內含 CP 1.60 遊戲資料，請勿轉傳。
頂欄可切換語言、畫面比例、CRT、HD 及全螢幕。F11 循環切換語言。
點 HD 可強化地形與部分原圖。再點一次還原。滑鼠停在新遊戲選項或兵種數值上可看簡短提示。
右鍵查看說明，卷軸以滾輪或頁碼兩側翻頁。簡中待校對，日文缺譯處會保留英文。
"""
def package(platform, options="full-local"):
    return zipfile.ZipFile(root/options/f"MasterOfMagic-{platform}-{version}.zip","x",compression=zipfile.ZIP_DEFLATED,compresslevel=4)
def licenses(z):
    z.write(engine/"LICENSE","LICENSE-engine.txt")
    z.write(repo/"assets/Noto-OFL.txt","Noto-OFL.txt")
def readme(z,text):
    z.writestr("README-CHT.txt",(notes+text+"\n").replace("\n","\r\n").encode("utf-8-sig"))
def gamefiles(z,prefix):
    for p in data: z.write(p,prefix+p.name)
if kind=="windows":
    with package("Windows-x64") as z:
        licenses(z)
        readme(z,"先完整解壓縮到可寫入的資料夾，再雙擊 PLAY.bat。存檔放在解壓縮目錄。")
        z.write("windows-amd64","magic.exe")
        z.writestr("PLAY.bat",'@echo off\r\npushd "%~dp0"\r\nmagic.exe -data data\r\npopd\r\n')
        gamefiles(z,"data/")
elif kind.startswith("darwin-"):
    arch=kind.split("-")[1]
    prefix="Master of Magic.app/Contents/"
    with package("macOS-"+arch) as z:
        licenses(z)
        readme(z,"適用 macOS 12 以上。解壓縮後開啟 Master of Magic.app。此本機版未經 Apple 公證。存檔放在使用者的 Library/Application Support/MasterOfMagic。")
        z.write(kind,prefix+"MacOS/magic")
        z.writestr(prefix+"Info.plist",plistlib.dumps(dict(CFBundleName="Master of Magic",
            CFBundleIdentifier="local.mom.desktop", CFBundleExecutable="start", CFBundlePackageType="APPL",
            CFBundleVersion=version[2:].split("-")[0],CFBundleShortVersionString=version[2:].split("-")[0],
            LSMinimumSystemVersion="12.0",NSHighResolutionCapable=True)))
        launcher=zipfile.ZipInfo(prefix+"MacOS/start")
        launcher.external_attr=0o100755<<16
        z.writestr(launcher,'''#!/bin/sh
set -eu
base=$(cd "$(dirname "$0")" && pwd)
target="$HOME/Library/Application Support/MasterOfMagic"
mkdir -p "$target"
cd "$target"
exec "$base/magic" -data "$base/../Resources/data" "$@"
''')
        gamefiles(z,prefix+"Resources/data/")
elif kind=="web":
    with package("Tablet-Web") as z:
        licenses(z)
        readme(z,"解壓縮後由可信任的電腦在私人區域網路提供本資料夾的靜態網頁。iPad 以 Safari 開啟該網址，建議橫向使用。不可直接開啟 HTML。點按選取，按住約 0.7 秒再放開查說明。右上角可按 Enter 確認名稱。語言與存檔保存在同一瀏覽器與網址，清除網站資料會刪除存檔。")
        for f in ["tablet.js","index.html","magic.wasm","wasm_exec.js"]: z.write("web/"+f,f)
elif kind=="linux":
    app=build/"AppDir"
    (app/"data").mkdir(parents=True)
    for p in data: shutil.copyfile(p,app/"data"/p.name)
    shutil.copy2("magic",app/"magic")
    shutil.copyfile(engine/"LICENSE",app/"LICENSE-engine.txt")
    shutil.copyfile(repo/"assets/Noto-OFL.txt",app/"Noto-OFL.txt")
    (app/"README-CHT.txt").write_text(notes)
    (app/"AppRun").write_text('''#!/bin/sh
set -eu
base=$(dirname "$(readlink -f "$0")")
target="${XDG_DATA_HOME:-$HOME/.local/share}/MasterOfMagic"
mkdir -p "$target"
cd "$target"
exec "$base/magic" -data "$base/data" "$@"
''')
    (app/"AppRun").chmod(0o755)
    (app/"magic.desktop").write_text("[Desktop Entry]\nType=Application\nName=Master of Magic\nExec=AppRun\nIcon=magic\nCategories=Game;StrategyGame;\n")
    (app/"magic.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256"><rect width="256" height="256" rx="36" fill="#102034"/><path fill="none" stroke="#eca949" stroke-width="17" d="M48 200V56L128 163 208 56V200M110 53L128 30 146 53 128 76Z"/></svg>')
elif kind=="patch":
    with package("Patch","patch") as z:
        for d in ["patches/0099-all-engine-cht.patch","scripts","docs/strings","assets","CONTEXT.md","README.md"]:
            f=repo/d
            for p in (f.rglob("*") if f.is_dir() else [f]):
                if p.is_file() and p.suffix not in [".pyc",".zip",".wasm",".apk"]:z.write(p,p.relative_to(repo))
else: raise SystemExit(kind)
