'''


'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")

#让js弹出框出现
driver.find_element_by_id("alerta").click()
time.sleep(2)

#关闭js弹出框
jsTck=driver.switch_to.alert
jsTck.accept()


ele_zanhaoA=driver.find_element_by_id("userA")
ele_zanhaoA.send_keys("张三A")



time.sleep(5)
driver.quit()