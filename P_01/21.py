'''
案例：常见控件的自动化操作

'''

from selenium import webdriver  # 导入webdriver包
import time
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.action_chains import ActionChains
import autoit

driver=webdriver.Chrome()

driver.maximize_window()
driver.implicitly_wait(10)

driver.get("http://oss.52studyit.net/webzdh/form.html")

#演示：文本框、密码框。多行文本框
'''
# <input type="text" name="username" id="username">
ele_name=driver.find_element_by_id("username")

#输入数据
ele_name.send_keys("张三")


#清空数据
time.sleep(2)
ele_name.clear()
'''


#演示：单选按钮
'''
性别:
    <input type="radio" name="sex" value="M" />男
    <input type="radio" name="sex" value="F" />女
    <input type="radio" name="sex" value="ry" />人妖
'''
#选中某选项
'''
attrName="sex"
target_value="F" #给：目标选项的value属性的值
ele1=driver.find_element_by_css_selector(f"input[type='radio'][name='{attrName}'][value='{target_value}']")
ele1.click()
'''

#获取用户选中的是哪个选项
'''
time.sleep(5) #方便手动选中某选项

attrName="sex"
eles=driver.find_elements_by_css_selector(f"input[type='radio'][name='{attrName}']")
userValue=""
for x in eles:
    if x.is_selected():
        userValue=x.get_attribute("value")
        break
print(f"用户选中的选项的value={userValue}")
'''

#判断某选项是否选中
'''
attrName="sex"
target_value="F" #给：目标选项的value属性的值
ele1=driver.find_element_by_css_selector(f"input[type='radio'][name='{attrName}'][value='{target_value}']")
status=ele1.is_selected()
if status:
    print("选中")
else:
    print("未选中")
'''


#演示：复选框
'''
爱好:
    <input type="checkbox" name="aihao" value="dalanqiu" >打篮球
    <input type="checkbox" name="aihao" value="tizuqiu">踢足球
    <input type="checkbox" name="aihao" value="wanyouxi">玩游戏<br>
'''
#全选
'''
attrName="aihao"
allOptons=driver.find_elements_by_css_selector(f"input[type='checkbox'][name='{attrName}']")
for x in allOptons:
    status=x.is_selected()
    if not status:
        x.click()
'''

#全不选
'''
attrName="aihao"
allOptons=driver.find_elements_by_css_selector(f"input[type='checkbox'][name='{attrName}']")
for x in allOptons:
    status = x.is_selected()
    if status:
        x.click()
'''


#反选
'''
attrName="aihao"
allOptons=driver.find_elements_by_css_selector(f"input[type='checkbox'][name='{attrName}']")
for x in allOptons:
    x.click()
'''

#选中N个选项：N>=0
'''
# target_values="dalanqiu,tizuqiu" #给：你想要选中的这些选项的value属性
# target_values="dalanqiu"
# target_values=""
target_values="dalanqiu,tizuqiu,wanyouxi"
attrName="aihao"
allOptons=driver.find_elements_by_css_selector(f"input[type='checkbox'][name='{attrName}']")
for x in allOptons:
    attrValue=x.get_attribute("value")#"dalanqiu"
    status = x.is_selected()
    if attrValue in target_values:#确保该选项一定是选中
        if not status:
            x.click()
    else:#确保该选项一定是未选中
        if status:
            x.click()

'''


#获取用户选中了哪些选项
'''
userData=""
attrName="aihao"
allOptons=driver.find_elements_by_css_selector(f"input[type='checkbox'][name='{attrName}']")
for x in allOptons:
    status=x.is_selected()
    if status:
        attrValue=x.get_attribute("value")
        userData+=attrValue+","

userData=userData[:-1]
print(f"用户选中了选项的values:{userData}")
'''



#判断某选项是否选中
'''
target_value="dalanqiu"
attrName='aihao'
ele=driver.find_element_by_css_selector(f"input[type='checkbox'][name='{attrName}'][value='{target_value}']")
if ele.is_selected():
    print("选中")
else:
    print("未选中")
'''

#演示：下拉列表
'''
学历:
    <select name="degree" >
        <option" value="bosi">博士</option>
        <option value="suosi">硕士</option>
        <option  value="yanjiusen">研究生</option>
        <option  value="benke" selected>本科</option>
        <option value="dazuan">大专</option>
        <option  value="gaozon">中专/高中</option>
        <option  value="cuzou">初中/小学</option>
    </select>
'''

#选中某选项
# attrName="degree"
# haha=Select(driver.find_element_by_css_selector(f"select[name='{attrName}']"))
# haha.select_by_index(1)
# haha.select_by_value("suosi")
# haha.select_by_visible_text("硕士")


#获取用户选中的是哪个选项
'''
time.sleep(7)
attrName="degree"
haha=Select(driver.find_element_by_css_selector(f"select[name='{attrName}']"))
userData=haha.first_selected_option.text
print(userData)
'''

#演示：文件框
#上传单文件/多文件
'''
# target_filesPath="C:/A/1.png,C:/A/2.png,C:/A/haha.txt"
target_filesPath="C:/A/haha.txt"

filePaths=''
a=target_filesPath.split(",")#[XX,XX,XXX]
for x in a:
    filePaths+='"'+x+'" '
filePaths=filePaths.replace("/","\\")


ele_zaopian=driver.find_element_by_id("zaopian")
ActionChains(driver).click(ele_zaopian).perform()
time.sleep(2)

autoit.win_wait("打开", 10)
autoit.control_send("打开", "Edit1", filePaths)
autoit.control_click("打开", "Button1")
'''


#演示：日期框
#输入某日期
target_riqi="2025-02-02"
ele_birthday=driver.find_element_by_id("birthday")

if ele_birthday.get_attribute("readonly"):
    driver.execute_script("arguments[0].removeAttribute('readonly')", ele_birthday)

driver.execute_script("arguments[0].value=arguments[1]",ele_birthday,target_riqi)



time.sleep(5)
driver.quit()