# APK inspection report

- APK file: `_ESP32CamViewer_20469589.apk`
- APK size: 33,151,592 bytes
- ZIP entries: 1,745
- DEX files: 6
- App wrapper configuration: `res/raw/configuration.xml`
- Configured web content URL: https://publish-content-caaaac.netlify.app/

## Recovery limits

The APK contains compiled Dalvik bytecode, not the original Java/Kotlin project. This repository contains the extracted wrapper configuration and an APK inspection report, not reconstructed original source. A JADX decompilation is still needed to produce approximate Java code.

The APK configuration shows that the Android app wraps a website hosted separately. The website's complete HTML, CSS, and JavaScript source is not provided by the wrapper configuration itself.

## DEX files

- `classes.dex` — 8,919,624 bytes
- `classes2.dex` — 8,035,312 bytes
- `classes3.dex` — 8,332,932 bytes
- `classes4.dex` — 7,806,208 bytes
- `classes5.dex` — 8,989,980 bytes
- `classes6.dex` — 709,028 bytes

## Next decompilation step

Run JADX locally against the original APK:

```bash
jadx -d jadx-output ESP32CamViewer_20469589.apk
```

JADX generates an approximation. It cannot restore original comments, exact formatting, or server-side website code.
