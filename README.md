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
| GTK 4 (C) (native) | 2.9 s | 1 | 14.5 KB | 1 | baseline | baseline |
| Flutter | 21.1 s | 2 | 23.14 MB | 3 | 7.2x | 1599.1x |
| Flock | 22.7 s | 3 | 23.15 MB | 4 | 7.8x | 1599.4x |
| Compose Multiplatform | 57.0 s | 4 | 134.76 MB | 5 | 19.5x | 9311.8x |
| Tauri 2 | 149.6 s | 5 | 7.29 MB | 2 | 51.1x | 503.5x |

Fastest cross-platform build: **Flutter**. Smallest cross-platform output: **Tauri 2**.

### Mobile (Android arm64)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| Kotlin (Android Views) (native) | 61.9 s | 1 | 17.8 KB | 1 | baseline | baseline |
| Perry | 108.5 s | 2 | 58.21 MB | 6 | 1.8x | 3270.7x |
| Compose Multiplatform | 112.8 s | 3 | 621.6 KB | 2 | 1.8x | 34.9x |
| Flock | 151.0 s | 4 | 16.49 MB | 5 | 2.4x | 926.4x |
| Flutter | 200.1 s | 5 | 15.96 MB | 4 | 3.2x | 897.0x |
| Tauri 2 | 309.4 s | 6 | 7.60 MB | 3 | 5.0x | 427.3x |

Fastest cross-platform build: **Perry**. Smallest cross-platform output: **Compose Multiplatform**.

### Web

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| HTML + JS (native) | 0.0 s | 1 | 1.3 KB (0.7 KB gzip) | 1 | baseline | baseline |
| Tauri 2 | 0.0 s | 2 | 1.3 KB (0.7 KB gzip) | 2 | n/a | 1.0x |
| Perry | 0.1 s | 3 | 260.7 KB (58.1 KB gzip) | 3 | n/a | 201.5x |
| Flutter | 18.6 s | 4 | 41.95 MB (13.91 MB gzip) | 6 | n/a | 32416.9x |
| Flock | 23.5 s | 5 | 41.56 MB (13.80 MB gzip) | 5 | n/a | 32116.9x |
| Compose Multiplatform | 203.7 s | 6 | 12.98 MB (4.30 MB gzip) | 4 | n/a | 10032.0x |

Fastest cross-platform build: **Tauri 2**. Smallest cross-platform output: **Tauri 2**.

### Overall (cross-platform frameworks only)

Score is the sum of the build-time rank and the size rank on every target. Lower is better.

| Place | Framework | Targets built | Score |
|---|---|---|---|
| 1 | Tauri 2 | 3/3 | 14 |
| 2 | Compose Multiplatform | 3/3 | 18 |
| 3 | Flutter | 3/3 | 18 |
| 4 | Flock | 3/3 | 20 |
| 5 | Perry | 2/3 | 10 |

<!-- RESULTS:END -->
