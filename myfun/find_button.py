import cv2
import numpy

def find_button(screen_path,template_path,threshold = 0.8):
	"""
	在当前界面寻找匹配传入模板图片对应的区域

	Args:
		screen_path(str):当前界面截图后保存到的路径
		template_path(str):模板图片的路径
		threshold(float):匹配系数,默认0.8
	Returns:
		tuple[int,iny]:查找成功,依次为横纵坐标(模板中心相对于截图)
		None:查找失败返回空值
	"""
	screen = cv2.imread(screen_path)  # 读取当前界面截图,返回三维数组(高*宽*通道数)
	template = cv2.imread(template_path) 

	h,w = template.shape[:2] # 切片,取(高度,宽度)

	result = cv2.matchTemplate(screen,template,cv2.TM_CCOEFF_NORMED)
								
	_,max_val,_,max_loc = cv2.minMaxLoc(result) # 与上一行共同完成寻找模板左上角在截图里的位置
	if max_val >= threshold:
		return max_loc[0] + w // 2 , max_loc[1] + h // 2
	else:
		return None
	
def find_servant(screen_path,template_path,threshold = 0.8):
	"""
	在当前界面寻找匹配传入模板图片对应的从者
	
	Args:
		screen_path(str):当前界面截图后保存到的路径
		template_path(str):模板图片的路径
		threshold(float):匹配系数,默认0.8
	Returns:
		tuple[int,iny]:查找成功,依次为横纵坐标(模板中心相对于截图)
		None:查找失败返回空值
	"""
	screen = cv2.imread(screen_path)
	template = cv2.imread(template_path)

	h,w = template.shape[:2]

	result = cv2.matchTemplate(screen,template,cv2.TM_CCOEFF_NORMED)

	loc_y,loc_x = numpy.where(result >= threshold) # 寻找当前界面所有近似满足条件的坐标

	matches = []
	for y,x in zip(loc_y,loc_x):
		confidence = result[y][x]
		matches.append((confidence,x + w //2,y + h//2)) # 存储所有近似满足条件的区域在当前界面的坐标(附带匹配阈值)
	if matches != []:
		matches.sort(key = lambda items:items[2]) # 按照从上往下的顺序排列
		return matches[0][1],matches[0][2]
	else:
		return None

def find_skill_button(screen_path,template_path,skill,threshold=0.8):
	screen = cv2.imread(screen_path)  
	template = cv2.imread(template_path)

	result = cv2.matchTemplate(screen,template,cv2.TM_CCOEFF_NORMED)

	_,max_val,_,max_loc = cv2.minMaxLoc(result)
	if max_val >= threshold:
		match skill:
			case 1:
				return max_loc[0] + 90 , max_loc[1] + 320
			case 2:
				return max_loc[0] + 220, max_loc[1] + 320
			case 3:
				return max_loc[0] + 350, max_loc[1] + 320
			case 4:
				return max_loc[0] + 560, max_loc[1] + 320
			case 5:
				return max_loc[0] + 690, max_loc[1] + 320
			case 6:
				return max_loc[0] + 820, max_loc[1] + 320
	else:
		return None

		
if __name__ == "__main__":
	result = find_button("D:/fgo_bot/screen.png", "D:/fgo_bot/menus.png")
	if result:
		print(f"找到按钮，中心坐标: {result}")
	else:
		print("未找到按钮")
	
