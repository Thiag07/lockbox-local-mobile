# Lockbox Mobile

- This repository is the user's GitHub fork. `origin` is Thiag07/lockbox-local-mobile and `upstream` is bleriotnoguia/lockbox-local-mobile.
- Work on a feature branch. Do not push, create tags, or publish releases without the user's authorization.
- The app uses Expo SDK 54, React Native and TypeScript.
- Run `npm ci` and `npx tsc --noEmit` for type checking.
- For a local native Android build, use `npx expo run:android` with the Android SDK and a connected device or emulator.
- The Android workflow generates a standalone test APK with embedded JavaScript, using assembleRelease and the Expo template development key, after an authorized push. It does not publish a release.
- Preserve encryption and export format compatibility with Lockbox Local. Use synthetic data for tests and never commit secrets.
- Report checks that could not be run.
- The Android fork uses name Lockbox Fork, application ID `com.thiag07.lockboxfork.mobile` and scheme `lockbox-fork-mobile`. Never install a fork build over the original `com.bleriotnoguia.lockboxlocal` app or clear its data. Keep both installed and test only synthetic data. The workflow verifies the compiled APK ID, signature, embedded JS and arm64-v8a/x86_64 libraries before upload. See `docs/ANDROID-TESTE.txt`.
