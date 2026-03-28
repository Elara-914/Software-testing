from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
url = "https://cn.bing.com/"
driver.get(url)
# 定位输入框元素并输入
input_box = driver.find_element(By.XPATH, "//input[@id='sb_form_q']")
input_box.send_keys("软件")
# 清空搜索框内容
input_box.clear()
input_box.send_keys("软件测试")
# 提交表单
input_box.submit()