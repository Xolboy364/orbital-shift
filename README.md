# Orbital Shift (Android)
1. Change `appId` in `capacitor.config.json` (it cannot be changed after publishing).
2. In `www/index.html`, the `ADS` object has `testMode:true` (test ads). Set it to `false` and add your own AdMob unit IDs before release.
3. GitHub -> Actions -> "Android build" -> Run workflow. Download the APK and AAB from Artifacts.
