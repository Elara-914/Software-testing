from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Chrome()
url = "file:///D:/%E6%A1%8C%E9%9D%A2%E6%96%87%E4%BB%B6/%E5%AD%A6%E4%B9%A0/%E8%AF%BE%E7%A8%8B/%E8%BD%AF%E4%BB%B6%E6%B5%8B%E8%AF%95/Chapter03/TestProject/html/alert.html"
driver.get(url)
driver.maximize_window()
# 定位“提示框”按钮并实现该按钮的单击事件
driver.find_element(By.ID, "alerta").click()
sleep(2)
alert_message = driver.switch_to.alert
print(alert_message.text)
# 调用accept()方法
alert_message.accept()
# 定位“确认框”按钮并实现该按钮的单击事件
driver.find_element(By.ID, "confirma").click()
sleep(2)
confirm_message = driver.switch_to.alert
print(confirm_message.text)
confirm_message.accept()
# 定位“输入框”按钮并实现该按钮的单击事件
driver.find_element(By.ID, "prompta").click()
sleep(2)
# 获取输入框的文字信息
prompt_message = driver.switch_to.alert
print(prompt_message.text)
prompt_message.accept()
driver.quit()

