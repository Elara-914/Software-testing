import time
from time import sleep
from selenium import webdriver
driver = webdriver.Chrome()
url = "http://fe-xianyun-web.itheima.net/"
driver.get(url)
driver.maximize_window()
# 单击“旅游攻略”链接
driver.find_element_by_link_text("旅游攻略").click()
sleep(2)
driver.get_screenshot_as_file("E:\\travel.png")
# 单击“写游记”按钮
driver.find_element_by_class_name("el-button").click()0
sleep(2)
screenshot_first = driver.get_screenshot_as_png()
print('输出二进制数据:%s' % screenshot_first)
# 单击“国内机票”链接
driver.find_element_by_link_text("国内机票").click()
screenshot_second = driver.get_screenshot_as_base64()
print('输出base64编码字符串:%s' % screenshot_second)
sleep(2)
# 单击“登录/注册”链接
driver.find_element_by_partial_link_text("登录").click()
sleep(2)
# 以时间命名截图
image_time = time.strftime("%Y-%m-%d-%H_%M_%S", time.localtime(time.time()))
driver.save_screenshot(image_time + '.png')
driver.quit()

