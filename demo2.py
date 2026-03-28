from selenium import webdriver
from selenium.webdriver.common.by import By
# 创建Webriver 实例对象，指明使用chrome湖览赛驱动
driver = webdriver.Chrome()
# Webriver 实对象的get方法可以让测器打开定网
url = "http://www.itcast.cn/"
driver.get(url)
element = driver.find_element(By.PARTIAL_LINK_TEXT, "关于传智")
print(element.text)