'''
案例：演示partial_link_text定位法

功能：只能用来定位a标签。根据a标签的文本内容包含XXX值来定位N个a标签！

相关函数：
    Ele find_element_by_partial_link_text(String a标签的部分文本内容/a标签的全部文本内容)
    List[Ele] find_elements_by_partial_link_text(String a标签的部分文本内容/a标签的全部文本内容)



'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")

# <a href="http://www.sina1.com.cn" id="fwA">访问 新浪1 网站</a>
ele1=driver.find_element_by_partial_link_text("新浪1")
ele1.click()

time.sleep(5)
driver.quit()