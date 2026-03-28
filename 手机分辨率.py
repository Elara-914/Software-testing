from appium import webdriver
from appium.options.android import UiAutomator2Options

desired_caps = {
  'platformName': 'Android', # 被测手机是安卓
  'platformVersion': '9.0', # 手机安卓版本
  'deviceName': 'xxx', # 设备名，安卓手机可以随意填写,但要写
}

# 连接Appium Server，初始化自动化环境
driver = webdriver.Remote('http://localhost:4723/wd/hub',
  options=UiAutomator2Options().load_capabilities(desired_caps))

# 设置缺省等待时间
driver.implicitly_wait(5)

# 输出获取的模拟器屏幕分辨率信息
print(driver.get_window_size())
driver.quit()