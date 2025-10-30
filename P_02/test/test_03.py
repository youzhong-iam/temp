#案例：从文件中读取测试数据，并传递给测试函数。

import pytest
import os,sys
sys.path.append(os.getcwd())

from utils.readCesiDataUtil import read_yaml_and_transform

class TestLogin(object):
    def setup(self):
        print("setup")

    def teardown(self):
        print("teardown")

    def setup_class(self):
        print("setup_class")


    def teardown_class(self):
        print("teardown_class")

    @pytest.mark.parametrize("d",read_yaml_and_transform("data/03.yaml","test_login_001"))
    def test_login_001(self,d):
        print(d)
        assert True

    @pytest.mark.parametrize("d", read_yaml_and_transform("data/03.yaml", "test_login_002"))
    def test_login_002(self,d):
        print(d)
        assert True

