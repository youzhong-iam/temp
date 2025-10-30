'''
案例：演示name定位法

功能：根据name属性=XXX值来定位N个任意元素

相关函数：
    Ele find_element_by_name(String name属性)
    List[Ele] find_elements_by_name(String name属性)



'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")


# <input type="textA" name="userA" id="userA" placeholder="账号A" required="" value="" style="color:red;" >

ele_zanhaoA=driver.find_element_by_name("userA")
ele_zanhaoA.send_keys("张三A")


time.sleep(5)
driver.quit()