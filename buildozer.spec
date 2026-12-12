[app]
title = Miftah
package.name = miftah
package.domain = org.hashim
source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas,txt
version = 2.1.1
requirements = python3,kivy==2.3.1,requests,certifi,charset-normalizer,idna,urllib3
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 35
android.minapi = 23
android.ndk = 28c
android.ndk_api = 21
android.archs = arm64-v8a
android.sdk_path = /usr/local/lib/android/sdk
android.ndk_path = /usr/local/lib/android/sdk/ndk/28.2.13676358
android.skip_update = True
android.accept_sdk_license = True
p4a.bootstrap = sdl2
[buildozer]
log_level = 2
warn_on_root = 1
