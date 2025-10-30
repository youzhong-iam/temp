#案例：用pytest框架来重新组织代码

from selenium import webdriver  # 导入webdriver包
import time


class Test01(object):
    def setup(self):
        pass

    def teardown(self):
        pass

    #最先执行
    def setup_class(self):
        self.driver = webdriver.Chrome()

        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

    #最后执行
    def teardown_class(self):
        time.sleep(5)
        self.driver.quit()


    def test_login_001(self):
        self.driver.get("http://oss.52studyit.net/webzdh/zucea.html")

        ele_zanhaoA = self.driver.find_element_by_id("userA")
        ele_zanhaoA.send_keys("张三A")
        assert True
