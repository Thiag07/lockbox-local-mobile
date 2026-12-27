# Lockbox Mobile

- This repository is the user's GitHub fork. `origin` is Thiag07/lockbox-local-mobile and `upstream` is bleriotnoguia/lockbox-local-mobile.
- Work on a feature branch. Do not push, create tags, or publish releases without the user's authorization.
- The app uses Expo SDK 54, React Native and TypeScript.
- Run `npm ci` and `npx tsc --noEmit` for type checking.
- For a local native Android build, use `npx expo run:android` with the Android SDK and a connected device or emulator.
- The Android development workflow generates a debug APK on GitHub Actions after an authorized push.
- Preserve encryption and export format compatibility with Lockbox Local. Use synthetic data for tests and never commit secrets.
- Report checks that could not be run.
