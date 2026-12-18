[app]
title = My First App
package.name = myfirstapp
package.domain = org.vlad
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
android.archs = arm64-v8a
android.allow_backup = True
android.api = 33
android.minapi = 21
android.ndk = 25b
android.sdk_path = /usr/local/lib/android/sdk
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
