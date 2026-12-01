#!/bin/bash
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

export BUILD_TOOLS="/opt/homebrew/share/android-commandlinetools/build-tools/35.0.0"
export JAVA_HOME="/opt/homebrew/Cellar/openjdk@17/17.0.20.1/libexec/openjdk.jdk/Contents/Home"
export ANDROID_HOME="/opt/homebrew/share/android-commandlinetools"
export PATH="$JAVA_HOME/bin:$BUILD_TOOLS:$PATH"

ASSETS_DIR="$SCRIPT_DIR/android/app/src/main/assets"
rm -rf "$ASSETS_DIR"
mkdir -p "$ASSETS_DIR"

cp "$SCRIPT_DIR/index.html" "$SCRIPT_DIR/styles.css" "$SCRIPT_DIR/app.js" "$SCRIPT_DIR/bg-engine.js" "$SCRIPT_DIR/data.js" "$ASSETS_DIR/"
cp -R "$SCRIPT_DIR/js" "$ASSETS_DIR/"
cp -R "$SCRIPT_DIR/backgrounds" "$ASSETS_DIR/"

cd "$SCRIPT_DIR/android"
chmod +x ./gradlew
./gradlew assembleRelease

APK_OUTPUT="$SCRIPT_DIR/android/app/build/outputs/apk/release/app-release.apk"
FINAL_APK="$SCRIPT_DIR/shortcuts-hub-release.apk"

if [ -f "$APK_OUTPUT" ]; then
  cp "$APK_OUTPUT" "$FINAL_APK"
  ls -lh "$FINAL_APK"
fi

if [ "$1" == "--install" ] || [ "$1" == "-i" ]; then
  DEVICE_ID=$(adb devices | grep -w "device" | head -n 1 | awk '{print $1}')
  if [ -n "$DEVICE_ID" ]; then
    adb -s "$DEVICE_ID" install -r --user 0 "$FINAL_APK"
    adb -s "$DEVICE_ID" shell am start --user 0 -n com.shortcutshub.app/.MainActivity
  fi
fi
