# NeonPulse Study OS — Android AAB build

This repository packages `main.py` (the uploaded Kivy app) as an Android App Bundle using Buildozer on GitHub Actions.

## Build the AAB using GitHub

1. Create a new **public or private** GitHub repository.
2. Upload the contents of this folder (especially `main.py`, `buildozer.spec`, and `.github/workflows/build-aab.yml`) to the repository's root.
3. Open the repository's **Actions** tab.
4. Select **Build Android App Bundle** and click **Run workflow**. A push to `main` also starts a build.
5. Wait for the workflow to finish. Open the completed run and download the `NeonPulse-Study-OS-AAB` artifact.

## Google Play signing

For Play Console submission, configure these repository Actions secrets with your own upload keystore:

- `ANDROID_KEYSTORE_BASE64` — Base64-encoded `.jks` file
- `ANDROID_KEY_ALIAS` — key alias
- `ANDROID_KEYSTORE_PASSWORD` — keystore password
- `ANDROID_KEY_PASSWORD` — key password

Without these secrets, the workflow uploads the generated release AAB without the optional signing step. Do not share your keystore or passwords with anyone.

## Important notes

- The package ID is `org.neonpulse.neonpulsestudyos`. Choose the final ID before publishing; changing it later creates a different Play Store app.
- The app source contains optional voice integrations with runtime fallbacks. The Android build requirements are `python3,kivy`.
- The first build can take a while because Android toolchains and Python-for-Android components are downloaded.
- This workflow is a build setup, not a claim that an AAB has already been generated or tested on a device.
