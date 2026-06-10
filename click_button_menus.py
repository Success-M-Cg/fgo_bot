import subprocess
from myfun import find_button
from myfun import wait_for

subprocess.run("adb connect 127.0.0.1:16384",shell=True)

subprocess.run("adb -s 127.0.0.1:16384 shell screencap -p /sdcard/screen.png",shell=True)
print("截图完成")

subprocess.run("adb -s 127.0.0.1:16384 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
    print("拉取完成")

    result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/menus.png")

    if result:
        print(f"找到按钮,坐标:{result}")

        subprocess.run(f"adb -s 127.0.0.1:16384 shell input tap {result[0]} {result[1]}")

        print("点击成功")
    else:
        print("未找到按钮")