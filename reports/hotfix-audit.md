# ESP32CamViewer hotfix inspection notes

Inspection date: 2026-12-09

## Package findings

- App label: ESP32CamViewer
- Package: `com.wESP32CamViewer_20469589`
- Main activity: `com.appsgeyser.multiTabApp.MainNavigationActivity`
- App type: AppsGeyser multi-tab WebView wrapper
- Configured home page: https://publish-content-caaaac.netlify.app/
- APK ZIP integrity: passed
- Permissions include INTERNET, ACCESS_NETWORK_STATE, and CAMERA.
- Minimum SDK: 26; target SDK: 35.
- Cleartext traffic is permitted by the app's network security configuration, which can matter for local HTTP ESP32-CAM streams.

## Changes in this repository

The replacement `hotfix/assets/user_custom_script.js` is a no-op. It disables the original unrelated Pinterest script injection and its fixed floating button, which could overlap page controls and requested a third-party script over the network.

Validation: `node --check` completed successfully for the replacement script.

## Additional findings not changed by this asset patch

1. **Deep-link host mismatch:** the configured home URL uses `publish-content-caaaac.netlify.app`, while the manifest intent filter uses `www.publish-content-caaaac.netlify.app`. This may affect deep links; it does not necessarily prevent startup navigation.
2. **Legacy signing certificate:** the uploaded APK uses SHA1withRSA and a 1024-bit RSA key. A proper rebuild should use a modern signing key. Changing keys may prevent an in-place update.
3. **Remote website:** the main UI is hosted on Netlify. Its HTML, CSS, JavaScript, ESP32 discovery, and stream handling are not included in the APK or this patch.

## Not verified

- Website reachability from the user's phone.
- ESP32 IP discovery or camera stream playback.
- MJPEG handling or reconnect behavior.
- Runtime crashes on a physical Android device; no logcat output or reproducible crash details were supplied.

## Needed for a full camera-app repair

The original website project/source (HTML, CSS, and JavaScript), or the exact error plus Android logcat output, and the ESP32 stream URL pattern (remove credentials before sharing).
