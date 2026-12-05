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
| [GTK 4 (C) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-linux.zip) | 2.7 s | 1 | 14.5 KB | 1 | baseline | baseline |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-linux.zip) | 21.1 s | 2 | 23.15 MB | 4 | 8.0x | 1599.4x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-linux.zip) | 28.1 s | 3 | 23.14 MB | 3 | 10.5x | 1599.1x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-linux.zip) | 62.1 s | 4 | 88.99 MB | 5 | 23.4x | 6148.8x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-linux.zip) | 107.5 s | 5 | 134.76 MB | 6 | 40.4x | 9311.9x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-linux.zip) | 117.9 s | 6 | 7.29 MB | 2 | 44.3x | 503.5x |

Fastest cross-platform build: **Flock**. Smallest cross-platform output: **Tauri 2**.

### Mobile (Android arm64)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [Kotlin (Android Views) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-android.apk) | 86.3 s | 1 | 17.8 KB | 1 | baseline | baseline |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-android.apk) | 129.2 s | 2 | 58.21 MB | 4 | 1.5x | 3267.0x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-android.apk) | 162.9 s | 3 | 1.38 MB | 2 | 1.9x | 77.2x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-android.apk) | 254.6 s | 4 | 7.60 MB | 3 | 3.0x | 426.8x |

Fastest cross-platform build: **Perry**. Smallest cross-platform output: **Compose Multiplatform**.

### Web

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-web.zip) | 0.0 s | 1 | 1.3 KB (0.7 KB gzip) | 2 | 0.0x | 1.0x |
| [HTML + JS (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-web.zip) | 0.0 s | 2 | 1.3 KB (0.7 KB gzip) | 1 | baseline | baseline |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-web.zip) | 0.0 s | 3 | 260.7 KB (58.1 KB gzip) | 3 | 4.0x | 201.5x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-web.zip) | 21.8 s | 4 | 41.95 MB (13.91 MB gzip) | 6 | 2180.0x | 32416.9x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-web.zip) | 23.9 s | 5 | 41.56 MB (13.80 MB gzip) | 5 | 2395.0x | 32116.9x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-web.zip) | 275.4 s | 6 | 12.98 MB (4.30 MB gzip) | 4 | 27543.0x | 10032.2x |

Fastest cross-platform build: **Tauri 2**. Smallest cross-platform output: **Tauri 2**.

### Overall (cross-platform frameworks only)

Score is the sum of the build-time rank and the size rank on every target. Lower is better.

| Place | Framework | Targets built | Score |
|---|---|---|---|
| 1 | Tauri 2 | 3/3 | 13 |
| 2 | Perry | 3/3 | 15 |
| 3 | Compose Multiplatform | 3/3 | 20 |
| 4 | Flock | 2/3 | 12 |
| 5 | Flutter | 2/3 | 12 |

<!-- RESULTS:END -->
