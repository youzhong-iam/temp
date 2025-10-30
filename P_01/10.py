'''
案例：JS定位法
功能：通过JS语法来定位元素并操作元素。

相关函数：
    void driver.execute_script(String js):执行js代码

    js代码：定位元素并操作元素。


学习JS代码：
    一.定位JS元素
        1.ID定位法。document.getElementById(id属性)
        2.class定位法。document.getElementsByClassName(class属性)[下标]
        3.name定位法。document.getElementsByName(name属性)[下标]
        4.CSS选择器定位法。document.querySelectorAll(CSS选择器)[下标]
    二.操作JS元素
        1.输入数据：JSEle.value='你要输入的值'
        2.点击：JSele.click()
        3.设置某标签的属性的值/为某标签新增新属性:JSEle.setAttribute('属性','值')
        4.删除某标签的某属性：JSEle.removeAttribute('属性')
        5.设置/修改CSS样式表：JSEle.setAttribute('style',"样式表")
'''



from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")


# ID定位法。document.getElementById(id属性)
# <input type="textA" name="userA" id="userA" placeholder="账号A" required="" value="" style="color:red;" >
# js="document.getElementById('userA').value='张三A'"
# driver.execute_script(js)


# class定位法。document.getElementsByClassName(class属性)[下标]
# <input type="telA" name="telA" id="telA"  class="telA telB" value="">
# js="document.getElementsByClassName('telA')[0].value='13760453683'"
# driver.execute_script(js)


# name定位法。document.getElementsByName(name属性)[下标]
# <input type="textA" name="userB" id="userB" placeholder="账号B" required="" value="" style="color:red;" >
# js="document.getElementsByName('userB')[0].value='张三B'"
# driver.execute_script(js)

# CSS选择器定位法。document.querySelectorAll(CSS选择器)[下标]
# <input type="textA" name="userA" id="userA" placeholder="账号A" required="" value="" style="color:red;" >
# js="document.querySelectorAll('#userA')[0].value='张三A'"
# driver.execute_script(js)


# 输入数据：JSEle.value='你要输入的值'


# 点击：JSele.click()
# <a href="http://www.sina1.com.cn" id="fwA">访问 新浪1 网站</a>
# js="document.getElementById('fwA').click()"
# driver.execute_script(js)


# 设置某标签的属性的值/为某标签新增新属性:JSEle.setAttribute('属性','值')
# <input type="emailA" name="emailA" id="emailA" placeholder="电子邮箱A" value="">
# js="document.getElementById('emailA').setAttribute('placeholder','哈哈')"
# driver.execute_script(js)



# 删除某标签的某属性：JSEle.removeAttribute('属性')
# <input type="emailA" name="emailA" id="emailA" placeholder="电子邮箱A" value="">
# js="document.getElementById('emailA').removeAttribute('placeholder')"
# driver.execute_script(js)

#设置/修改CSS样式表：JSEle.setAttribute('style',"样式表")
#<input type="telA" name="telA" id="telA"  class="telA telB" value="">
js="document.getElementById('telA').setAttribute('style','background-color:green;color:red;font-size:56px;')"
driver.execute_script(js)



time.sleep(5)
driver.quit()