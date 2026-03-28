from time import sleep
from selenium.webdriver.common.by import By
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
des_cap = {
    "platformName": "android",
    "platformVersion": "9.0",
    "deviceName": "****",
    "appPackage": "com.android.settings",
    "appActivity":  ".Settings"
}
driver = webdriver.Remote('http://localhost:4723/wd/hub',
                          options=UiAutomator2Options().load_capabilities(des_cap))
more_element = driver.find_element(By.ID, "dashboard_tile")
more_element.click()
sleep(5)
# 定位飞行模式文本
air_element = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "向上导航")
air_element.click()
#driver.press_keycode(4)
sleep(5)

