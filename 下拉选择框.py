from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
driver = webdriver.Chrome()
url = "file:///D:/桌面文件/学习/课程/软件测试/Chapter03/TestProject/register.html"
driver.get(url)
driver.maximize_window()
# 定位下拉选择框
element = driver.find_element(By.XPATH, "//*[@id='selectA']")
select = Select(element)
# 1.根据索引值定位“广州”选项
select.select_by_index(2)
sleep(2)
# 2.根据value值定位“上海”选项
select.select_by_value("sh")
sleep(2)
# 3.根据文本定位“深圳”选项
select.select_by_visible_text("深圳")
sleep(2)
driver.quit()
