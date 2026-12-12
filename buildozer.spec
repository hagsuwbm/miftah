[app]
title = Miftah
package.name = miftah
package.domain = org.hashim
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,txt
version = 1.0.0
requirements = python3,kivy,requests,certifi,charset-normalizer,idna,urllib3
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.sdk_path = /usr/local/lib/android/sdk
android.ndk_path = /usr/local/lib/android/sdk/ndk/25.1.8937393
android.skip_update = True
android.accept_sdk_license = True
android.archs = arm64-v8a
android.allow_backup = False
p4a.bootstrap = sdl2
[buildozer]
log_level = 2
warn_on_root = 1
