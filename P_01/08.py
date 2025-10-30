'''
案例：演示CSS选择器定位法。

功能：根据CSS选择器语法来定位N个标签。

相关函数：
    Ele find_element_by_css_selector(String css选择器)
    List[ELe] find_elements_by_css_selector(String css选择器)

'''

from selenium import webdriver  # 导入webdriver包
import time

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/zucea.html")

#演示：#id
# <input type="textA" name="userA" id="userA" placeholder="账号A" required="" value="" style="color:red;" >
# ele_zanhaoA=driver.find_element_by_css_selector("#userA")
# ele_zanhaoA.send_keys("张三A")

#演示：.class
# <input type="telA" name="telA" id="telA"  class="telA telB" value="">
# ele_phone=driver.find_element_by_css_selector(".telA")
# ele_phone=driver.find_element_by_css_selector(".telB")
# ele_phone=driver.find_element_by_css_selector(".telA.telB")
# ele_phone=driver.find_element_by_css_selector("input.telA.telB")
# ele_phone.send_keys("13760453683")

#演示：标签名
# eles_input=driver.find_elements_by_css_selector("input")
# ele_zanhaoB=eles_input[1]
# ele_zanhaoB.send_keys("张三B")

#演示5种属性选择器：
# <input type="emailA" name="emailA" id="emailA" placeholder="电子邮箱A" value="">
# ele_email=driver.find_element_by_css_selector("input[placeholder='电子邮箱A']")
# ele_email.send_keys("123@qq.com")


#演示：子代选择器
'''
<p id="p1">
        <label for="userA">账号A</label>
        <input  >
        <input type="textA" name="userB" id="userB" placeholder="账号B" required="" value="" style="color:red;" >
</p>
'''
#方法1
# ele_zanhaoA=driver.find_element_by_css_selector("p#p1 > input")
# ele_zanhaoA.send_keys("张三A")


#方法2
# ele_fu=driver.find_element_by_id("p1")
# ele_zanhaoA=ele_fu.find_element_by_css_selector("input")
# ele_zanhaoA.send_keys("张三A")


#演示：后代选择器
'''
<div id="zc">
		<fieldset>
		    <legend>注册用户A</legend>
			<p id="p1">
				<label for="userA">账号A</label>
		 		<input type="textA" name="userA" id="userA" placeholder="账号A" required="" value="" style="color:red;" >
		 		<input type="textA" name="userB" id="userB" placeholder="账号B" required="" value="" style="color:red;" >
			</p>
	 		<p>
				<label for="password">密码A</label>		
				<input type="password" name="passwordA" id="passwordA" placeholder="密码A" value="">
	 		</p>
			<p>
				<label for="telA">电话号码A</label>
				<input >				
			</p>
....
</div>
'''
# eles=driver.find_elements_by_css_selector("div#zc input")
# ele_phone=eles[3]
# ele_phone.send_keys("13760453683")


#演示：同辈相邻兄弟选择器
'''
<fieldset>
		    <legend>注册用户A</legend>
			<p id="p1">
				<label for="userA">账号A</label>
		 		<input type="textA" name="userA" id="userA" placeholder="账号A" required="" value="" style="color:red;" >
		 			<input type="textA" name="userB" id="userB" placeholder="账号B" required="" value="" style="color:red;" >
			</p>
	 		<p>
				<label for="password">密码A</label>		
				<input>
	 		</p>
</fieldset>
'''
ele_pwd=driver.find_element_by_css_selector("p#p1 + p > input")
ele_pwd.send_keys("123456")



time.sleep(5)
driver.quit()