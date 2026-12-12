[![](https://shields.kaki87.net/badge/github.com-main-blue?style=flat&logo=github)](https://github.com/VibedByKaKi/framework-bench)
[![](https://shields.kaki87.net/github/stars/VibedByKaKi/framework-bench)](https://github.com/VibedByKaKi/framework-bench)

[![](https://shields.kaki87.net/badge/git.kaki87.net-mirror-green?style=flat&logo=forgejo)](https://git.kaki87.net/VibedByKaKi/framework-bench)
[![](https://shields.kaki87.net/gitea/stars/VibedByKaKi/framework-bench?gitea_url=https%3A%2F%2Fgit.kaki87.net&logo=forgejo)](https://git.kaki87.net/VibedByKaKi/framework-bench)

# VibedByKaKi/framework-bench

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

Every Linux build is packed into a self-contained AppImage by [`scripts/appimage.py`](scripts/appimage.py) after the framework's own build, so the desktop time and size include the whole runtime. The script copies every shared library the program needs into the AppImage, including the GTK, WebKitGTK, X11 and Wayland libraries. Only glibc and the graphics driver stack (libGL, libEGL, libgbm, libdrm, Vulkan) come from the host, because they have to match the machine's GPU and kernel. The host also needs FUSE to mount an AppImage. Without it, start the file with `APPIMAGE_EXTRACT_AND_RUN=1`. Because the libraries come from a GitHub-hosted `ubuntu-24.04` runner, the AppImages need glibc 2.39 or newer. After downloading one, run `chmod +x` on it.

CI checks the first run of each AppImage in an Ubuntu container that has only the graphics drivers, a font and the keyboard layout data. It starts the app on a virtual display and fails the build if the app exits or opens no window.

Every build is also attached to the [`latest` prerelease](../../releases/tag/latest). Each APK has its own package ID, and the Build column in the results links to the matching file.

iOS, Windows and macOS are not built yet.

## How it is measured

- Build time is the wall-clock time of the build command on a fresh GitHub-hosted `ubuntu-24.04` runner with caches disabled. Dependency downloads count. The desktop time includes packing the AppImage. Installing the toolchain, `flutter create`, `tauri icon`, `tauri android init` and the AppImage tools do not.
- Output size is the release deliverable on disk. It is the AppImage for desktop, the arm64 release APK for Android, and the distribution folder for web, with a gzip total next to it.
- Each build runs three times per push, each on its own fresh runner, so every run is a cold build. Tables show the mean and the sample standard deviation after the ± sign. Treat two builds whose ranges overlap as a tie.
- Tauri has no web target, so its web build only copies the frontend and ties with the native HTML baseline. That lifts its overall score, so read the per-target tables first.
- Ranks cover all builds in a target, native included. The overall score only compares cross-platform frameworks.

## Results

<!-- RESULTS:START -->

### Desktop (Linux)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [GTK 4 (C) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-linux.AppImage) | 2.6 ± 0.2 s | 1 | 12.88 MB | 3 | baseline | baseline |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-linux.AppImage) | 21.5 ± 0.4 s (n=2) | 2 | 46.86 MB | 6 | 8.3x | 3.6x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-linux.AppImage) | 25.8 ± 0.8 s | 3 | 56.66 MB | 8 | 10.0x | 4.4x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-linux.AppImage) | 27.4 ± 8.1 s | 4 | 21.19 MB | 4 | 10.6x | 1.6x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-linux.AppImage) | 30.9 ± 1.8 s | 5 | 21.19 MB | 5 | 12.0x | 1.6x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-linux.AppImage) | 64.8 ± 8.6 s | 6 | 107.04 MB | 12 | 25.1x | 8.3x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-linux.AppImage) | 91.8 ± 10.7 s | 7 | 61.18 MB | 9 | 35.5x | 4.8x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-linux.AppImage) | 119.2 ± 7.7 s | 8 | 12.86 MB | 2 | 46.1x | 1.0x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-linux.AppImage) | 131.7 ± 12.3 s (n=2) | 9 | 76.29 MB | 11 | 50.9x | 5.9x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-linux.AppImage) | 143.5 ± 24.8 s | 10 | 75.41 MB | 10 | 55.5x | 5.9x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-linux.AppImage) | 190.1 ± 28.3 s | 11 | 8.70 MB | 1 | 73.5x | 0.7x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-linux.AppImage) | 212.2 ± 23.4 s | 12 | 50.91 MB | 7 | 82.1x | 4.0x |

Fastest cross-platform build: **Avalonia**. Smallest cross-platform output: **Slint**.

### Mobile (Android arm64)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-android.apk) | 31.6 ± 5.5 s | 1 | 30.02 MB | 9 | 0.5x | 1684.9x |
| [Kotlin (Android Views) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-android.apk) | 68.4 ± 2.8 s | 2 | 17.8 KB | 1 | baseline | baseline |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-android.apk) | 85.5 ± 15.1 s | 3 | 22.20 MB | 8 | 1.3x | 1245.9x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-android.apk) | 93.5 ± 15.0 s | 4 | 6.90 MB | 3 | 1.4x | 387.4x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-android.apk) | 117.8 ± 9.1 s | 5 | 58.20 MB | 12 | 1.7x | 3267.0x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-android.apk) | 119.5 ± 15.6 s | 6 | 47.73 MB | 10 | 1.7x | 2679.1x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-android.apk) | 142.8 ± 22.1 s | 7 | 1.38 MB | 2 | 2.1x | 77.2x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-android.apk) | 148.8 ± 0.8 s (n=2) | 8 | 16.49 MB | 7 | 2.2x | 925.4x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-android.apk) | 172.8 ± 17.7 s (n=2) | 9 | 15.96 MB | 6 | 2.5x | 896.0x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-android.apk) | 237.7 ± 15.5 s | 10 | 8.74 MB | 5 | 3.5x | 490.5x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-android.apk) | 311.7 ± 5.8 s | 11 | 7.60 MB | 4 | 4.6x | 426.5x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-android.apk) | 403.4 ± 4.7 s (n=2) | 12 | 56.34 MB | 11 | 5.9x | 3162.2x |

Fastest cross-platform build: **Fyne**. Smallest cross-platform output: **Compose Multiplatform**.

### Web

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-web.zip) | 0.0 ± 0.0 s | 1 | 1.3 KB (0.7 KB gzip) | 2 | 0.0x | 1.0x |
| [HTML + JS (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-web.zip) | 0.0 ± 0.0 s | 2 | 1.3 KB (0.7 KB gzip) | 1 | baseline | baseline |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-web.zip) | 0.1 ± 0.0 s | 3 | 260.7 KB (58.1 KB gzip) | 3 | 16.0x | 201.5x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-web.zip) | 20.3 ± 0.5 s | 4 | 41.95 MB (13.91 MB gzip) | 11 | 6092.0x | 32417.4x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-web.zip) | 23.2 ± 4.8 s | 5 | 37.59 MB (12.09 MB gzip) | 9 | 6972.0x | 29046.5x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-web.zip) | 23.5 ± 0.5 s | 6 | 41.56 MB (13.80 MB gzip) | 10 | 7038.0x | 32116.9x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-web.zip) | 49.7 ± 5.6 s | 7 | 786.0 KB (273.7 KB gzip) | 4 | 14909.0x | 607.4x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-web.zip) | 58.3 ± 4.3 s | 8 | 3.99 MB (1.43 MB gzip) | 5 | 17480.0x | 3086.3x |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-web.zip) | 69.9 ± 3.1 s | 9 | 35.45 MB (21.41 MB gzip) | 8 | 20965.0x | 27394.8x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-web.zip) | 171.8 ± 4.5 s | 10 | 13.53 MB (4.71 MB gzip) | 7 | 51530.0x | 10454.5x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-web.zip) | 172.7 ± 13.1 s | 11 | 84.13 MB (52.25 MB gzip) | 12 | 51808.0x | 65013.3x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-web.zip) | 333.5 ± 57.8 s | 12 | 12.98 MB (4.30 MB gzip) | 6 | 100051.0x | 10032.2x |

Fastest cross-platform build: **Tauri 2**. Smallest cross-platform output: **Tauri 2**.

### Overall (cross-platform frameworks only)

Score is the sum of the build-time rank and the size rank on every target. Lower is better.

| Place | Framework | Targets built | Score |
|---|---|---|---|
| 1 | Slint | 3/3 | 27 |
| 2 | Avalonia | 3/3 | 30 |
| 3 | Fyne | 3/3 | 30 |
| 4 | Flutter | 3/3 | 32 |
| 5 | Tauri 2 | 3/3 | 33 |
| 6 | Flock | 3/3 | 35 |
| 7 | Perry | 3/3 | 35 |
| 8 | Compose Multiplatform | 3/3 | 37 |
| 9 | Dioxus | 3/3 | 40 |
| 10 | Uno Platform | 3/3 | 44 |
| 11 | Flet | 3/3 | 53 |

### Desktop against mobile build time

![Scatter plot of desktop build time against Android build time. Blue dots are cross-platform frameworks, the red dot is the native baseline. Bars show one standard deviation across runs. Closer to the origin is faster.](docs/build-time.svg)

### Output size against build time

![Scatter plot of combined desktop and Android output size against combined build time. Blue dots are cross-platform frameworks, the red dot is the native baseline. Bars show one standard deviation across runs. Closer to the origin is smaller and faster.](docs/size-time.svg)

Times and sizes are the mean of 3 runs, each on its own fresh runner. The value after the ± sign is the sample standard deviation, so it shows how far single runs scatter. A size without it was identical in every run. A cell marked (n=2) averages fewer runs because the others failed.

<!-- RESULTS:END -->
