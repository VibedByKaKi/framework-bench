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
- Tauri has no web target, so its web build only copies the frontend and ties with the native HTML baseline. That lifts its overall score, so read the per-target tables first.
- Ranks cover all builds in a target, native included. The overall score only compares cross-platform frameworks.

## Results

<!-- RESULTS:START -->

### Desktop (Linux)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| GTK 4 (C) (native) | 2.1 s | 1 | 14.5 KB | 1 | baseline | baseline |
| Flutter | 23.0 s | 2 | 23.14 MB | 3 | 11.1x | 1599.1x |
| Flock | 24.1 s | 3 | 23.15 MB | 4 | 11.6x | 1599.4x |
| Compose Multiplatform | 95.4 s | 4 | 134.76 MB | 5 | 46.1x | 9311.8x |
| Tauri 2 | 120.9 s | 5 | 7.29 MB | 2 | 58.4x | 503.5x |

Fastest cross-platform build: **Flutter**. Smallest cross-platform output: **Tauri 2**.

### Mobile (Android arm64)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| Kotlin (Android Views) (native) | 76.3 s | 1 | 17.8 KB | 1 | baseline | baseline |
| Compose Multiplatform | 89.5 s | 2 | 621.6 KB | 2 | 1.2x | 34.9x |
| Flutter | 152.1 s | 3 | 15.96 MB | 4 | 2.0x | 897.0x |
| Flock | 189.7 s | 4 | 16.49 MB | 5 | 2.5x | 926.4x |
| Tauri 2 | 346.2 s | 5 | 7.60 MB | 3 | 4.5x | 427.3x |

Fastest cross-platform build: **Compose Multiplatform**. Smallest cross-platform output: **Compose Multiplatform**.

### Web

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| HTML + JS (native) | 0.0 s | 1 | 1.3 KB (0.7 KB gzip) | 1 | baseline | baseline |
| Tauri 2 | 0.0 s | 2 | 1.3 KB (0.7 KB gzip) | 2 | n/a | 1.0x |
| Flutter | 21.7 s | 3 | 41.95 MB (13.91 MB gzip) | 5 | n/a | 32416.9x |
| Flock | 33.6 s | 4 | 41.56 MB (13.80 MB gzip) | 4 | n/a | 32116.9x |
| Compose Multiplatform | 288.0 s | 5 | 12.98 MB (4.30 MB gzip) | 3 | n/a | 10032.0x |

Fastest cross-platform build: **Tauri 2**. Smallest cross-platform output: **Tauri 2**.

### Overall (cross-platform frameworks only)

Score is the sum of the build-time rank and the size rank on every target. Lower is better.

| Place | Framework | Targets built | Score |
|---|---|---|---|
| 1 | Tauri 2 | 3/3 | 13 |
| 2 | Flutter | 3/3 | 14 |
| 3 | Compose Multiplatform | 3/3 | 15 |
| 4 | Flock | 3/3 | 18 |

<!-- RESULTS:END -->
