'''

案例：定位到某元素后，获取该元素的重要属性、文本等。


'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")


#String ele.text属性                 //获取html元素的文本内容（title标签不行）
# <a href="http://www.sina1.com.cn" id="fwA">访问 新浪1 网站</a>
ele1=driver.find_element_by_id("fwA")
print(ele1.text)


#String driver.title属性                // 获取当前窗口标题（前提：driver应该是当前窗口，注意切换窗口）
print(driver.title)

#String driver. current_url属性            //获取当前窗口的页面网址
print(driver.current_url)



#String ele.get_attribute(String 属性名)方法   //获取html元素的某属性的值;xxx：要获取的属性
# <a href="http://www.sina1.com.cn" id="fwA">访问 新浪1 网站</a>
ele2=driver.find_element_by_id("fwA")
href=ele2.get_attribute("href")
print(href)


#bool ele.is_displayed()方法            判断html元素是否可见。TRue：可见。
# <span id="laodon">董哥13760453683</span>
ele3=driver.find_element_by_id("laodon")
print(ele3.is_displayed())

print("--------------------------------------------")

#bool ele.is_enabled()方法            判断html元素是否可用
# <input type="button" value="取消A" disabled="" id="cancelA">
ele4=driver.find_element_by_id("cancelA")
print(ele4.is_enabled())


#bool ele.is_selected()方法，用于单选按钮、复选框、下拉列表，是否是选中状态



time.sleep(5)
driver.quit()