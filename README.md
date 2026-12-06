# framework-bench

Builds the same GUI app, a "guess the random number" game, with each cross-platform framework and with a native toolchain on each platform. GitHub Actions times every build, measures the output, ranks the results and rewrites the table below.

## What is built

| Build | Desktop (Linux) | Android (arm64) | Web |
|---|---|---|---|
| [Flutter](https://github.com/flutter/flutter) | `flutter build linux` | `flutter build apk` | `flutter build web` |
| [Flock](https://github.com/join-the-flock/flock) (community Flutter fork) | same commands, Flock SDK | same | same |
| [Tauri 2](https://github.com/tauri-apps/tauri) | `tauri build --no-bundle` | `tauri android build` | copy of the web frontend (Tauri has no web target) |
| [Compose Multiplatform](https://github.com/JetBrains/compose-multiplatform) | `createDistributable` | `assembleRelease` | Kotlin/Wasm distribution |
| [Perry](https://github.com/PerryTS/perry) (TypeScript to native) | `perry --target linux` | `perry --target android` plus Perry's Gradle template | `perry --target web` |
| [Dioxus](https://github.com/DioxusLabs/dioxus) | `dx build --platform linux` | `dx bundle --platform android` | `dx build --platform web` |
| [Fyne](https://github.com/fyne-io/fyne) | `go build` | `fyne package -os android/arm64` | `fyne package -os wasm` |
| [Flet](https://github.com/flet-dev/flet) | `flet build linux` | `flet build apk` | `flet build web` |
| [Slint](https://github.com/slint-ui/slint) | `cargo build` | `cargo apk build` | `cargo build` for wasm32 plus `wasm-bindgen` |
| [Avalonia](https://github.com/AvaloniaUI/Avalonia) | `dotnet publish` (self-contained) | `dotnet publish` (android) | `dotnet publish` (browser) |
| [Uno Platform](https://github.com/unoplatform/uno) | `dotnet publish` (desktop, self-contained) | `dotnet publish` (android) | `dotnet publish` (browserwasm) |
| Native baseline | GTK 4 in C | Kotlin with Android Views | HTML and JS, no build step |

Left out: Lynx has no desktop target and Valdi has no Linux or web target. .NET MAUI and React Native have no official Linux desktop target. None of them covers all three platforms from one codebase.

Every build is also attached to the [`latest` prerelease](../../releases/tag/latest). Each APK has its own package ID, and the Build column in the results links to the matching file.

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
| [GTK 4 (C) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-linux.zip) | 0.5 s | 1 | 14.5 KB | 1 | baseline | baseline |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-linux.zip) | 14.3 s | 2 | 103.34 MB | 10 | 28.7x | 7140.5x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-linux.zip) | 19.5 s | 3 | 139.63 MB | 12 | 38.9x | 9648.2x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-linux.zip) | 27.2 s | 4 | 23.14 MB | 5 | 54.5x | 1599.1x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-linux.zip) | 32.1 s | 5 | 23.15 MB | 6 | 64.3x | 1599.4x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-linux.zip) | 55.1 s | 6 | 88.99 MB | 8 | 110.2x | 6148.8x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-linux.zip) | 66.9 s | 7 | 134.76 MB | 11 | 133.8x | 9311.9x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-linux.zip) | 108.4 s | 8 | 24.59 MB | 7 | 216.8x | 1699.5x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-linux.zip) | 114.3 s | 9 | 3.40 MB | 2 | 228.7x | 235.3x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-linux.zip) | 119.1 s | 10 | 7.29 MB | 3 | 238.1x | 503.8x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-linux.zip) | 182.6 s | 11 | 92.31 MB | 9 | 365.2x | 6378.8x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-linux.zip) | 201.8 s | 12 | 11.68 MB | 4 | 403.6x | 806.9x |

Fastest cross-platform build: **Avalonia**. Smallest cross-platform output: **Dioxus**.

### Mobile (Android arm64)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-android.apk) | 26.3 s | 1 | 29.99 MB | 9 | 0.4x | 1683.4x |
| [Kotlin (Android Views) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-android.apk) | 62.6 s | 2 | 17.8 KB | 1 | baseline | baseline |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-android.apk) | 74.0 s | 3 | 6.95 MB | 3 | 1.2x | 390.0x |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-android.apk) | 99.0 s | 4 | 22.20 MB | 8 | 1.6x | 1245.9x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-android.apk) | 139.6 s | 5 | 58.21 MB | 11 | 2.2x | 3267.0x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-android.apk) | 148.9 s | 6 | 15.96 MB | 6 | 2.4x | 896.0x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-android.apk) | 165.4 s | 7 | 16.49 MB | 7 | 2.6x | 925.4x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-android.apk) | 222.6 s | 8 | 1.38 MB | 2 | 3.6x | 77.2x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-android.apk) | 231.1 s | 9 | 8.74 MB | 5 | 3.7x | 490.5x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-android.apk) | 252.5 s | 10 | 7.61 MB | 4 | 4.0x | 427.4x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-android.apk) | 400.4 s | 11 | 56.34 MB | 10 | 6.4x | 3162.1x |

Fastest cross-platform build: **Fyne**. Smallest cross-platform output: **Compose Multiplatform**.

### Web

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [HTML + JS (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-web.zip) | 0.0 s | 1 | 1.3 KB (0.7 KB gzip) | 1 | baseline | baseline |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-web.zip) | 0.0 s | 2 | 1.3 KB (0.7 KB gzip) | 2 | n/a | 1.0x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-web.zip) | 0.1 s | 3 | 260.7 KB (58.1 KB gzip) | 3 | n/a | 201.5x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-web.zip) | 21.1 s | 4 | 41.95 MB (13.91 MB gzip) | 11 | n/a | 32416.9x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-web.zip) | 21.8 s | 5 | 37.55 MB (12.08 MB gzip) | 9 | n/a | 29015.6x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-web.zip) | 24.7 s | 6 | 41.56 MB (13.80 MB gzip) | 10 | n/a | 32116.9x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-web.zip) | 55.2 s | 7 | 4.00 MB (1.44 MB gzip) | 5 | n/a | 3094.1x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-web.zip) | 63.5 s | 8 | 789.3 KB (274.7 KB gzip) | 4 | n/a | 609.9x |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-web.zip) | 68.5 s | 9 | 35.45 MB (21.41 MB gzip) | 8 | n/a | 27392.5x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-web.zip) | 148.8 s | 10 | 13.52 MB (4.71 MB gzip) | 7 | n/a | 10450.5x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-web.zip) | 264.5 s | 11 | 12.98 MB (4.30 MB gzip) | 6 | n/a | 10032.2x |

Fastest cross-platform build: **Tauri 2**. Smallest cross-platform output: **Tauri 2**.

### Overall (cross-platform frameworks only)

Score is the sum of the build-time rank and the size rank on every target. Lower is better.

| Place | Framework | Targets built | Score |
|---|---|---|---|
| 1 | Tauri 2 | 3/3 | 25 |
| 2 | Slint | 3/3 | 28 |
| 3 | Flutter | 3/3 | 30 |
| 4 | Perry | 3/3 | 30 |
| 5 | Dioxus | 3/3 | 31 |
| 6 | Fyne | 3/3 | 34 |
| 7 | Avalonia | 3/3 | 35 |
| 8 | Flock | 3/3 | 35 |
| 9 | Compose Multiplatform | 3/3 | 39 |
| 10 | Flet | 3/3 | 52 |
| 11 | Uno Platform | 1/3 | 13 |

### Desktop against mobile build time

![Scatter plot of desktop build time against Android build time. Blue dots are cross-platform frameworks, the red dot is the native baseline. Closer to the origin is faster.](docs/build-time.svg)

<!-- RESULTS:END -->
