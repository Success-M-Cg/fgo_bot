import subprocess
from . import wait_for # 从当前文件夹下导入模块
import time
import config
def swipe():
    """
    简单滑动屏幕并在这之后进行截图保存,确保规定时间内(用了wait_for)保存到路径后退出函数
    """
    subprocess.run(f"adb -s {config.ADB_SERVER} shell input swipe 1250 1000 1250 150 850",shell=True)
    time.sleep(0.5)
    subprocess.run(f"adb -s {config.ADB_SERVER} shell screencap -p /sdcard/screen.png",shell=True)
    subprocess.run(f"adb -s {config.ADB_SERVER} pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
    while 1:
        if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
            return