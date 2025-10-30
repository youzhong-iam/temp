#案例：演示web自动化测试环境是否OK（针对：Chrome浏览器）

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")

ele_zanhaoA=driver.find_element_by_id("userA")
ele_zanhaoA.send_keys("张三A")


time.sleep(5)
driver.quit()