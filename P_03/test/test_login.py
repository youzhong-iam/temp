import pytest

import time
import os,sys,allure
sys.path.append(os.getcwd())

from service.servier_login import ServiceLogin
from utils.readCesiDataUtil import read_yaml_and_transform
from utils.init_driver import initDriver
from utils.read_webConfigUtils import get_webConfig

class Test01(object):
    def setup(self):
        self.driver = initDriver()

        self.serviceLogin = ServiceLogin(self.driver, get_webConfig("config/webConfig.yaml")["baseUrl"])

    def teardown(self):
        time.sleep(5)
        self.driver.quit()

    #最先执行
    def setup_class(self):
        pass


    #最后执行
    def teardown_class(self):
        pass

    @allure.severity("minor")
    @allure.step(title="测试一些正向的测试用例:K001 K003")
    @pytest.mark.parametrize("d",read_yaml_and_transform("data/login.yaml","test_login_001"))
    def test_login_001(self,d):
        assert  self.serviceLogin.service_login_001(d)

    @allure.step(title="测试一些异常的测试用例:K002 K010")
    @pytest.mark.parametrize("d", read_yaml_and_transform("data/login.yaml", "test_login_002"))
    def test_login_002(self, d):
        assert self.serviceLogin.service_login_002(d)

    @pytest.mark.parametrize("d", read_yaml_and_transform("data/login.yaml", "test_login_003"))
    def test_login_003(self, d):
        assert self.serviceLogin.service_login_003(d)

    @pytest.mark.parametrize("d", read_yaml_and_transform("data/login.yaml", "test_login_004"))
    def test_login_004(self, d):
        assert self.serviceLogin.service_login_004(d)

    def test_login_005(self):
        assert False



