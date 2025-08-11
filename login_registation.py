#2
from selenium import webdriver
import time
from selenium.webdriver.support.select import Select
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.maximize_window()
#Откройте https://practice.automationtesting.in/
driver.get("https://practice.automationtesting.in/")
time.sleep(3)
#Нажмите на вкладку "My Account"
my_account = driver.find_element_by_id("menu-item-50").click()
time.sleep(3)
#В разделе "Register", введите email для регистрации
register_email = driver.find_element_by_id("reg_email")
register_email.send_keys("zxc@mail.ru")
time.sleep(3)
#В разделе "Register", введите пароль для регистрации
# составьте такой пароль, чтобы отобразилось "Medium" или "Strong", иначе регистрация не выполнится
# почту и пароль сохраните, потребуются в дальнейшем
register_password = driver.find_element_by_id("reg_password")
register_password.send_keys("zx12CV34bn56M789")
time.sleep(3)
#Нажмите на кнопку "Register"
register_btn = driver.find_element_by_name("login").click()
time.sleep(3)
driver.quit()

#3
from selenium import webdriver
import time
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.maximize_window()
#Откройте https://practice.automationtesting.in/
driver.get("https://practice.automationtesting.in/")
time.sleep(3)
#Нажмите на вкладку "My Account"
my_account = driver.find_element_by_id("menu-item-50").click()
time.sleep(3)
#В разделе "Login", введите email для логина
login_email = driver.find_element_by_id("username")
login_email.send_keys("zxc@mail.ru")
time.sleep(3)
#В разделе "Login", введите пароль для логина
login_password = driver.find_element_by_id("password")
login_password.send_keys("zx12CV34bn56M789")
time.sleep(3)
#Нажмите на кнопку "Login"
login_btn = driver.find_element_by_name("login").click()
time.sleep(3)
#Проверка, что на странице есть элемент "Logout"
logout_text = WebDriverWait(driver, 20).until(
    EC.text_to_be_present_in_element((By.LINK_TEXT, "Logout"), "Logout"))
driver.quit()