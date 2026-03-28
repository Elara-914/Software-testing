from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://bing.com/")
# 定位家用电器元素
house_device = driver.find_element(By.XPATH, "//*[@id='sb_form_q']")
# 创建鼠标对象
action = ActionChains(driver)
# 调用鼠标悬停的方法
action.move_to_element(house_device)
# 调用鼠标执行的方法
action.perform()