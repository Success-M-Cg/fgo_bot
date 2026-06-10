import subprocess
# 截屏测试脚本,最终保存到D:/fgo_bot/screen/screen_try.png
subprocess.run("adb connect 127.0.0.1:16384",shell=True)

subprocess.run("adb -s 127.0.0.1:16384 shell screencap -p /sdcard/screen_try.png")

subprocess.run("adb -s 127.0.0.1:16384 pull /sdcard/screen_try.png D:/fgo_bot/screen/screen_try.png")
