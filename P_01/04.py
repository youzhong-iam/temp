'''
案例：演示className定位法/class定位法

功能：根据class属性包含XXX值来定位N个任意元素！

相关函数：
    Ele find_element_by_class_name(String class属性的值)
    List[Ele] find_elements_by_class_name(String class属性的值)

注意：
    注意：只要class属性包含有该值，就能定位到！
    提醒：两个值不能一起放，否则定位不了！

    <a class="haha heihei wuwu"></a>
    find_element_by_class_name("haha")
    find_element_by_class_name("heihei")
    find_element_by_class_name("wuwu")
    find_element_by_class_name("haha heihei wuwu"):Error
    find_element_by_class_name("haha heihei"):Error



'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")

# <input type="telA" name="telA" id="telA"  class="telA telB" value="">
ele_phone=driver.find_element_by_class_name("telA")
# ele_phone=driver.find_element_by_class_name("telB")
# ele_phone=driver.find_element_by_class_name("telA telB") #Error
# ele_phone=driver.find_element_by_class_name("telB telA") #Error
# ele_phone=driver.find_element_by_class_name("telAtelB")#Error
ele_phone.send_keys("13760453683")


time.sleep(5)
driver.quit()