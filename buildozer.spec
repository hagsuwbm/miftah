[app]
title = Miftah
package.name = miftah
package.domain = org.hashim
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,txt
version = 1.0.0
requirements = python3,kivy==2.3.1
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 33
android.minapi = 21
android.ndk = 28c
android.archs = arm64-v8a
p4a.bootstrap = sdl2
[buildozer]
log_level = 2
warn_on_root = 1
android.accept_sdk_license = True
android.build_tools_version = 35.0.0
