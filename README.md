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
| [GTK 4 (C) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-linux.zip) | 1.2 s | 1 | 14.5 KB | 1 | baseline | baseline |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-linux.zip) | 20.2 s | 2 | 23.14 MB | 5 | 16.3x | 1599.1x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-linux.zip) | 24.2 s | 3 | 23.15 MB | 6 | 19.5x | 1599.4x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-linux.zip) | 40.2 s | 4 | 88.99 MB | 8 | 32.4x | 6148.8x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-linux.zip) | 96.5 s | 5 | 134.76 MB | 10 | 77.8x | 9311.9x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-linux.zip) | 108.9 s | 6 | 24.59 MB | 7 | 87.8x | 1699.5x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-linux.zip) | 114.0 s | 7 | 3.40 MB | 2 | 92.0x | 235.2x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-linux.zip) | 115.9 s | 8 | 7.29 MB | 3 | 93.5x | 503.5x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-linux.zip) | 157.5 s | 9 | 11.68 MB | 4 | 127.0x | 806.9x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-linux.zip) | 178.6 s | 10 | 92.31 MB | 9 | 144.0x | 6378.8x |

Fastest cross-platform build: **Flutter**. Smallest cross-platform output: **Dioxus**.

### Mobile (Android arm64)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-android.apk) | 29.9 s | 1 | 29.99 MB | 7 | 0.5x | 1683.4x |
| [Kotlin (Android Views) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-android.apk) | 65.9 s | 2 | 17.8 KB | 1 | baseline | baseline |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-android.apk) | 114.0 s | 3 | 6.95 MB | 3 | 1.7x | 389.9x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-android.apk) | 115.3 s | 4 | 58.21 MB | 9 | 1.8x | 3267.0x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-android.apk) | 194.7 s | 5 | 16.49 MB | 6 | 3.0x | 925.4x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-android.apk) | 216.9 s | 6 | 8.74 MB | 5 | 3.3x | 490.5x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-android.apk) | 227.6 s | 7 | 1.38 MB | 2 | 3.5x | 77.2x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-android.apk) | 248.0 s | 8 | 7.60 MB | 4 | 3.8x | 426.8x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-android.apk) | 447.5 s | 9 | 56.33 MB | 8 | 6.8x | 3162.0x |

Fastest cross-platform build: **Fyne**. Smallest cross-platform output: **Compose Multiplatform**.

### Web

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [HTML + JS (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-web.zip) | 0.0 s | 1 | 1.3 KB (0.7 KB gzip) | 1 | baseline | baseline |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-web.zip) | 0.0 s | 2 | 1.3 KB (0.7 KB gzip) | 2 | n/a | 1.0x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-web.zip) | 0.0 s | 3 | 260.7 KB (58.1 KB gzip) | 3 | n/a | 201.5x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-web.zip) | 20.9 s | 4 | 41.95 MB (13.91 MB gzip) | 10 | n/a | 32416.9x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-web.zip) | 23.0 s | 5 | 41.56 MB (13.80 MB gzip) | 9 | n/a | 32116.9x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-web.zip) | 26.9 s | 6 | 37.55 MB (12.08 MB gzip) | 8 | n/a | 29015.6x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-web.zip) | 54.6 s | 7 | 789.3 KB (274.6 KB gzip) | 4 | n/a | 610.0x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-web.zip) | 81.0 s | 8 | 4.00 MB (1.44 MB gzip) | 5 | n/a | 3094.2x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-web.zip) | 213.0 s | 9 | 13.52 MB (4.71 MB gzip) | 7 | n/a | 10450.0x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-web.zip) | 290.9 s | 10 | 12.98 MB (4.30 MB gzip) | 6 | n/a | 10032.2x |

Fastest cross-platform build: **Tauri 2**. Smallest cross-platform output: **Tauri 2**.

### Overall (cross-platform frameworks only)

Score is the sum of the build-time rank and the size rank on every target. Lower is better.

| Place | Framework | Targets built | Score |
|---|---|---|---|
| 1 | Tauri 2 | 3/3 | 21 |
| 2 | Dioxus | 3/3 | 25 |
| 3 | Perry | 3/3 | 25 |
| 4 | Slint | 3/3 | 26 |
| 5 | Flock | 3/3 | 28 |
| 6 | Fyne | 3/3 | 30 |
| 7 | Compose Multiplatform | 3/3 | 34 |
| 8 | Flet | 3/3 | 46 |
| 9 | Flutter | 2/3 | 17 |

<!-- RESULTS:END -->
