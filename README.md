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
| [GTK 4 (C) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-linux.AppImage) | 3.5 ± 1.1 s | 1 | 12.88 MB | 3 | baseline | baseline |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-linux.AppImage) | 22.0 ± 2.9 s | 2 | 46.86 MB | 6 | 6.4x | 3.6x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-linux.AppImage) | 30.2 ± 3.2 s | 3 | 56.64 MB | 8 | 8.7x | 4.4x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-linux.AppImage) | 31.9 ± 8.9 s | 4 | 21.19 MB | 5 | 9.2x | 1.6x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-linux.AppImage) | 33.7 ± 9.6 s | 5 | 21.18 MB | 4 | 9.7x | 1.6x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-linux.AppImage) | 61.9 ± 10.5 s | 6 | 107.04 MB | 12 | 17.8x | 8.3x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-linux.AppImage) | 79.5 ± 5.8 s | 7 | 61.18 MB | 9 | 22.9x | 4.8x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-linux.AppImage) | 126.7 ± 21.2 s | 8 | 76.29 MB | 11 | 36.5x | 5.9x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-linux.AppImage) | 138.4 ± 21.8 s | 9 | 12.84 MB | 2 | 39.9x | 1.0x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-linux.AppImage) | 148.2 ± 26.0 s | 10 | 75.42 MB | 10 | 42.7x | 5.9x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-linux.AppImage) | 161.8 ± 2.1 s | 11 | 8.69 MB | 1 | 46.6x | 0.7x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-linux.AppImage) | 205.5 ± 17.7 s | 12 | 50.90 MB | 7 | 59.2x | 4.0x |

Fastest cross-platform build: **Avalonia**. Smallest cross-platform output: **Slint**.

### Mobile (Android arm64)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-android.apk) | 29.2 ± 2.8 s | 1 | 29.99 MB | 9 | 0.4x | 1683.4x |
| [Kotlin (Android Views) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-android.apk) | 71.0 ± 13.1 s | 2 | 17.8 KB | 1 | baseline | baseline |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-android.apk) | 89.2 ± 10.1 s | 3 | 22.20 MB | 8 | 1.3x | 1245.9x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-android.apk) | 90.1 ± 6.6 s | 4 | 6.91 MB | 3 | 1.3x | 387.8x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-android.apk) | 106.7 ± 3.3 s | 5 | 47.73 MB | 10 | 1.5x | 2679.1x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-android.apk) | 137.8 ± 23.1 s | 6 | 58.20 MB | 12 | 1.9x | 3267.0x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-android.apk) | 157.4 ± 19.2 s | 7 | 15.96 MB | 6 | 2.2x | 896.0x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-android.apk) | 171.7 ± 50.0 s | 8 | 1.38 MB | 2 | 2.4x | 77.2x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-android.apk) | 173.0 ± 26.8 s (n=2) | 9 | 16.49 MB | 7 | 2.4x | 925.4x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-android.apk) | 234.8 ± 10.2 s | 10 | 8.74 MB | 5 | 3.3x | 490.5x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-android.apk) | 314.7 ± 53.2 s | 11 | 7.62 MB | 4 | 4.4x | 427.6x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-android.apk) | 459.5 ± 70.3 s | 12 | 56.34 MB | 11 | 6.5x | 3162.1x |

Fastest cross-platform build: **Fyne**. Smallest cross-platform output: **Compose Multiplatform**.

### Web

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [HTML + JS (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-web.zip) | 0.0 ± 0.0 s | 1 | 1.3 KB (0.7 KB gzip) | 1 | baseline | baseline |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-web.zip) | 0.0 ± 0.0 s | 2 | 1.3 KB (0.7 KB gzip) | 2 | n/a | 1.0x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-web.zip) | 0.0 ± 0.0 s | 3 | 260.7 KB (58.1 KB gzip) | 3 | n/a | 201.5x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-web.zip) | 21.8 ± 4.8 s | 4 | 37.55 MB (12.08 MB gzip) | 9 | n/a | 29015.6x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-web.zip) | 24.1 ± 0.9 s | 5 | 41.56 MB (13.80 MB gzip) | 10 | n/a | 32116.9x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-web.zip) | 26.5 ± 2.9 s | 6 | 41.95 MB (13.91 MB gzip) | 11 | n/a | 32416.9x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-web.zip) | 56.9 ± 7.7 s | 7 | 788.8 KB (274.7 KB gzip) | 4 | n/a | 609.6x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-web.zip) | 60.8 ± 10.6 s | 8 | 4.00 MB (1.44 MB gzip) | 5 | n/a | 3094.0x |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-web.zip) | 77.7 ± 8.6 s | 9 | 35.45 MB (21.41 MB gzip) | 8 | n/a | 27392.4x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-web.zip) | 168.5 ± 44.2 s | 10 | 84.13 MB (52.25 MB gzip) | 12 | n/a | 65012.7x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-web.zip) | 174.1 ± 3.9 s | 11 | 13.52 MB (4.71 MB gzip) | 7 | n/a | 10450.7x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-web.zip) | 290.4 ± 20.8 s | 12 | 12.98 MB (4.30 MB gzip) | 6 | n/a | 10032.2x |

Fastest cross-platform build: **Tauri 2**. Smallest cross-platform output: **Tauri 2**.

### Overall (cross-platform frameworks only)

Score is the sum of the build-time rank and the size rank on every target. Lower is better.

| Place | Framework | Targets built | Score |
|---|---|---|---|
| 1 | Slint | 3/3 | 27 |
| 2 | Avalonia | 3/3 | 30 |
| 3 | Fyne | 3/3 | 30 |
| 4 | Flutter | 3/3 | 33 |
| 5 | Tauri 2 | 3/3 | 33 |
| 6 | Flock | 3/3 | 34 |
| 7 | Perry | 3/3 | 36 |
| 8 | Compose Multiplatform | 3/3 | 38 |
| 9 | Dioxus | 3/3 | 39 |
| 10 | Uno Platform | 3/3 | 42 |
| 11 | Flet | 3/3 | 54 |

### Desktop against mobile build time

![Scatter plot of desktop build time against Android build time. Blue dots are cross-platform frameworks, the red dot is the native baseline. Bars show one standard deviation across runs. Closer to the origin is faster.](docs/build-time.svg)

### Output size against build time

![Scatter plot of combined desktop and Android output size against combined build time. Blue dots are cross-platform frameworks, the red dot is the native baseline. Bars show one standard deviation across runs. Closer to the origin is smaller and faster.](docs/size-time.svg)

Times and sizes are the mean of 3 runs, each on its own fresh runner. The value after the ± sign is the sample standard deviation, so it shows how far single runs scatter. A size without it was identical in every run. A cell marked (n=2) averages fewer runs because the others failed.

<!-- RESULTS:END -->
