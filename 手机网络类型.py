from time import sleep
from appium import webdriver
from appium.options.android import UiAutomator2Options
des_cap = dict()
des_cap["platformName"] = "android"
des_cap["platformVersion"] = "9.0"
des_cap["deviceName"] = "****"
des_cap["appPackage"] = "tv.danmaku.bili"
des_cap["appActivity"] = ".MainActivityV2"
driver = webdriver.Remote('http://localhost:4723/wd/hub',
                          options=UiAutomator2Options().load_capabilities(des_cap))
sleep(20)
# 获取网络类型
print(driver.network_connection)
# 设置网络类型
driver.set_network_connection(6)
print(driver.network_connection)


