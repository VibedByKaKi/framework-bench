#!/usr/bin/env bash
# Maven Central rate-limits shared CI runner addresses (HTTP 429). Put Google's mirror first in every
# repository list so Gradle only falls back to the real hosts for artifacts the mirror does not have.
set -euo pipefail
mkdir -p "$HOME/.gradle/init.d"
cat > "$HOME/.gradle/init.d/mirror.gradle" <<'G'
def mirror = 'https://maven-central.storage-download.googleapis.com/maven2/'
beforeSettings { settings ->
    settings.pluginManagement.repositories {
        maven { name = 'mirror'; url = mirror }
        gradlePluginPortal()
    }
    settings.dependencyResolutionManagement.repositories { maven { name = 'mirror'; url = mirror } }
}
allprojects {
    buildscript.repositories { maven { name = 'mirror'; url = mirror } }
    // Generated projects such as Tauri's declare repositories in buildSrc itself.
    if (projectDir.name == 'buildSrc') {
        repositories { maven { name = 'mirror'; url = mirror } }
    }
}
G
