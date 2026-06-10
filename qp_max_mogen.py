# import subprocess
# import cv2
# import time
# from myfun import find_button
# from myfun import swipe
# from myfun import wait_for

# subprocess.run("adb connect 127.0.0.1:16385",shell=True)

# # 找到迦勒底之门并点击
# #1.完整拉取之后得到迦勒底之门的坐标
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1: # 反复确认拉取完成
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#         result_chaldea = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/chaldea_door.png") 
#         break
# #2.点击迦勒底之门
# subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result_chaldea[0]} {result_chaldea[1]}",shell=True)

# # 滑动查找每日任务的位置并点击
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 确保图片正常拉取,确保正确匹配界面
#         if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/chaldea_doorin.png"): # 确保成功进入迦勒底之门界面(抵消\过程帧\的影响)
#             while True:
#                 result_daily_task = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/daily_task.png") # 获取日常任务坐标
#                 if result_daily_task: # 找到了则点击
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result_daily_task[0]} {result_daily_task[1]}",shell=True)
#                     break
#                 else: # 没找到滑动屏幕,滑动后截图
#                     swipe.swipe()
#             break # 找到并点击按钮之后退出最外层的循环
#     # 图片没有正常拉取时必定截图,之后重新进行外层循环
#     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 滑动每日任务,找到最高收益的量子本并点击进入(与上面的过程类似)
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#         if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/daily_taskin.png"): # 确保过程帧不会影响程序运行
#             while True:
#                 screen = cv2.imread("D:/fgo_bot/template/daily_taskin.png")
#                 template = cv2.imread("D:/fgo_bot/template/qpbook_max.png")
#                 result = cv2.matchTemplate(screen,template,cv2.TM_CCOEFF_NORMED)
#                 _,max_val,_,_ = cv2.minMaxLoc(result)
#                 print(f"最大匹配度:{max_val}")
#                 result_qpbook_max = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/qpbook_max.png",0.98)
#                 if result_qpbook_max:
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result_qpbook_max[0]} {result_qpbook_max[1]}",shell=True)
#                     time.sleep(1)
#                     break
#                 else:
#                     swipe.swipe()
#                 continue
#             break
#     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 确保所选职业为暗杀者
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#         if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/assist_fight.png",0.95): # 确保过程帧不会影响程序运行
#             while True:
#                 result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/ass.png",0.85)
#                 if result:
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                     time.sleep(1)
#                     break
#                 else:
#                     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                     while 1:
#                         if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#                             break
#             break
#     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# # 滑动助战选择页面,找到符合条件(斯卡娅+蒙娜丽莎)的目标
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#         if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/ass_in.png",0.9): # 暂定修改为暗杀者图标高亮匹配
#             while True:
#                 result_skaya_lisa = find_button.find_servant("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/skaya_lisa.png",0.9)
#                 if result_skaya_lisa:
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result_skaya_lisa[0]} {result_skaya_lisa[1]}",shell=True)
#                     break
#                 else:
#                     swipe.swipe()
#                 continue
#             break
#     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# # 确认编队界面之后,点击开始任务
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#         if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/team_striker.png"): # 确保过程帧不会影响程序运行
#             while True:
#                 result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/start_task.png",0.95)
#                 if result:
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                     break
#                 else:
#                     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                     while 1:
#                         if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#                             break
#             break
#     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # ============依次点击从者技能==========
# # 第一回合内
# # 摩根一技能
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         while 1:
#             if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/qp_rd1.png"): # 确保进入第一回合
#                 if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_in.png",1,0.9): # 确保摩根的人物加技能图像完全显现
#                     result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_allin.png",1)
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                     time.sleep(0.2)
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                     time.sleep(0.2)
#                     break
#                 else:
#                     time.sleep(0.5)
#                     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#             else:
#                 subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                 subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                 while 1:
#                         if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#                             break
#         break
#     else:
#         subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#         subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 摩根二技能
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_allin.png",2):
#             result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_allin.png",2)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.5)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True) # 挑选摩根作为目标
#             time.sleep(0.2)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.2)
#             break
#         else:
#             time.sleep(0.5)
#             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 两个斯卡娅分别开三技能
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/two_skayain.png",3):
#             result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/two_skayain.png",3)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.5)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True) # 挑选摩根作为目标
#             time.sleep(0.2)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True)
#             time.sleep(0.2)
#             break
#         else:
#             time.sleep(0.5)
#             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/two_skayain.png",6):
#             result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/two_skayain.png",6)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.5)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True) # 挑选摩根作为目标
#             time.sleep(0.2)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.2)
#             break
#         else:
#             time.sleep(0.5)
#             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 摩根开大
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#         if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png"):
#             result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png") # 找到攻击按钮后点击(此处为动态监测)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.2)
#             while 1: # 由于点击攻击按钮之后与选卡界面存在过渡帧,利用循环动态检测是否可操作
#                 if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#                     if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_np.png"): # 利用宝具卡查看是否可操作 
#                         result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_np.png") # 找到摩根宝具卡后点击 实际上也可以用固定坐标
#                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                         time.sleep(0.2)
#                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 170 745",shell=True)
#                         time.sleep(0.2)
#                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 550 745",shell=True)
#                         time.sleep(0.2)
#                         break
#                     else:
#                         time.sleep(0.5)
#                         subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                         subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                         continue
#                 else:
#                     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#             break
#         else:
#             time.sleep(0.5)
#             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# time.sleep(20) # 固定缓冲时间,用来等待宝具动画和回合切换

# # 第二回合
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         while 1:
#             if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/qp_rd2.png",0.9): # 确保进入第二回合
#                 subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                 subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                 while 1:
#                     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#                         if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/two_skayain.png",1):
#                             result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/two_skayain.png",1)
#                             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                             time.sleep(0.5)
#                             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True) # 挑选摩根作为目标
#                             time.sleep(0.2)
#                             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True)
#                             time.sleep(0.2)
#                             break
#                         else:
#                             time.sleep(0.5)
#                             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                             continue
#                 subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                 subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                 while 1:
#                     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#                         if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/two_skayain.png",4):
#                             result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/two_skayain.png",4)
#                             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                             time.sleep(0.5)
#                             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True) # 挑选摩根作为目标
#                             time.sleep(0.2)
#                             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True)
#                             time.sleep(0.2)
#                             break
#                         else:
#                             time.sleep(0.5)
#                             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                             continue
#                 break
#             else:
#                 time.sleep(0.5)
#                 subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                 subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#         break
#     else:
#         subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#         subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 摩根开大
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#         if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png"):
#             result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png") # 找到攻击按钮后点击(此处为动态监测)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.2)
#             while 1: # 由于点击攻击按钮之后与选卡界面存在过渡帧,利用循环动态检测是否可操作
#                 if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#                     if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_np.png"): # 利用宝具卡查看是否可操作 
#                         result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_np.png") # 找到摩根宝具卡后点击 实际上也可以用固定坐标
#                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                         time.sleep(0.2)
#                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 170 745",shell=True)
#                         time.sleep(0.2)
#                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 550 745",shell=True)
#                         time.sleep(0.2)
#                         break
#                     else:
#                         time.sleep(0.5)
#                         subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                         subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                 else:
#                     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#             break
#         else:
#             time.sleep(0.5)
#             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# time.sleep(20) # 固定缓冲时间,用来等待宝具动画和回合切换


# # 第三回合
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         while 1:
#             if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/qp_rd3.png",0.9): # 确保进入第三回合
#                 subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                 subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                 while 1:
#                     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#                         if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/master_skill.png"):
#                             result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/master_skill.png")
#                             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                             time.sleep(0.5)
#                             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                             while 1:
#                                 if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#                                     if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/exchange.png"):
#                                         result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/exchange.png")
#                                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                                         time.sleep(0.5)
#                                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 820 520",shell=True)
#                                         time.sleep(0.2)
#                                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 1130 520",shell=True)
#                                         time.sleep(0.2)
#                                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 940 960",shell=True)
#                                         time.sleep(0.2)
#                                         break
#                                     else:
#                                         time.sleep(0.5)
#                                         subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                                         subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                                         continue
#                         else:
#                             time.sleep(0.5)
#                             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                             continue
#                     break
#             else:
#                 time.sleep(0.5)
#                 subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                 subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                 continue
#             break
#         break
#     else:
#         subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#         subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 水斯卡哈二技能
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         while 1:
#             if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/qp_rd3.png"): # 确保进入第三回合
#                 if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_in.png",1,0.9): # 确保摩根的人物加技能图像完全显现
#                     result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/sikaha_allin.png",2)
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                     time.sleep(0.2)
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                     time.sleep(0.2)
#                     break
#                 else:
#                     time.sleep(0.5)
#                     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#             else:
#                 subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                 subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                 while 1:
#                         if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#                             break
#         break
#     else:
#         subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#         subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 水斯卡哈三技能
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/sikaha_allin.png",3):
#             result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/sikaha_allin.png",3)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.5)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True) # 挑选摩根作为目标
#             time.sleep(0.2)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.2)
#             break
#         else:
#             time.sleep(0.5)
#             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 摩根一技能
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         while 1:
#             if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/qp_rd3.png"): # 确保进入第一回合
#                 if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_in.png",1,0.9): # 确保摩根的人物加技能图像完全显现 以此为依据确保能够正常点击
#                     result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_allin.png",1,0.7)
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                     time.sleep(0.2)
#                     subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                     time.sleep(0.2)
#                     break
#                 else:
#                     time.sleep(0.5)
#                     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#             else:
#                 subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                 subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                 while 1:
#                         if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#                             break
#         break
#     else:
#         subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#         subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # 摩根二技能
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
#         if find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_allin.png",2,0.7):
#             result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_allin.png",2,0.7)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.5)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 490 580",shell=True) # 挑选摩根作为目标
#             time.sleep(0.2)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.2)
#             break
#         else:
#             time.sleep(0.5)
#             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)


# # 摩根开大
# subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
# subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
# while 1:
#     if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#         if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png"):
#             result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png") # 找到攻击按钮后点击(此处为动态监测)
#             subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#             time.sleep(0.2)
#             while 1: # 由于点击攻击按钮之后与选卡界面存在过渡帧,利用循环动态检测是否可操作
#                 if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
#                     if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_np.png"): # 利用宝具卡查看是否可操作 
#                         result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/mogen_np.png") # 找到摩根宝具卡后点击 实际上也可以用固定坐标
#                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap {result[0]} {result[1]}",shell=True)
#                         time.sleep(0.2)
#                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 170 745",shell=True)
#                         time.sleep(0.2)
#                         subprocess.run(f"adb -s 127.0.0.1:16385 shell input tap 550 745",shell=True)
#                         time.sleep(0.2)
#                         break
#                     else:
#                         time.sleep(0.5)
#                         subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                         subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#                 else:
#                     subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#                     subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)
#             break
#         else:
#             time.sleep(0.5)
#             subprocess.run("adb -s 127.0.0.1:16385 shell screencap -p /sdcard/screen.png",shell=True)
#             subprocess.run("adb -s 127.0.0.1:16385 pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

# # ============函数封装版本,无循环通关===============
# import subprocess
# import cv2
# import time
# from myfun import find_button
# from myfun import swipe
# from myfun import wait_for

# import battle
# import config
# battle.connect()
# # 找到迦勒底之门并点击
# battle.prtsc_pull()
# battle.wait_find_click("D:/fgo_bot/template/chaldea_door.png","D:/fgo_bot/template/chaldea_door.png")
# # 滑动查找每日任务的位置并点击
# battle.prtsc_pull()
# battle.wait_find_click("D:/fgo_bot/template/chaldea_doorin.png","D:/fgo_bot/template/daily_task.png")
# # 滑动每日任务,找到最高收益的量子本并点击进入(与上面的过程类似)
# battle.prtsc_pull()
# battle.wait_find_click("D:/fgo_bot/template/daily_taskin.png","D:/fgo_bot/template/qpbook_max.png",ti=3,thre=0.98)
# # 确保所选职业为暗杀者
# battle.prtsc_pull()
# battle.wait_find_click("D:/fgo_bot/template/assist_fight.png","D:/fgo_bot/template/ass.png",ti=1,thre=0.85,thre_tr=0.95,oper=2)
# # 滑动助战选择页面,找到符合条件(斯卡娅+蒙娜丽莎)的目标
# battle.prtsc_pull()
# battle.wait_find_click("D:/fgo_bot/template/ass_in.png","D:/fgo_bot/template/skaya_lisa.png",ti=0.2,thre_tr=0.9,seek_oper=find_button.find_servant)
# # 确认编队界面之后,点击开始任务
# battle.prtsc_pull()
# battle.wait_find_click("D:/fgo_bot/template/team_striker.png","D:/fgo_bot/template/start_task.png",thre=0.95,oper=2,ti=8)




# # ============依次点击从者技能==========
# # 第一回合内
# # 摩根一技能
# battle.prtsc_pull()
# battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd1.png","D:/fgo_bot/template/mogen_allin.png",skill=1,ti=0.2)
# # 摩根二技能
# battle.prtsc_pull()
# battle.rd_later_skill_single("D:/fgo_bot/template/mogen_allin.png",skill=2,ti=0.2,oper=2)
# # 两个斯卡娅分别开三技能
# battle.prtsc_pull()
# battle.rd_later_skill_double("D:/fgo_bot/template/two_skayain.png",skill=3,ti=0.2,oper=2)
# # 摩根开大
# battle.prtsc_pull()
# battle.launch_np("D:/fgo_bot/template/mogen_np.png")
# # 第二回合
# battle.prtsc_pull()
# battle.rd_first_skill_double("D:/fgo_bot/template/qp_rd2.png","D:/fgo_bot/template/two_skayain.png",skill=1,ti=0.2,oper=2)
# # 摩根开大
# battle.prtsc_pull()
# battle.launch_np("D:/fgo_bot/template/mogen_np.png")
# # 第三回合
# battle.prtsc_pull()
# battle.master_skill_exchange("D:/fgo_bot/template/qp_rd3.png")
# # 水斯卡哈二技能
# battle.prtsc_pull()
# battle.rd_later_skill_single("D:/fgo_bot/template/sikaha_allin.png",skill=2,ti=0.2)
# # 水斯卡哈三技能
# battle.prtsc_pull()
# battle.rd_later_skill_single("D:/fgo_bot/template/sikaha_allin.png",skill=3,ti=0.2,oper=2)
# # 摩根一技能
# battle.prtsc_pull()
# battle.rd_later_skill_single("D:/fgo_bot/template/mogen_allin.png",skill=1,ti=0.2)
# # 摩根二技能
# battle.prtsc_pull()
# battle.rd_later_skill_single("D:/fgo_bot/template/mogen_allin.png",skill=2,ti=0.2,oper=2)
# # 摩根开大
# battle.prtsc_pull()
# battle.launch_np("D:/fgo_bot/template/mogen_np.png")

"""
上面是研发测试的时的代码,下面是完整封装后的函数运行代码
"""
import subprocess
import cv2
import time
from myfun import find_button
from myfun import swipe
from myfun import wait_for

import battle
import config
battle.connect()

# 滑动助战选择页面,找到符合条件(斯卡娅+蒙娜丽莎)的目标
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/ass_in.png","D:/fgo_bot/template/skaya_lisa.png",ti=0.2,thre_tr=0.9,seek_oper=find_button.find_servant)
# 确认编队界面之后,点击开始任务
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/team_striker.png","D:/fgo_bot/template/start_task.png",thre=0.95,oper=2,ti=8)




# ============依次点击从者技能==========
# 第一回合内
# 摩根一技能
battle.prtsc_pull()
battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd1.png","D:/fgo_bot/template/mogen_allin.png",skill=1,ti=0.2)
# 摩根二技能
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/mogen_allin.png",skill=2,ti=0.2,oper=2)
# 两个斯卡娅分别开三技能
battle.prtsc_pull()
battle.rd_later_skill_double("D:/fgo_bot/template/two_skayain.png",skill=3,ti=0.2,oper=2)
# 摩根开大
battle.prtsc_pull()
battle.launch_np("D:/fgo_bot/template/mogen_np.png")
# 第二回合
battle.prtsc_pull()
battle.rd_first_skill_double("D:/fgo_bot/template/qp_rd2.png","D:/fgo_bot/template/two_skayain.png",skill=1,ti=0.2,oper=2)
# 摩根开大
battle.prtsc_pull()
battle.launch_np("D:/fgo_bot/template/mogen_np.png")
# 第三回合
battle.prtsc_pull()
battle.master_skill_exchange("D:/fgo_bot/template/qp_rd3.png")
# 水斯卡哈二技能
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/sikaha_allin.png",skill=2,ti=0.2)
# 水斯卡哈三技能
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/sikaha_allin.png",skill=3,ti=0.2,oper=2)
# 摩根一技能
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/mogen_allin.png",skill=1,ti=0.2)
# 摩根二技能
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/mogen_allin.png",skill=2,ti=0.2,oper=2)
# 摩根开大
battle.prtsc_pull()
battle.launch_np("D:/fgo_bot/template/mogen_np.png")

# 战斗结果
# 与从者的牵绊
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/likability.png","D:/fgo_bot/template/likability.png",0.2,oper=2)

# 获得的经验值
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/overpage.png","D:/fgo_bot/template/overpage.png",0.2,oper=2)

# 获得的经验值---点击下一步
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/award.png","D:/fgo_bot/template/award.png",0.2,oper=2)

# 连续出击
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/goon_same.png","D:/fgo_bot/template/goon_same.png",0.2,oper=2)

def goon():
    # 滑动助战选择页面,找到符合条件(斯卡娅+蒙娜丽莎)的目标
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/ass_in.png","D:/fgo_bot/template/skaya_lisa.png",ti=0.2,thre_tr=0.9,seek_oper=find_button.find_servant)

    # ============依次点击从者技能==========
    # 第一回合内
    # 摩根一技能
    battle.prtsc_pull()
    battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd1.png","D:/fgo_bot/template/mogen_allin.png",skill=1,ti=0.2)
    # 摩根二技能
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/mogen_allin.png",skill=2,ti=0.2,oper=2)
    # 两个斯卡娅分别开三技能
    battle.prtsc_pull()
    battle.rd_later_skill_double("D:/fgo_bot/template/two_skayain.png",skill=3,ti=0.2,oper=2)
    # 摩根开大
    battle.prtsc_pull()
    battle.launch_np("D:/fgo_bot/template/mogen_np.png")
    # 第二回合
    battle.prtsc_pull()
    battle.rd_first_skill_double("D:/fgo_bot/template/qp_rd2.png","D:/fgo_bot/template/two_skayain.png",skill=1,ti=0.2,oper=2)
    # 摩根开大
    battle.prtsc_pull()
    battle.launch_np("D:/fgo_bot/template/mogen_np.png")
    # 第三回合
    battle.prtsc_pull()
    battle.master_skill_exchange("D:/fgo_bot/template/qp_rd3.png")
    # 水斯卡哈二技能
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/sikaha_allin.png",skill=2,ti=0.2)
    # 水斯卡哈三技能
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/sikaha_allin.png",skill=3,ti=0.2,oper=2)
    # 摩根一技能
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/mogen_allin.png",skill=1,ti=0.2)
    # 摩根二技能
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/mogen_allin.png",skill=2,ti=0.2,oper=2)
    # 摩根开大
    battle.prtsc_pull()
    battle.launch_np("D:/fgo_bot/template/mogen_np.png")

    # 战斗结果
    # 与从者的牵绊
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/likability.png","D:/fgo_bot/template/likability.png",0.2,oper=2)

    # 获得的经验值
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/overpage.png","D:/fgo_bot/template/overpage.png",0.2,oper=2)

    # 获得的经验值---点击下一步
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/award.png","D:/fgo_bot/template/award.png",0.2,oper=2)

    # 连续出击
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/goon_same.png","D:/fgo_bot/template/goon_same.png",0.2,oper=2)

for i in range(4):# 自定义循环次数
    goon()