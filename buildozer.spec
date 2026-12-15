[app]

# App identity
title = NeonPulse Study OS
package.name = neonpulsestudyos
package.domain = org.neonpulse

# Source
source.dir = .
source.include_exts = py,json,png,jpg,jpeg,kv,wav,mp3,ogg,ttf
version = 4.0.0

# Python + Kivy only; optional voice engines in the source use runtime fallbacks.
 requirements = python3,kivy

orientation = portrait
fullscreen = 0

# Android permissions
android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.archs = arm64-v8a
android.release_artifact = aab

# Keep app data in its private app directory.

[buildozer]
log_level = 2
warn_on_root = 1
