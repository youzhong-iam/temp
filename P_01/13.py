'''
案例：子网页中的元素如何定位



'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucesili.html")


#进入子网页注册A
# <iframe src="zucea.html" frameborder="1" height="500" width="48%" name="myframe1" id="idframe1"></iframe>
driver.switch_to.frame("idframe1")


#定位子网页“注册A”中的元素
ele_emailA=driver.find_element_by_id("emailA")
ele_emailA.send_keys("123A@qq.com")



#回到父网页中
driver.switch_to.default_content()


#定位父网页中的元素
ele_email=driver.find_element_by_id("email")
ele_email.send_keys("123@qq.com")

time.sleep(5)
driver.quit()