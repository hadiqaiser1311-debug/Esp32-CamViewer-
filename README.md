# ESP32-CAM Viewer — APK Recovery

This repository contains material recovered from the supplied `ESP32CamViewer_20469589.apk`.

## Key finding

The Android APK is a web-wrapper app. Its bundled configuration points to the website:

https://publish-content-caaaac.netlify.app/

## Repository contents

- [Extracted wrapper configuration](recovered/configuration.xml)
- [APK inspection report](reports/apk-inspection.md)
- [DEX inventory](reports/dex-inventory.txt)

## Important limitation

This is not the original Android Studio source project. APKs contain compiled bytecode; the original Java/Kotlin source cannot be recovered exactly. The configuration indicates that the app displays a separately hosted website, whose complete HTML/CSS/JavaScript is not included in this repository.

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

For readable, approximate Java output, install JADX and run:

```bash
jadx -d jadx-output ESP32CamViewer_20469589.apk
```

For decoded Android resources and manifest, install Apktool and run:

```bash
apktool d ESP32CamViewer_20469589.apk -o apktool-output
```

The APK itself is not committed here. Keep your original APK locally and run these commands against it.
