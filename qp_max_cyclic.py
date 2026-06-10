import subprocess
import cv2
import time
from myfun import find_button
from myfun import swipe
from myfun import wait_for

import battle
import config
#连接设备
battle.connect()

# 滑动助战选择页面,找到符合条件(卡斯特+蒙娜丽莎)的目标
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/ass_in.png","D:/fgo_bot/template/caster_lisa.png",seek_oper=find_button.find_servant)

# 确认编队界面之后,点击开始任务
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/team_striker_yichui.png","D:/fgo_bot/template/start_task.png",thre=0.95,oper=2,ti=8)

# 第一回合内
# 水伊吹1.2技能
battle.prtsc_pull()
battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd1.png","D:/fgo_bot/template/yichui_allin.png",skill=1,ti=0.2,thre=0.6)
battle.prtsc_pull() # 函数存在问题,指标帧出现不代表可以进行操作,点击技能的判定统一用skill
battle.rd_later_skill_single("D:/fgo_bot/template/yichui_allin.png",skill=2,ti=0.2,oper=2,thre=0.6)
# 两个c呆1.2.3全交
battle.prtsc_pull()
battle.rd_later_skill_double("D:/fgo_bot/template/two_casterin.png",skill=1,ti=0.2,thre=0.6)
battle.prtsc_pull()
battle.rd_later_skill_double("D:/fgo_bot/template/two_casterin.png",skill=2,ti=0.2,oper=2,thre=0.6)
battle.prtsc_pull()
battle.rd_later_skill_double("D:/fgo_bot/template/two_casterin.png",skill=3,ti=0.2,oper=2,thre=0.6)
# 伊吹开大
battle.prtsc_pull()
battle.launch_np("D:/fgo_bot/template/yichui_np.png")

# 第二回合内
# 伊吹开大
battle.prtsc_pull()
battle.launch_np("D:/fgo_bot/template/yichui_np.png")

# 第三回合内
# 伊吹开大
battle.prtsc_pull()
battle.launch_np("D:/fgo_bot/template/yichui_np.png")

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
    # 滑动助战选择页面,找到符合条件(卡斯特+蒙娜丽莎)的目标
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/ass_in.png","D:/fgo_bot/template/caster_lisa.png",seek_oper=find_button.find_servant)
    # 第一回合内
    # 水伊吹1.2技能
    battle.prtsc_pull()
    battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd1.png","D:/fgo_bot/template/yichui_allin.png",skill=1,ti=0.2,thre=0.6)
    battle.prtsc_pull() # 函数存在问题,指标帧出现不代表可以进行操作,点击技能的判定统一用skill
    battle.rd_later_skill_single("D:/fgo_bot/template/yichui_allin.png",skill=2,ti=0.2,oper=2,thre=0.6)
    # 两个c呆1.2.3全交
    battle.prtsc_pull()
    battle.rd_later_skill_double("D:/fgo_bot/template/two_casterin.png",skill=1,ti=0.2,thre=0.6)
    battle.prtsc_pull()
    battle.rd_later_skill_double("D:/fgo_bot/template/two_casterin.png",skill=2,ti=0.2,oper=2,thre=0.6)
    battle.prtsc_pull()
    battle.rd_later_skill_double("D:/fgo_bot/template/two_casterin.png",skill=3,ti=0.2,oper=2,thre=0.6)
    # 伊吹开大
    battle.prtsc_pull()
    battle.launch_np("D:/fgo_bot/template/yichui_np.png")

    # 第二回合内
    # 伊吹开大
    battle.prtsc_pull()
    battle.launch_np("D:/fgo_bot/template/yichui_np.png")

    # 第三回合内
    # 伊吹开大
    battle.prtsc_pull()
    battle.launch_np("D:/fgo_bot/template/yichui_np.png")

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

for i in range(1):
    goon()