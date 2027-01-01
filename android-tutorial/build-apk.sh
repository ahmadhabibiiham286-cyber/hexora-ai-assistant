#!/usr/bin/env sh
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
SDK_ROOT=${ANDROID_SDK_ROOT:-${ANDROID_HOME:-/usr/lib/android-sdk}}
ANDROID_JAR=${ANDROID_JAR:-"$SDK_ROOT/platforms/android-23/android.jar"}
BUILD_TOOLS=${ANDROID_BUILD_TOOLS:-"$SDK_ROOT/build-tools/debian"}
OUTPUT_DIR="$ROOT/build"
WORK_DIR=$(mktemp -d)
trap 'rm -rf "$WORK_DIR"' EXIT HUP INT TERM

for tool in javac keytool zip; do
    command -v "$tool" >/dev/null 2>&1 || {
        printf 'Missing required tool: %s\n' "$tool" >&2
        exit 1
    }
done
for tool in aapt dx zipalign apksigner; do
    test -x "$BUILD_TOOLS/$tool" || {
        printf 'Missing Android build tool: %s\n' "$BUILD_TOOLS/$tool" >&2
        exit 1
    }
done
test -f "$ANDROID_JAR" || {
    printf 'Android platform jar not found: %s\n' "$ANDROID_JAR" >&2
    exit 1
}

mkdir -p "$OUTPUT_DIR" "$WORK_DIR/classes"
javac --release 8 -Xlint:-options -classpath "$ANDROID_JAR" -d "$WORK_DIR/classes" \
    "$ROOT/src/id/hexora/tutorial/MainActivity.java"
"$BUILD_TOOLS/aapt" package -f -M "$ROOT/AndroidManifest.xml" \
    -S "$ROOT/res" -I "$ANDROID_JAR" -F "$WORK_DIR/unsigned.apk"
"$BUILD_TOOLS/dx" --dex --output="$WORK_DIR/classes.dex" "$WORK_DIR/classes"
zip -q -j "$WORK_DIR/unsigned.apk" "$WORK_DIR/classes.dex"
"$BUILD_TOOLS/zipalign" -f 4 "$WORK_DIR/unsigned.apk" "$WORK_DIR/aligned.apk"

KEYSTORE="$OUTPUT_DIR/tutorial-debug.keystore"
if test ! -f "$KEYSTORE"; then
    keytool -genkeypair -keystore "$KEYSTORE" -storepass android \
        -keypass android -alias hexora-tutorial -keyalg RSA -keysize 2048 \
        -validity 10000 -dname "CN=Hexora Tutorial, OU=Open Source, O=Hexora, C=ID"
fi

APK="$OUTPUT_DIR/Hexora-Install-Guide-v1.0.0.apk"
"$BUILD_TOOLS/apksigner" sign --ks "$KEYSTORE" --ks-key-alias hexora-tutorial \
    --ks-pass pass:android --key-pass pass:android --out "$APK" "$WORK_DIR/aligned.apk"
"$BUILD_TOOLS/apksigner" verify --verbose "$APK"
printf 'Built APK: %s\n' "$APK"
