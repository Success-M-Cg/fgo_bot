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

# 滑动助战选择页面,找到符合条件(狂呆毛)的目标
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/ass_in.png","D:/fgo_bot/template/mang_huidai.png",seek_oper=find_button.find_servant,thre=0.9)

# 确认编队界面之后,点击开始任务
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/team_striker_yichui.png","D:/fgo_bot/template/start_task.png",thre=0.95,oper=2,ti=8)

# 第一回合内
# c呆1.2技能,2技能给水伊吹
battle.prtsc_pull()
battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd1.png","D:/fgo_bot/template/two_casterin.png",skill=1,ti=0.2,thre=0.6)
battle.prtsc_pull() 
battle.rd_later_skill_single("D:/fgo_bot/template/two_casterin.png",skill=2,ti=0.2,oper=2,thre=0.6)
# 狂c呆2技能给自己
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/huidai_allin.png",skill=2,ti=0.2,oper=2,thre=0.6,target=3)
# 伊吹开1
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/yichui_allin.png",skill=1,ti=0.2,thre=0.6)
# 伊吹开大
battle.prtsc_pull()
battle.launch_np("D:/fgo_bot/template/yichui_np.png")

# 第二回合内
# c呆3技能给狂c呆
battle.prtsc_pull()
battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd2.png","D:/fgo_bot/template/two_casterin.png",skill=3,ti=0.2,thre=0.6,target=3,oper=2)
# 伊吹2给狂呆
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/yichui_allin.png",skill=2,ti=0.2,oper=2,target=3)
# 狂呆3
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/huidai_allin.png",skill=3,ti=0.2)
# 换人服1
battle.prtsc_pull()
battle.master_skill("D:/fgo_bot/template/qp_rd2.png","D:/fgo_bot/template/last_1.png")
# 狂呆宝具
battle.prtsc_pull()
battle.launch_np("D:/fgo_bot/template/huidai_np.png")

# 第三回合内
# 伊吹开3
battle.prtsc_pull()
battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd3.png","D:/fgo_bot/template/yichui_allin.png",skill=3,ti=0.2,thre=0.6)
# 狂呆1给
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/huidai_allin.png",skill=1,ti=0.2)
# 换上奥伯龙
battle.prtsc_pull()
battle.master_skill_exchange("D:/fgo_bot/template/qp_rd3.png",target=2)
# 奥伯龙一技能
battle.prtsc_pull()
battle.rd_later_skill_single("D:/fgo_bot/template/aobolong_allin.png",skill=1,ti=1)
# 伊吹和狂呆开大
battle.prtsc_pull()
battle.launch_np("D:/fgo_bot/template/yichui_np.png","D:/fgo_bot/template/huidai_np.png",num=2,ti_wait=30)


# 战斗结果
# 与从者的牵绊
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/likability.png","D:/fgo_bot/template/likability.png",0.2,oper=2)

# 获得的经验值
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/overpage.png","D:/fgo_bot/template/overpage.png",0.2,oper=2)

# 获得的战利品---点击下一步
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/award.png","D:/fgo_bot/template/award.png",0.2,oper=2)
# 活动点数等
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/award.png","D:/fgo_bot/template/award.png",0.2,oper=2)

# 连续出击
battle.prtsc_pull()
battle.wait_find_click("D:/fgo_bot/template/goon_same.png","D:/fgo_bot/template/goon_same.png",0.2,oper=2)

def goon():
    # 滑动助战选择页面,找到符合条件(狂呆毛)的目标
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/ass_in.png","D:/fgo_bot/template/mang_huidai.png",seek_oper=find_button.find_servant,thre=0.9)

    # 第一回合内
    # c呆1.2技能,2技能给水伊吹
    battle.prtsc_pull()
    battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd1.png","D:/fgo_bot/template/two_casterin.png",skill=1,ti=0.2,thre=0.6)
    battle.prtsc_pull() 
    battle.rd_later_skill_single("D:/fgo_bot/template/two_casterin.png",skill=2,ti=0.2,oper=2,thre=0.6)
    # 狂c呆2技能给自己
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/huidai_allin.png",skill=2,ti=0.2,oper=2,thre=0.6,target=3)
    # 伊吹开1
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/yichui_allin.png",skill=1,ti=0.2,thre=0.6)
    # 伊吹开大
    battle.prtsc_pull()
    battle.launch_np("D:/fgo_bot/template/yichui_np.png")

    # 第二回合内
    # c呆3技能给狂c呆
    battle.prtsc_pull()
    battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd2.png","D:/fgo_bot/template/two_casterin.png",skill=3,ti=0.2,thre=0.6,target=3,oper=2)
    # 伊吹2给狂呆
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/yichui_allin.png",skill=2,ti=0.2,oper=2,target=3)
    # 狂呆3
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/huidai_allin.png",skill=3,ti=0.2)
    # 换人服1
    battle.prtsc_pull()
    battle.master_skill("D:/fgo_bot/template/qp_rd2.png","D:/fgo_bot/template/last_1.png")
    # 狂呆宝具
    battle.prtsc_pull()
    battle.launch_np("D:/fgo_bot/template/huidai_np.png")

    # 第三回合内
    # 伊吹开3
    battle.prtsc_pull()
    battle.rd_first_skill_single("D:/fgo_bot/template/qp_rd3.png","D:/fgo_bot/template/yichui_allin.png",skill=3,ti=0.2,thre=0.6)
    # 狂呆1给
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/huidai_allin.png",skill=1,ti=0.2)
    # 换上奥伯龙
    battle.prtsc_pull()
    battle.master_skill_exchange("D:/fgo_bot/template/qp_rd3.png",target=2)
    # 奥伯龙一技能
    battle.prtsc_pull()
    battle.rd_later_skill_single("D:/fgo_bot/template/aobolong_allin.png",skill=1,ti=1)
    # 伊吹和狂呆开大
    battle.prtsc_pull()
    battle.launch_np("D:/fgo_bot/template/yichui_np.png","D:/fgo_bot/template/huidai_np.png",ti_wait=30,num=2)


    # 战斗结果
    # 与从者的牵绊
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/likability.png","D:/fgo_bot/template/likability.png",0.2,oper=2)

    # 获得的经验值
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/overpage.png","D:/fgo_bot/template/overpage.png",0.2,oper=2)

    # 获得的战利品---点击下一步
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/award.png","D:/fgo_bot/template/award.png",0.2,oper=2)
    # 活动点数等
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/award.png","D:/fgo_bot/template/award.png",0.2,oper=2)

    # 连续出击
    battle.prtsc_pull()
    battle.wait_find_click("D:/fgo_bot/template/goon_same.png","D:/fgo_bot/template/goon_same.png",0.2,oper=2)

for i in range(2):# 自定义循环次数
    goon()