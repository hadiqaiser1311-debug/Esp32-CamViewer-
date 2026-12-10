# ESP32-CAM Viewer — APK Recovery and Hotfix

This repository contains material recovered from the supplied `ESP32CamViewer_20469589.apk`, plus a targeted source-asset hotfix and a standalone HTML camera viewer.

## Standalone HTML viewer

Open [index.html](index.html) to use the browser-based ESP32-CAM viewer. Enter the full stream URL supplied by your camera firmware, then select **Connect**. The page includes connect, disconnect, reconnect, and full-screen controls and does not load third-party scripts.

The example URL shown in the page is only a placeholder. The correct stream endpoint depends on your ESP32 camera firmware. Your viewing device and camera generally need to be on the same network. Browsers may also block an HTTP camera stream when the page itself is hosted over HTTPS.

## App architecture

The Android APK is an AppsGeyser WebView wrapper. Its bundled configuration points to:

https://publish-content-caaaac.netlify.app/

The app's original camera interface and ESP32 connection logic are loaded from that remote website; they are not fully contained in the APK.

## Hotfix

The [hotfix instructions](hotfix/README.md) explain how to replace the unrelated Pinterest custom JavaScript with a no-op script:

- [Replacement custom JavaScript](hotfix/assets/user_custom_script.js)
- [Hotfix inspection notes](reports/hotfix-audit.md)

This removes the Pinterest script injection and floating button. The JavaScript file passes `node --check`.

**Important:** This is a source-asset hotfix, not a rebuilt or installable APK. Rebuild the app using its original project/build workflow. The original Android signing key and the Netlify website source were not supplied, so the patch does not repair or verify the original app's camera streaming, ESP32 discovery, or website-side errors.

## Recovered files

- [Extracted wrapper configuration](recovered/configuration.xml)
- [APK inspection report](reports/apk-inspection.md)
- [DEX inventory](reports/dex-inventory.txt)

## Important limitation

This is not the original Android Studio source project. APKs contain compiled bytecode; the original Java/Kotlin source cannot be recovered exactly. The configuration indicates that the app displays a separately hosted website, whose complete source was not included in the APK.

To generate approximate Java source, run JADX against your original APK:

```bash
jadx -d jadx-output ESP32CamViewer_20469589.apk
```

JADX output is a reconstruction, not the original source. No buildable Android Studio project has been verified yet.

## Extract the APK locally

A small Python helper is included:

```bash
python tools/extract_apk.py ESP32CamViewer_20469589.apk extracted-apk
```

For decoded Android resources and manifest, install Apktool and run:

```bash
apktool d ESP32CamViewer_20469589.apk -o apktool-output
```

The APK itself is not committed here. Keep your original APK locally and run these commands against it.
