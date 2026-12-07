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
| [GTK 4 (C) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-linux.zip) | 1.1 ± 0.8 s | 1 | 14.5 KB | 1 | baseline | baseline |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-linux.zip) | 16.7 ± 2.5 s | 2 | 103.34 MB | 10 | 15.1x | 7140.5x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-linux.zip) | 21.0 ± 2.9 s | 3 | 23.14 MB | 5 | 19.0x | 1599.1x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-linux.zip) | 25.1 ± 2.6 s | 4 | 139.63 MB | 12 | 22.7x | 9648.2x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-linux.zip) | 25.6 ± 3.0 s | 5 | 23.15 MB | 6 | 23.2x | 1599.4x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-linux.zip) | 49.6 ± 8.6 s | 6 | 88.99 MB | 8 | 44.8x | 6148.8x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-linux.zip) | 71.7 ± 7.4 s | 7 | 134.76 MB | 11 | 64.8x | 9311.9x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-linux.zip) | 100.5 ± 7.1 s | 8 | 3.40 MB | 2 | 90.8x | 235.3x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-linux.zip) | 115.6 ± 5.2 s | 9 | 7.29 MB | 3 | 104.5x | 503.8x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-linux.zip) | 123.6 ± 24.6 s | 10 | 24.59 MB | 7 | 111.6x | 1699.5x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-linux.zip) | 182.1 ± 26.1 s | 11 | 11.68 MB | 4 | 164.6x | 806.9x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-linux.zip) | 190.4 ± 23.8 s | 12 | 92.31 MB | 9 | 172.1x | 6378.8x |

Fastest cross-platform build: **Avalonia**. Smallest cross-platform output: **Dioxus**.

### Mobile (Android arm64)

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-android.apk) | 24.8 ± 2.2 s | 1 | 29.99 MB | 9 | 0.2x | 1683.4x |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-android.apk) | 83.6 ± 8.3 s | 2 | 22.20 MB | 8 | 0.8x | 1245.9x |
| [Kotlin (Android Views) (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-android.apk) | 104.4 ± 55.6 s | 3 | 17.8 KB | 1 | baseline | baseline |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-android.apk) | 114.3 ± 17.0 s | 4 | 6.90 MB | 3 | 1.1x | 387.5x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-android.apk) | 117.1 ± 5.2 s | 5 | 58.20 MB | 12 | 1.1x | 3267.0x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-android.apk) | 123.6 ± 16.4 s | 6 | 47.73 MB | 10 | 1.2x | 2679.1x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-android.apk) | 150.3 ± 1.7 s | 7 | 15.96 MB | 6 | 1.4x | 896.0x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-android.apk) | 164.2 ± 52.1 s | 8 | 1.38 MB | 2 | 1.6x | 77.2x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-android.apk) | 177.8 ± 22.8 s | 9 | 16.49 MB | 7 | 1.7x | 925.4x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-android.apk) | 254.3 ± 50.9 s | 10 | 8.74 MB | 5 | 2.4x | 490.5x |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-android.apk) | 347.1 ± 5.3 s | 11 | 7.61 MB | 4 | 3.3x | 427.4x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-android.apk) | 415.8 ± 17.4 s | 12 | 56.33 MB | 11 | 4.0x | 3162.0x |

Fastest cross-platform build: **Fyne**. Smallest cross-platform output: **Compose Multiplatform**.

### Web

| Build | Build time | Time rank | Output size | Size rank | Time vs native | Size vs native |
|---|---|---|---|---|---|---|
| [HTML + JS (native)](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/native-web.zip) | 0.0 ± 0.0 s | 1 | 1.3 KB (0.7 KB gzip) | 1 | baseline | baseline |
| [Tauri 2](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/tauri-web.zip) | 0.0 ± 0.0 s | 2 | 1.3 KB (0.7 KB gzip) | 2 | 1.0x | 1.0x |
| [Perry](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/perry-web.zip) | 0.0 ± 0.0 s | 3 | 260.7 KB (58.1 KB gzip) | 3 | 5.5x | 201.5x |
| [Fyne](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/fyne-web.zip) | 19.9 ± 1.3 s | 4 | 37.55 MB (12.08 MB gzip) | 9 | 2980.5x | 29015.6x |
| [Flutter](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flutter-web.zip) | 22.6 ± 2.8 s | 5 | 41.95 MB (13.91 MB gzip) | 11 | 3396.0x | 32416.9x |
| [Flock](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flock-web.zip) | 27.6 ± 4.7 s | 6 | 41.56 MB (13.80 MB gzip) | 10 | 4139.0x | 32116.9x |
| [Dioxus](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/dioxus-web.zip) | 52.6 ± 4.6 s | 7 | 789.3 KB (274.7 KB gzip) | 4 | 7887.5x | 609.9x |
| [Slint](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/slint-web.zip) | 65.3 ± 11.0 s | 8 | 4.00 MB (1.44 MB gzip) | 5 | 9788.5x | 3094.1x |
| [Avalonia](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/avalonia-web.zip) | 73.2 ± 5.8 s | 9 | 35.45 MB (21.41 MB gzip) | 8 | 10985.5x | 27392.4x |
| [Uno Platform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/uno-web.zip) | 181.0 ± 31.0 s | 10 | 84.13 MB (52.25 MB gzip) | 12 | 27151.0x | 65012.7x |
| [Flet](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/flet-web.zip) | 194.9 ± 19.7 s | 11 | 13.52 MB (4.71 MB gzip) | 7 | 29233.0x | 10450.3x |
| [Compose Multiplatform](https://github.com/VibedByKaKi/framework-bench/releases/download/latest/compose-web.zip) | 297.0 ± 10.6 s | 12 | 12.98 MB (4.30 MB gzip) | 6 | 44551.0x | 10032.2x |

Fastest cross-platform build: **Tauri 2**. Smallest cross-platform output: **Tauri 2**.

### Overall (cross-platform frameworks only)

Score is the sum of the build-time rank and the size rank on every target. Lower is better.

| Place | Framework | Targets built | Score |
|---|---|---|---|
| 1 | Tauri 2 | 3/3 | 25 |
| 2 | Slint | 3/3 | 29 |
| 3 | Dioxus | 3/3 | 30 |
| 4 | Flutter | 3/3 | 31 |
| 5 | Perry | 3/3 | 31 |
| 6 | Avalonia | 3/3 | 34 |
| 7 | Fyne | 3/3 | 35 |
| 8 | Flock | 3/3 | 37 |
| 9 | Compose Multiplatform | 3/3 | 40 |
| 10 | Uno Platform | 3/3 | 48 |
| 11 | Flet | 3/3 | 56 |

### Desktop against mobile build time

![Scatter plot of desktop build time against Android build time. Blue dots are cross-platform frameworks, the red dot is the native baseline. Bars show one standard deviation across runs. Closer to the origin is faster.](docs/build-time.svg)

### Output size against build time

![Scatter plot of combined desktop and Android output size against combined build time. Blue dots are cross-platform frameworks, the red dot is the native baseline. Bars show one standard deviation across runs. Closer to the origin is smaller and faster.](docs/size-time.svg)

Times and sizes are the mean of 3 runs, each on its own fresh runner. The value after the ± sign is the sample standard deviation, so it shows how far single runs scatter. A size without it was identical in every run. A cell marked (n=2) averages fewer runs because the others failed.

<!-- RESULTS:END -->
