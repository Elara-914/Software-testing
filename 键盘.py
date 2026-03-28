# import unittest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

capabilities = dict(
    platformName='Android',
    automationName='uiautomator2',
    deviceName='xx',
    udid='emulator-5554',
    appPackage='com.youdao.note',
    appActivity='com.youdao.note.activity2.MainActivity',
    noReset=True

)

appium_server_url = 'http://localhost:4723/wd/hub'
driver = webdriver.Remote(appium_server_url, options=UiAutomator2Options().load_capabilities(capabilities))
# 滑动操作
time.sleep(3)
driver.swipe(600, 600, 200, 600)
time.sleep(3)
driver.find_element(AppiumBy.ID, 'com.youdao.note:id/enter_app').click()
time.sleep(3)
# 点击坐标操作
# driver.tap([(650, 360)])
# time.sleep(3)
# # 打开系统通知栏
# driver.open_notifications()
#
# # 按返回键,安卓系统数值3代表按home键，4代表按返回键
# driver.back()
# time.sleep(3)
# driver.press_keycode(4)
# driver.press_keycode(4)
# time.sleep(3)
#
# 长按元素操作
el = driver.find_element(AppiumBy.ID, 'com.youdao.note:id/menu_add_shorthand')
# 创建一个动作类的对象的方法：ActionChains(driver)
# 按下目标元素函数：click_and_hold(el)
# 暂停：pause(10)
# 释放按压操作：release()
# perform()：执行上述所有动作,不加这个,代码不会报错,但是也不会执行动作
# 综上得到下条命令：
ActionChains(driver).click_and_hold(el).pause(10).release().perform()
