[app]
title = VibeFlow
package.name = meuprojeto
package.domain = org.shipit
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,ttf,mp4
source.exclude_exts = spec,pyc,pyo
version = 0.1
requirements = python3==3.11.9,hostpython3==3.11.9,kivy
orientation = portrait
fullscreen = 0

android.api = 33
android.minapi = 24
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a
android.logcat_filters = *:S python:D
android.build_tools_version = 34.0.0

[buildozer]
log_level = 2
warn_on_root = 0
android.permissions = CAMERA, RECORD_AUDIO, WRITE_EXTERNAL_STORAGE, INTERNET
