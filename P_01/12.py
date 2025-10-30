'''
案例：定位隐藏元素的方法2

思路：
    1.有些元素在当前页面不可见，比如被其他元素遮挡、下拉才能显示
    2.可以通过UI操作来该隐藏元素显示出来，再定位
        本案例中UI操作：鼠标悬停在可见元素“设置”上面


'''

from selenium import webdriver  # 导入webdriver包
import time
from selenium.webdriver.common.action_chains import ActionChains

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("https://www.baidu.com/")

#让隐藏元素显示出来
ele_set=driver.find_element_by_id("s-usersetting-top")
ActionChains(driver).move_to_element(ele_set).perform()


#定位隐藏元素“搜索设置”
ele_yincan=driver.find_element_by_xpath("//span[@class='set' and text()='搜索设置']")
ele_yincan.click()



time.sleep(5)
driver.quit()