'''

案例：鼠标操作

'''

from selenium import webdriver  # 导入webdriver包
import time
from selenium.webdriver.common.action_chains import ActionChains

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")


#鼠标双击
# ele_zanhaoA=driver.find_element_by_id("userA")
# ele_zanhaoA.send_keys("张三")
# ActionChains(driver).double_click(ele_zanhaoA).perform()

#鼠标单击
# <button type="submitA" value="注册A" title="加入会员A">注册用户A</button>
# ele1=driver.find_element_by_xpath("//button[@value='注册A']")
# ActionChains(driver).click(ele1).perform()

#鼠标悬停

time.sleep(5)
driver.quit()