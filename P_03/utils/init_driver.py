from selenium import webdriver  # 导入webdriver包

def initDriver():
    driver = webdriver.Chrome()

    driver.maximize_window()
    driver.implicitly_wait(10)

    return driver