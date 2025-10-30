'''
案例：如何定位其他窗口上的元素


'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucesili.html")

# <a href="zucea.html" id="ZCA" target="_blank">注册A网页</a>
# <a href="zucea.html" id="ZCB" target="_blank">注册B网页</a>
driver.find_element_by_id("ZCA").click()
driver.find_element_by_id("ZCB").click()


# #切换到注册A窗口
target_url="/webzdh/zucea.html"
allHandler=driver.window_handles #[XX,XXX,XXX]
for x in allHandler:#x分别是每个窗口句柄
    driver.switch_to.window(x)
    a=driver.current_url #"http://oss.52studyit.net/webzdh/zucea.html"
    if target_url in a:
        break

#定位注册A窗口的元素
ele_emailA=driver.find_element_by_id("emailA")
ele_emailA.send_keys("123A@qq.com")




time.sleep(5)
driver.quit()