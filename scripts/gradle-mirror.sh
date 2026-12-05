#!/usr/bin/env bash
# Maven Central rate-limits shared CI runner addresses (HTTP 429). Put Google's mirror first in every
# repository list so Gradle only falls back to the real hosts for artifacts the mirror does not have.
set -euo pipefail
mkdir -p "$HOME/.gradle/init.d"
cat > "$HOME/.gradle/init.d/mirror.gradle" <<'G'
def mirror = 'https://maven-central.storage-download.googleapis.com/maven2/'
def central = 'https://repo.maven.apache.org/maven2'
// Repositories a project declares itself (Tauri's generated Android project) are pointed at the mirror too.
def redirect = { repos ->
    repos.all { r ->
        if (r instanceof MavenArtifactRepository && r.url.toString().startsWith(central)) { r.setUrl(mirror) }
    }
}
beforeSettings { settings ->
    redirect(settings.pluginManagement.repositories)
    redirect(settings.dependencyResolutionManagement.repositories)
    settings.pluginManagement.repositories {
        maven { name = 'mirror'; url = mirror }
        gradlePluginPortal()
    }
    settings.dependencyResolutionManagement.repositories { maven { name = 'mirror'; url = mirror } }
}
allprojects {
    redirect(repositories)
    redirect(buildscript.repositories)
    buildscript.repositories { maven { name = 'mirror'; url = mirror } }
    // Generated projects such as Tauri's declare repositories in buildSrc itself.
    if (projectDir.name == 'buildSrc') {
        repositories { maven { name = 'mirror'; url = mirror } }
    }
}
G
