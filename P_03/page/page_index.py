#页面：首页

from selenium.webdriver.common.by import By

from utils.page_base import PageBase

class PageIndex(PageBase):
    pathUrl="/"
    loc_login=By.XPATH,"//a[text()='登录' and @href='/simple/login']"

    def __init__(self,driver,base_url):
        PageBase.__init__(self,driver,base_url)

    #打开网页
    def openUrl(self):
        self.open(PageIndex.pathUrl)


    #点击“登录”按钮
    def click_login(self):
        self.click(PageIndex.loc_login)


