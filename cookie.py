from selenium import webdriver
from time import sleep
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.baidu.com/")
cookie1 = driver.get_cookies()
print("获取当前页面下的所有Cookie信息：", cookie1)
# 添加Cookie
driver.add_cookie({'name': 'testname', 'value': '123456'})
# 获取指定Cookie
print("获取指定Cookie信息:", driver.get_cookie('testname'))
# 删除指定Cookie
driver.delete_cookie("testname")
# 删除所有Cookie
driver.delete_all_cookies()
sleep(2)
driver.quit()
