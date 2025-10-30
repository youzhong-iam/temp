'''
案例：演示dom弹出框处理。即dom弹出框上的元素如何定位
'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("https://www.dismall.com/")

#让DOM弹出框出现
ele1=driver.find_element_by_css_selector("a.comiis_headb_login")
ele1.click()

#定位dom弹出框上的元素
ele_zanhao=driver.find_element_by_xpath("//input[starts-with(@id,'username_')]")
ele_zanhao.send_keys("张三")



time.sleep(5)
driver.quit()