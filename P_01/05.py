'''
案例：演示tagName定位法

功能：根据标签的标签名来定位N个某元素

相关函数：
    Ele find_element_by_tag_name(String 标签名);
    List[Ele] find_elements_by_tag_name(String 标签名);

    说明：标签名 指的是标签本身。比如a标签的标签名a、div标签的标签名=div


'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")

# <input type="textA" name="userB" id="userB" placeholder="账号B" required="" value="" style="color:red;" > 第2个input
eles_input=driver.find_elements_by_tag_name("input")

ele_zanhaoB=eles_input[1]
ele_zanhaoB.send_keys("张三B")



time.sleep(5)
driver.quit()