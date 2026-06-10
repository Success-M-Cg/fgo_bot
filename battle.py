import subprocess
import time

import config
from myfun import find_button
from myfun import swipe
from myfun import wait_for

def connect(adb_loc: str = config.ADB_SERVER):
    """
    连接设备

    Args:
        adb_loc(str):设备地址
    """
    subprocess.run(f"adb connect {adb_loc}",shell=True)

def prtsc_pull(adb_loc: str = config.ADB_SERVER):
    """
    对连接的设备进行截图,并拉取到读取目录里面

    Args:
        adb_loc(str):设备地址
    """
    subprocess.run(f"adb -s {adb_loc} shell screencap -p /sdcard/screen.png",shell=True)
    subprocess.run(f"adb -s {adb_loc} pull /sdcard/screen.png D:/fgo_bot/screen/screen.png",shell=True)

def wait_find_click(ad_in: str,ad_template: str,ti: int = 0,thre: float = 0.8,thre_tr: float = 0.8,seek_oper=find_button.find_button,oper: int=1,adb_loc: str = config.ADB_SERVER):
    """
    找到对应的按钮并点击,适用于单一目标(特征鲜明)的按钮的点击.如点击迦勒底之门,点击每日任务等等

    Args:
        ad_in(str):指标路径,确认成功进入所操作界面的指标图片路径(过程帧)
        ad_template(str):模板图片路径
        ti(int):点击后的等待时间,默认0秒
        thre(float):点击模板的匹配阈值,默认0.8;针对不同匹配,阈值不同,详见开发注意事项文件
        thre_tr(float):过渡帧的匹配阈值...
        seek_oper:获取模板坐标的方法,默认为find_button.find_button.当在助战列表寻找从者时,可选find_button.find_servant
        oper(int):操作序号,默认为1 1:没找到模板,滑动屏幕,滑动后截图 2:没找到模板,短暂停顿后(0.2s)再次截图,重新审查
        adb_loc(str):设备端口路径,默认config文件内的地址
    """
    while 1:
        if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 确保图片正常拉取,确保正确匹配界面
            if find_button.find_button("D:/fgo_bot/screen/screen.png",ad_in,thre_tr): # 确保成功进入所操作的界面(抵消\过程帧\的影响)
                while True:
                    result = seek_oper("D:/fgo_bot/screen/screen.png",ad_template,thre) # 获取模板坐标
                    if result: # 找到了则点击
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        break
                    else: 
                        match oper:
                            case 1:
                                swipe.swipe() # 没找到滑动屏幕,滑动后截图
                            case 2:
                                time.sleep(0.2)
                                prtsc_pull(adb_loc) # 没找到再次截图,重新审查
                                while 1:
                                    if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                                        break
                            case _:
                                pass
                break # 找到并点击按钮之后退出最外层的循环
        # 图片没有正常拉取时必定截图,之后重新进行外层循环
        prtsc_pull(adb_loc)

def rd_first_skill_single(rd_in: str,ad_template: str,skill: int,ti: int = 0,thre: float = 0.6,oper: int=1,adb_loc: str = config.ADB_SERVER,target: int=1):
    """
    针对进入回合后首先使用单个角色的某个技能,无自选目标技能和有自选目标技能,其中,有自选目标适用于目标在左侧第一位

    Args:
        rd_in(str):回合指标路径,确认成功进入所操作界面的指标图片路径(过程帧)
        ad_template(str):模板图片路径
        skill(int):角色技能序号
        ti(int):点击后的等待时间,默认0秒
        thre(float):点击模板的匹配阈值,默认0.8;针对不同匹配,阈值不同,详见开发注意事项文件
        oper(int):默认为1. 1-无自选目标技能 2-有自选目标技能
        adb_loc(str):设备端口路径,默认config文件内的地址
        target(int):目标从左往右数的序号
    """
    match oper:
        case 1:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    while 1:
                        if find_button.find_button("D:/fgo_bot/screen/screen.png",rd_in,0.4): # 确保进入回合
                            if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre): # 确保指标人物加技能图像完全显现
                                result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre)
                                subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                time.sleep(ti)
                                subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                time.sleep(ti)
                                break
                            else:
                                time.sleep(0.5)
                                prtsc_pull(adb_loc)
                        else:
                            time.sleep(1)
                            prtsc_pull(adb_loc)
                            while 1:
                                    if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                                        break
                    break
                else:
                    prtsc_pull(adb_loc)
        case 2: # 无实例,待检测
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    while 1:
                        if find_button.find_button("D:/fgo_bot/screen/screen.png",rd_in,0.4): # 确保进入回合
                            prtsc_pull(adb_loc)
                            while 1:
                                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre):
                                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                        time.sleep(ti+0.3)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True) # 挑选目标
                                        time.sleep(ti)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True)
                                        time.sleep(ti)
                                        break
                                    else:
                                        time.sleep(0.5)
                                        prtsc_pull(adb_loc)
                                        continue
                            break
                        else:
                            time.sleep(1)
                            prtsc_pull(adb_loc)
                            while 1:
                                    if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                                        break
                    break
                else:
                    prtsc_pull(adb_loc)

def rd_first_skill_double(rd_in: str,ad_template: str,skill: int,ti: int = 0,thre: float=0.6,oper: int=1,adb_loc: str = config.ADB_SERVER,target: int=1):
    """
        针对进入回合后首先使用两个相同角色的某个技能,无自选目标技能和有自选目标技能,其中,有自选目标适用于目标在左侧第一位

        Args:
            rd_in(str):回合指标路径,确认成功进入所操作界面的指标图片路径(过程帧)
            ad_template(str):模板图片路径
            skill(int):角色技能序号
            ti(int):点击后的等待时间,默认0秒
            thre(float):点击模板的匹配阈值,默认0.8;针对不同匹配,阈值不同,详见开发注意事项文件
            oper(int):默认为1. 1-无自选目标技能 2-有自选目标技能
            adb_loc(str):设备端口路径,默认config文件内的地址
            target(int):目标从左往右数的序号
    """
    match oper:
        case 1:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    while 1:
                        if find_button.find_button("D:/fgo_bot/screen/screen.png",rd_in,0.4): # 确保进入回合
                            prtsc_pull(adb_loc)
                            while 1:
                                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre):
                                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                        time.sleep(ti)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                        time.sleep(ti)
                                        break
                                    else:
                                        time.sleep(0.5)
                                        prtsc_pull(adb_loc)
                                        continue
                            prtsc_pull(adb_loc)
                            while 1:
                                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill+3):
                                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill+3)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                        time.sleep(ti)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                        time.sleep(ti)
                                        break
                                    else:
                                        time.sleep(0.5)
                                        prtsc_pull(adb_loc)
                                        continue
                            break
                        else:
                            time.sleep(0.5)
                            prtsc_pull(adb_loc)
                    break
                else:
                    prtsc_pull(adb_loc)

        case 2:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    while 1:
                        if find_button.find_button("D:/fgo_bot/screen/screen.png",rd_in,0.4): # 确保进入回合
                            prtsc_pull(adb_loc)
                            while 1:
                                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre):
                                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                        time.sleep(ti+0.3)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True) # 挑选目标
                                        time.sleep(ti)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True)
                                        time.sleep(ti)
                                        break
                                    else:
                                        time.sleep(0.5)
                                        prtsc_pull(adb_loc)
                                        continue
                            prtsc_pull(adb_loc)
                            while 1:
                                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill+3):
                                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill+3)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                        time.sleep(ti+0.3)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True) # 挑选目标
                                        time.sleep(ti)
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True)
                                        time.sleep(ti)
                                        break
                                    else:
                                        time.sleep(0.5)
                                        prtsc_pull(adb_loc)
                                        continue
                            break
                        else:
                            time.sleep(0.5)
                            prtsc_pull(adb_loc)
                    break
                else:
                    prtsc_pull(adb_loc)


def rd_later_skill_single(ad_template: str,skill: int,ti: int = 0,thre: float = 0.6,oper: int=1,adb_loc: str = config.ADB_SERVER,target: int=1):
    """
    回合内使用单个角色的某个技能,无自选目标技能和有自选目标技能,其中,有自选目标适用于目标在左侧第一位
    
    Args:
        ad_template(str):模板图片路径
        skill(int):角色技能序号
        ti(int):点击后的等待时间,默认0秒
        thre(float):点击模板的匹配阈值,默认0.8;针对不同匹配,阈值不同,详见开发注意事项文件
        oper(int):默认为1. 1-无自选目标技能 2-有自选目标技能
        adb_loc(str):设备端口路径,默认config文件内的地址
        target(int):目标从左往右数的序号
    """
    match oper:
        case 1:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre):
                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        break
                    else:
                        time.sleep(0.5)
                        prtsc_pull(adb_loc)          
        case 2:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre):
                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti+0.3)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True) # 挑选目标
                        time.sleep(ti)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        break
                    else:
                        time.sleep(0.5)
                        prtsc_pull(adb_loc)
        case _:
            pass
        
def rd_later_skill_double(ad_template: str,skill: int,ti: int = 0,thre: float = 0.6,oper: int=1,adb_loc: str = config.ADB_SERVER,target: int=1):
    """
    回合内使用两个相同角色的的某个技能,无自选目标技能和有自选目标技能,其中,有自选目标适用于目标在左侧第一位
    
    Args:
        ad_template(str):模板图片路径
        skill(int):角色技能序号
        ti(int):点击后的等待时间,默认0秒
        thre(float):点击模板的匹配阈值,默认0.8;针对不同匹配,阈值不同,详见开发注意事项文件
        oper(int):默认为1. 1-无自选目标技能 2-有自选目标技能
        adb_loc(str):设备端口路径,默认config文件内的地址
        target(int):目标从左往右数的序号
    """
    match oper:
        case 1:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre):
                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        break
                    else:
                        time.sleep(0.5)
                        prtsc_pull(adb_loc)

            prtsc_pull(adb_loc)
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill+3,thre):
                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill+3,thre)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        break
                    else:
                        time.sleep(0.5)
                        prtsc_pull(adb_loc)            
        case 2:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre):
                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill,thre)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti+0.3)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True) # 挑选目标
                        time.sleep(ti)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True)
                        time.sleep(ti)
                        break
                    else:
                        time.sleep(0.5)
                        prtsc_pull(adb_loc)

            prtsc_pull(adb_loc)
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    if find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill+3,thre):
                        result = find_button.find_skill_button("D:/fgo_bot/screen/screen.png",ad_template,skill+3,thre)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti+0.3)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True) # 挑选目标
                        time.sleep(ti)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True)
                        time.sleep(ti)
                        break
                    else:
                        time.sleep(0.5)
                        prtsc_pull(adb_loc)
        case _:
            pass

def launch_np(np_path: str,np_path_2: str=None,ti: int = 0.2,ti_wait: int = 20,adb_loc: str = config.ADB_SERVER,num: int=1):
    """
    使用目标的宝具卡,并等待一段时间

    Args:
        np_path(str):宝具卡图片路径
        np_path(str):第二张宝具卡路径
        ti(int):点击后的等待时间,默认0.2s
        ti_wait(int):宝具动画加过程加载等待时间,默认20s
        abd_loc(str):设备端口路径,默认config文件内的地址
        num(int):释放宝具的数量
    """
    match num:
        case 1:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                    if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png"):
                        result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png") # 找到攻击按钮后点击(此处为动态监测)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        while 1: # 由于点击攻击按钮之后与选卡界面存在过渡帧,利用循环动态检测是否可操作
                            if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                                if find_button.find_button("D:/fgo_bot/screen/screen.png",np_path): # 利用宝具卡查看是否可操作 
                                    result = find_button.find_button("D:/fgo_bot/screen/screen.png",np_path) # 找到目标宝具卡后点击
                                    subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                    time.sleep(ti)
                                    subprocess.run(f"adb -s {adb_loc} shell input tap 170 745",shell=True) # 取前两张指令卡
                                    time.sleep(ti)
                                    subprocess.run(f"adb -s {adb_loc} shell input tap 550 745",shell=True)
                                    time.sleep(ti)
                                    break
                                else:
                                    time.sleep(0.5)
                                    prtsc_pull(adb_loc)
                                    continue
                            else:
                                prtsc_pull(adb_loc)
                        break
                    else:
                        time.sleep(0.5)
                        prtsc_pull(adb_loc)
            time.sleep(ti_wait) # 固定缓冲时间,用来等待宝具动画和回合切换
        case 2:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                    if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png"):
                        result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/attack.png") # 找到攻击按钮后点击(此处为动态监测)
                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                        time.sleep(ti)
                        while 1: # 由于点击攻击按钮之后与选卡界面存在过渡帧,利用循环动态检测是否可操作
                            if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                                if find_button.find_button("D:/fgo_bot/screen/screen.png",np_path): # 利用宝具卡查看是否可操作 
                                    result = find_button.find_button("D:/fgo_bot/screen/screen.png",np_path) # 找到目标宝具卡后点击
                                    subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                    time.sleep(ti)
                                    result = find_button.find_button("D:/fgo_bot/screen/screen.png",np_path_2)
                                    subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                    time.sleep(ti)
                                    subprocess.run(f"adb -s {adb_loc} shell input tap 170 745",shell=True) 
                                    time.sleep(ti)
                                    break
                                else:
                                    time.sleep(0.5)
                                    prtsc_pull(adb_loc)
                                    continue
                            else:
                                prtsc_pull(adb_loc)
                        break
                    else:
                        time.sleep(0.5)
                        prtsc_pull(adb_loc)
            time.sleep(ti_wait) # 固定缓冲时间,用来等待宝具动画和回合切换


def master_skill_exchange(rd_in: str,target: int=3,ti: int=0.2,adb_loc: str = config.ADB_SERVER):
    """
    使用御主技能交换角色位置,默认右一与替补左一交换

    Args:
        rd_in(str):指标回合路径,主要是确保回合内第一次行动是换人时也能使用
        ti(int):点击后的等待时间,默认0.2s
        abd_loc(str):设备端口路径,默认config文件内的地址
    """
    while 1:
        if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
            while 1:
                if find_button.find_button("D:/fgo_bot/screen/screen.png",rd_in,0.4): # 确保进入回合
                    prtsc_pull(adb_loc)
                    while 1:
                        if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                            if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/master_skill.png"):
                                result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/master_skill.png")
                                subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                time.sleep(ti+0.3)
                                prtsc_pull(adb_loc)
                                while 1:
                                    if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                                        if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/exchange.png"):
                                            result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/exchange.png")
                                            subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                            time.sleep(ti+0.3)
                                            subprocess.run(f"adb -s {adb_loc} shell input tap {config.exchange_target(target)}",shell=True)
                                            time.sleep(ti)
                                            subprocess.run(f"adb -s {adb_loc} shell input tap 1130 520",shell=True)
                                            time.sleep(ti)
                                            subprocess.run(f"adb -s {adb_loc} shell input tap 940 960",shell=True)
                                            time.sleep(ti)
                                            break
                                        else:
                                            time.sleep(0.5)
                                            prtsc_pull(adb_loc)
                                            continue
                            else:
                                time.sleep(0.5)
                                prtsc_pull(adb_loc)
                                continue
                        break
                else:
                    time.sleep(0.5)
                    prtsc_pull(adb_loc)
                    continue
                break
            break
        else:
            prtsc_pull(adb_loc)

def master_skill(rd_in: str,ad_in: str,ti=0.2,adb_loc: str = config.ADB_SERVER,target: int=1,oper: int=1):
    match oper:
        case 1:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    while 1:
                        if find_button.find_button("D:/fgo_bot/screen/screen.png",rd_in,0.5): # 确保进入回合
                            prtsc_pull(adb_loc)
                            while 1:
                                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                                    if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/master_skill.png"):
                                        result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/master_skill.png")
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                        time.sleep(ti+0.3)
                                        prtsc_pull(adb_loc)
                                        while 1:
                                            if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                                                if find_button.find_button("D:/fgo_bot/screen/screen.png",ad_in):
                                                    result = find_button.find_button("D:/fgo_bot/screen/screen.png",ad_in)
                                                    subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                                    time.sleep(ti)
                                                    subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                                    time.sleep(ti)
                                                    break
                                                else:
                                                    time.sleep(0.5)
                                                    prtsc_pull(adb_loc)
                                                    continue
                                    else:
                                        time.sleep(0.5)
                                        prtsc_pull(adb_loc)
                                        continue
                                break
                        else:
                            time.sleep(0.5)
                            prtsc_pull(adb_loc)
                            continue
                        break
                    break
                else:
                    prtsc_pull(adb_loc)
        case 2:
            while 1:
                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                    while 1:
                        if find_button.find_button("D:/fgo_bot/screen/screen.png",rd_in,0.5): # 确保进入回合
                            prtsc_pull(adb_loc)
                            while 1:
                                if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"): # 等待图片录入
                                    if find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/master_skill.png"):
                                        result = find_button.find_button("D:/fgo_bot/screen/screen.png","D:/fgo_bot/template/master_skill.png")
                                        subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                        time.sleep(ti+0.3)
                                        prtsc_pull(adb_loc)
                                        while 1:
                                            if wait_for.wait_for_file("D:/fgo_bot/screen/screen.png"):
                                                if find_button.find_button("D:/fgo_bot/screen/screen.png",ad_in):
                                                    result = find_button.find_button("D:/fgo_bot/screen/screen.png",ad_in)
                                                    subprocess.run(f"adb -s {adb_loc} shell input tap {result[0]} {result[1]}",shell=True)
                                                    time.sleep(ti+0.3)
                                                    subprocess.run(f"adb -s {adb_loc} shell input tap {config.skill_target(target)}",shell=True)
                                                    time.sleep(ti)
                                                    break
                                                else:
                                                    time.sleep(0.5)
                                                    prtsc_pull(adb_loc)
                                                    continue
                                    else:
                                        time.sleep(0.5)
                                        prtsc_pull(adb_loc)
                                        continue
                                break
                        else:
                            time.sleep(0.5)
                            prtsc_pull(adb_loc)
                            continue
                        break
                    break
                else:
                    prtsc_pull(adb_loc)