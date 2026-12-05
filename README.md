# framework-bench

Builds the same GUI app, a "guess the random number" game, with each cross-platform framework and with a native toolchain on each platform. GitHub Actions times every build, measures the output, ranks the results and rewrites the table below.

## What is built

| Build | Desktop (Linux) | Android (arm64) | Web |
|---|---|---|---|
| Flutter | `flutter build linux` | `flutter build apk` | `flutter build web` |
| Tauri 2 | `tauri build --no-bundle` | `tauri android build` | copy of the web frontend (Tauri has no web target) |
| Compose Multiplatform | `createDistributable` | `assembleRelease` | Kotlin/Wasm distribution |
| Native baseline | GTK 4 in C | Kotlin with Android Views | HTML and JS, no build step |

iOS, Windows and macOS are not built yet.

## How it is measured

- Build time is the wall-clock time of the build command on a fresh GitHub-hosted `ubuntu-24.04` runner with caches disabled. Dependency downloads count. Installing the toolchain, `flutter create`, `tauri icon` and `tauri android init` do not.
- Output size is the release deliverable on disk. It is the bundle directory for Flutter and Compose desktop (Compose bundles a JRE), the stripped binary for Tauri and native Linux (Tauri links the system WebKitGTK), the arm64 release APK for Android, and the distribution folder for web, with a gzip total next to it.
- Each build runs once per push, so times carry runner noise. Treat differences under about 10% as a tie.
- Ranks cover all builds in a target, native included. The overall score only compares cross-platform frameworks.

## Results

<!-- RESULTS:START -->

No results yet.

<!-- RESULTS:END -->
