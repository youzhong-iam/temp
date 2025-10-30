#页面：个人中心页面

from selenium.webdriver.common.by import By

from utils.page_base import PageBase

class PageUser(PageBase):
    pathUrl="/ucenter/index"
    loc_nichen=By.CSS_SELECTOR,"div.user_info > h2"

    def __init__(self,driver,base_url):
        PageBase.__init__(self,driver,base_url)

    #打开网页
    def openUrl(self):
        self.open(PageUser.pathUrl)

    #获取昵称标签的文本内容
    def getNichenText(self):
        return self.getEleText(PageUser.loc_nichen)



