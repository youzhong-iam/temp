'''
案例：演示xpath定位法。

功能：根据xpath语法来定位N个标签。

相关函数：
    Ele find_element_by_xpath(String xpath)
    List[Ele] find_elements_by_xpath(String xpath)

'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")

#演示：绝地xpath
# ele_zanhaoB=driver.find_element_by_xpath("/html/body/form/div/fieldset/p[1]/input[2]")
# ele_zanhaoB.send_keys("张三B")

#演示：根据属性=XXX来定位
# <input type="emailA" name="emailA" id="emailA" placeholder="电子邮箱A" value="">
ele_email=driver.find_element_by_xpath("//input[@placeholder='电子邮箱A']")
ele_email.send_keys("123@qq.com")


time.sleep(5)
driver.quit()