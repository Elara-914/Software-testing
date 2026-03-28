from time import sleep
from appium import webdriver
from appium.options.android import UiAutomator2Options
des_cap = dict()
des_cap["platformName"] = "android"
des_cap["platformVersion"] = "9.0"
des_cap["deviceName"] = "****"
driver = webdriver.Remote('http://localhost:4723/wd/hub',
                          options=UiAutomator2Options().load_capabilities(des_cap))
#  打开通知栏
driver.open_notifications()
# 模拟按下返回键的操作关闭通知栏
driver.press_keycode(4)
sleep(200)


