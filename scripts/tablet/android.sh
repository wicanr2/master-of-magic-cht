#!/bin/bash
# 從已建置的 web/ 製作本機測試 APK。工作目錄只放產物與私有測試金鑰。
set -euo pipefail
[[ $1 =~ ^v\.[0-9]+\.[0-9]+\.([0-9]{1,2})-([0-9]{8})$ ]] || exit 2
# 同日修訂版也要能覆蓋舊版，保留 WebView 存檔。
code=$((10#${BASH_REMATCH[2]} * 100 + 10#${BASH_REMATCH[1]}))
src=$(dirname "$(readlink -f "$0")")
jar=$ANDROID_HOME/platforms/android-35/android.jar
tmp=$(mktemp -d)
mkdir "$tmp/classes" "$tmp/dex"
javac --release 8 -classpath "$jar" -d "$tmp/classes" "$src/MainActivity.java"
d8 --min-api 26 --lib "$jar" --output "$tmp/dex" "$tmp"/classes/local/mom/tablet/*.class
aapt package -f -M "$src/AndroidManifest.xml" -A web -I "$jar" -0 wasm --version-name "$1" --version-code "$code" -F "$tmp/base.apk"
(cd "$tmp/dex" && aapt add "$tmp/base.apk" classes.dex)
zipalign -f 4 "$tmp/base.apk" "$tmp/aligned.apk"
umask 077
if [[ ! -f local-test.p12 ]];then
 keytool -genkeypair -keystore local-test.p12 -alias local -storepass android -keypass android -keyalg RSA -keysize 2048 -validity 3650 -dname CN=LocalTest
fi
apksigner sign --ks local-test.p12 --ks-pass pass:android --out tablet.apk "$tmp/aligned.apk"
apksigner verify --verbose tablet.apk
aapt dump badging tablet.apk | head -n 8 || true
