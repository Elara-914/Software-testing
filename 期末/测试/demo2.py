from appium import webdriver
from appium.webdriver.common.mobileby import MobileBy
from appium.webdriver.common.touch_action import TouchAction

# 配置参数（请根据实际情况修改）
desired_caps = {
    "platformName": "Android",  # 或 "iOS"
    "deviceName": "Android Emulator",  # 或实际设备名称
    "appPackage": "com.example.app",  # 待测应用的包名
    "appActivity": ".MainActivity",  # 待测应用的启动Activity
    # ... 其他配置参数 ...
}

# 启动Appium会话
driver = webdriver.Remote('http://localhost:4723/wd/hub', desired_caps)

# 等待页面元素加载
# （这里可能需要自定义等待逻辑，因为Appium没有内置的显式等待机制）

# 模拟点击按钮
button = driver.find_element(MobileBy.ACCESSIBILITY_ID, "button_accessibility_id")
button.click()

# 进行其他操作，如验证页面元素、输入数据等

# 关闭应用或结束会话
driver.quit()