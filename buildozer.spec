[app]
title = Neon Dodge
package.name = neondodge
package.domain = org.akklyteam
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0
requirements = hostpython3==3.11.6,python3==3.11.6,setuptools,cython==0.29.36,pygame==2.6.1
orientation = portrait
fullscreen = 1
icon.filename = %(source.dir)s/icon.png
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 34
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
android.accept_sdk_license = True
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 1
