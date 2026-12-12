[app]
title = Miftah
package.name = miftah
package.domain = org.hashim
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,txt
version = 2.1.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 33
android.minapi = 24
android.ndk = 25b
android.ndk_api = 24
android.archs = arm64-v8a
android.skip_update = True
android.accept_sdk_license = True
p4a.bootstrap = sdl2
[buildozer]
log_level = 2
warn_on_root = 0
p4a.branch = v2024.01.21
android.build_tools_version = 33.0.0
