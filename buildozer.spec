[app]
title = Miftah
package.name = miftah
package.domain = org.miftah
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf
version = 0.1
requirements = python3==3.11.3,kivy==2.3.0,pillow
orientation = portrait
fullscreen = 0
android.permissions = INTERNET
android.api = 33
android.minapi = 24
android.sdk = 33
android.ndk = 25b
android.ndk_api = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
p4a.bootstrap = sdl2
p4a.branch = develop
android.skip_update = True
[buildozer]
log_level = 2
warn_on_root = 1
