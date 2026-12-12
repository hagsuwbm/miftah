[app]
title = Miftah - مِفتاح
package.name = miftah
package.domain = org.hashim
source.dir = .
entrypoint = main.py
source.include_exts = py,png,jpg,kv,atlas,txt
version = 2.1
requirements = python3,kivy,requests,certifi,charset-normalizer,idna,urllib3
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

[buildozer]
log_level = 2
warn_on_root = 1
icon.filename = icon.png
android.api = 33
android.ndk = 25b
android.skip_update = True
