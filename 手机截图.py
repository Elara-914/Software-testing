from time import sleep
from appium import webdriver
from appium.options.android import UiAutomator2Options
des_cap = dict()
des_cap["platformName"] = "android"
des_cap["platformVersion"] = "9.0"
des_cap["deviceName"] = "****"
des_cap["appPackage"] = "com.android.messaging"
des_cap["appActivity"] = ".ui.conversationlist.ConversationListActivity"
driver = webdriver.Remote('http://localhost:4723/wd/hub',
  options=UiAutomator2Options().load_capabilities(des_cap))
sleep(2)
# 获取手机短信界面截图
driver.get_screenshot_as_file("img/message.png")
driver.quit()
