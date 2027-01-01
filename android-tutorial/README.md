# Hexora Android Installation Tutorial

This is a small, offline Android guide for installing the Hexora Python assistant
through Termux. It is a tutorial app, **not** the Hexora assistant itself. It
does not install Python or execute shell commands; its buttons only copy text to
the Android clipboard for the user to review and paste into Termux.

The guide pins the repository clone to `v1.0.0`, explains the Termux setup,
shows common recovery steps, and includes individually copyable commands plus a
single setup block. The app requests no Internet permission.

## Build the APK

The helper script uses `javac`, Android API 23 `android.jar`, `aapt`, `dx`,
`zipalign`, `apksigner`, `keytool`, and `zip`. On Ubuntu 24.04 these are
available from:

```bash
sudo apt install default-jdk android-sdk-platform-23 android-sdk-build-tools dalvik-exchange
```

Build from the repository root:

```bash
sh android-tutorial/build-apk.sh
```

The signed APK is written to `android-tutorial/build/Hexora-Install-Guide-v1.0.0.apk`.
The generated debug keystore is for this tutorial build only. Do not reuse it
for signing a production application.

To use a different SDK installation, set `ANDROID_SDK_ROOT` and
`ANDROID_BUILD_TOOLS` before running the build script.
