import os # 操作系统交互模块
import time
import cv2

def wait_for_file(file_path,timeout=60):
    """
    等待文件完全传入某一路径时使用,一般是在拉取图片时
    Args:
        file_path(str):目标要被保存的路径
        timeout(int):最大拉取等待时间.默认一分钟
    Returns:
        bool:最大时间内传入为True,否则为False
    """
    start = time.time()

    while time.time() - start <= timeout: # 最大时间内
        if os.path.exists(file_path) and os.path.getsize(file_path): # 文件存在目标路径并且文件有大小
            img = cv2.imread(file_path)
            if img is not None: # 确保文件完全传入
                return True
        time.sleep(0.3) # 减少cpu占用,并为文件传入留出时间
        
    return False
