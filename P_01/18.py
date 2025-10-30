'''
案例：让定位的到元素高亮显示。即让定位的元素有明确区分于别的元素的样式。

'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")

#定位元素
ele_emailA=driver.find_element_by_id("emailA")

#让元素高亮显示
driver.execute_script("arguments[0].setAttribute('style','color:red;font-size:20px;')",ele_emailA)

#操作元素
ele_emailA.send_keys("123@qq.com")



time.sleep(5)
driver.quit()