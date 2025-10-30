'''
案例：键盘操作

'''

from selenium import webdriver  # 导入webdriver包
import time
from selenium.webdriver.common.keys import Keys

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")

ele_zanhaoA=driver.find_element_by_id("userA")

ele_zanhaoA.send_keys("张三1234ABCD")
ele_zanhaoA.send_keys(Keys.CONTROL,"a") #ctrl+A
ele_zanhaoA.send_keys(Keys.CONTROL,"c") #ctrl+c

ele_pwd=driver.find_element_by_id("passwordA")
ele_pwd.send_keys(Keys.CONTROL,"v")



time.sleep(5)
driver.quit()