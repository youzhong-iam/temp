'''
案例：定位并操作隐藏元素的方法1

思路：
    1.找到哪个属性/CSS样式表导致该元素隐藏啦
    2.通过JS把导致该元素的属性/样式的值修改/删除啦，这样该元素就不隐藏啦，就能正常定位啦。

'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")



#通过JS来修改隐藏元素的样式
js="document.getElementById('laodon').setAttribute('style','display:block;')"
driver.execute_script(js)


#隐藏标签：<span id="laodon">董哥13760453683</span>
ele_yincan=driver.find_element_by_id("laodon")
print(ele_yincan.text)

time.sleep(5)
driver.quit()