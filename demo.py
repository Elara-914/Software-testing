from selenium import webdriver
from selenium.webdriver.common.by import By
# Webriver实对象:指明使chrome消器驱:
driver = webdriver.Chrome()
# WebDriver 实例对象的get力法可段计浏览器打开指定阿地
url = "http://www.itcast.cn/"
driver.get(url)
# 定位传智投育梁标元素并使用s1ze属性
element = driver.find_element(By.XPATH, "/html/body/div[1]/div[2]/div[2]/div[1]/h1/a/img")
print(element.size)