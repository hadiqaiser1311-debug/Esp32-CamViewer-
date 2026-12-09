# ESP32CamViewer source-asset hotfix

## What this changes

Replace the app builder's `assets/user_custom_script.js` with the file at:

`hotfix/assets/user_custom_script.js`

The original custom script injected Pinterest's third-party `pinit.js` and added a fixed floating button to every loaded page. The replacement is intentionally a no-op, disabling that unrelated dependency and button.

## Apply the fix

1. Open the original AppsGeyser/app-builder project that created ESP32CamViewer.
2. Locate its custom JavaScript asset.
3. Replace its contents with [the replacement script](assets/user_custom_script.js), or remove the Pinterest custom JavaScript injection entirely.
4. Rebuild and export the APK through the original project and signing workflow.
5. Test the app on the target Android phone and Wi-Fi network.

## Validation

The replacement script contains no executable code and passed `node --check`.

## What this does not fix

- This does not create an installable APK.
- The original APK is already signed. Changing its contents invalidates that signature; the original signing private key/build project was not supplied.
- The camera UI is loaded from https://publish-content-caaaac.netlify.app/. Its website source was not supplied.
- ESP32 discovery, stream URL handling, MJPEG playback, and website runtime behavior have not been verified or changed.
- The APK manifest's deep-link host differs from the configured home-page hostname; that needs to be corrected in the original app project and then rebuilt.
- The APK's legacy SHA-1/1024-bit RSA signing certificate should be replaced during a proper rebuild with a modern signing key.

Do not install this JavaScript file directly as an APK. It must be applied to the original app project and rebuilt.
