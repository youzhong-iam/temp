#案例：初始化 和清扫。
'''
setup_class:永远是最先执行的，用于测试类级别的初始化工作。具体什么工作由代码来决定。
teardown_class:永远是最后执行的。用于测试类级别的首尾工作。具体什么工作由代码来决定。

setup:每个用例都会触发一次。都是在执行用例之前执行的。用于用例级别的初始化工作。具体什么工作由代码来决定。
teardown:每个用例都会触发一次。都是在执行用例之后执行的。用于用例级别的扫尾工作。具体什么工作由代码来决定。

'''


class Test01(object):
    def setup(self):
        print("setup")

    def teardown(self):
        print("teardown")

    #最先执行
    def setup_class(self):
        print("setup_class")

    #最后执行
    def teardown_class(self):
        print("teardown_class")


    def test_login_001(self):
        print("001")
        assert True

    def test_login_0002(self):
        print("002")
        assert True