#4
from selenium import webdriver
import time
from selenium.webdriver.support.select import Select
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.maximize_window()
#Откройте https://practice.automationtesting.in/
driver.get("https://practice.automationtesting.in/")
time.sleep(3)
#Залогиньтесь
my_account = driver.find_element_by_id("menu-item-50").click()
time.sleep(3)
login_email = driver.find_element_by_id("username")
login_email.send_keys("zxc@mail.ru")
time.sleep(3)
login_password = driver.find_element_by_id("password")
login_password.send_keys("zx12CV34bn56M789")
time.sleep(3)
login_btn = driver.find_element_by_name("login").click()
time.sleep(3)
#Нажмите на вкладку "Shop"
shop = driver.find_element_by_id("menu-item-40").click()
time.sleep(3)
#Откройте книгу "HTML 5 Forms"
html_5_forms = driver.find_element_by_tag_name('[alt="Mastering HTML5 Forms"]').click()
time.sleep(3)
#Тест, что заголовок книги называется: "HTML5 Forms"
book_title = driver.find_element_by_tag_name("h1")
book_title_text = book_title.text
assert book_title_text == "HTML5 Forms"
driver.quit()

#5
from selenium import webdriver
import time
from selenium.webdriver.support.select import Select
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.maximize_window()
#Откройте https://practice.automationtesting.in/
driver.get("https://practice.automationtesting.in/")
time.sleep(3)
#Залогиньтесь
my_account = driver.find_element_by_id("menu-item-50").click()
time.sleep(3)
login_email = driver.find_element_by_id("username")
login_email.send_keys("zxc@mail.ru")
time.sleep(3)
login_password = driver.find_element_by_id("password")
login_password.send_keys("zx12CV34bn56M789")
time.sleep(3)
login_btn = driver.find_element_by_name("login").click()
time.sleep(3)
#Нажмите на вкладку "Shop"
shop = driver.find_element_by_id("menu-item-40").click()
time.sleep(3)
#Откройте категорию "HTML"
html = driver.find_element_by_link_text("HTML").click()
#Тест, что отображается 3 товара
element = driver.find_element_by_css_selector(".cat-item.cat-item-19.current-cat")
element_get_text = element.text
assert "3" in element_get_text
driver.quit()

#6
from selenium import webdriver
import time
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.maximize_window()
driver.implicitly_wait(5)
#Открыть сайт
driver.get("https://practice.automationtesting.in/")
#Залогиниться
my_account = driver.find_element_by_id("menu-item-50").click()
login_email = driver.find_element_by_id("username")
login_email.send_keys("zxc@mail.ru")
login_password = driver.find_element_by_id("password")
login_password.send_keys("zx12CV34bn56M789")
login_btn = driver.find_element_by_name("login").click()
#Нажать на вкладку "Shop"
shop = driver.find_element_by_id("menu-item-40").click()
#Тест на сортировку
status_selector = driver.find_element_by_name("orderby")
status_selector_default_sorting = status_selector.get_attribute("value")
assert status_selector_default_sorting == "menu_order"
#Вариант с print
#if status_selector_default_sorting == "menu_order":
#    print("Выбрано значение Default sorting")
#else:
#    print("Выбрано другое значение:", status_selector_value)
#Отсортируйте товары по цене от большей к меньшей
element = driver.find_element_by_name("orderby")
select = Select(element)
select.select_by_value("price-desc")
#Снова объявите переменную с локатором основного селектора сортировки
element = driver.find_element_by_name("orderby")
#Тест, в селекторе выбран вариант сортировки по цене от большей к меньшей
status_selector = driver.find_element_by_name("orderby")
status_selector_high_to_low = status_selector.get_attribute("value")
assert status_selector_high_to_low == "price-desc"
driver.quit()

#7
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
#Открыть сайт
driver.get("https://practice.automationtesting.in/")
driver.maximize_window()
driver.implicitly_wait(5)
#Залогиниться
my_account = driver.find_element_by_id("menu-item-50").click()
login_email = driver.find_element_by_id("username")
login_email.send_keys("zxc@mail.ru")
login_password = driver.find_element_by_id("password")
login_password.send_keys("zx12CV34bn56M789")
login_btn = driver.find_element_by_name("login").click()
#Нажать на вкладку "Shop"
shop = driver.find_element_by_id("menu-item-40").click()
#Откройте книгу "Android Quick Start Guide"
android_quick_start_guide = driver.find_element_by_css_selector(".post-169 h3").click()
#тест, что содержимое старой цены = "₹600.00"
element = driver.find_element_by_css_selector(".price > del > span")
element_get_text = element.text
assert element_get_text == "₹600.00"
#тест, что содержимое новой цены = "₹450.00"
element = driver.find_element_by_css_selector(".price > ins > span")
element_get_text = element.text
assert element_get_text == "₹450.00"
#Добавьте явное ожидание и нажмите на обложку книги
book_cover = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, ".images")) )
book_cover.click()
#Добавьте явное ожидание и закройте предпросмотр нажав на крестик (кнопка вверху справа)
book_cover_close = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, ".pp_close")) )
book_cover_close.click()
driver.quit()

#8
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.maximize_window()
driver.implicitly_wait(5)
#Открыть сайт
driver.get("https://practice.automationtesting.in/")
#Нажать на вкладку "Shop"
shop = driver.find_element_by_id("menu-item-40").click()
#Добавьте в корзину книгу "HTML5 WebApp Development"
add_to_basket = driver.find_element_by_tag_name('[data-product_id="182"]').click()
#Добавьте тест, что возле корзины(вверху справа) количество товаров = "1 Item", а стоимость = "₹180.00"
element = driver.find_element_by_css_selector("#wpmenucartli > a > i")
element_get_text = element.text
assert "1 Item", "₹180.00" in element_get_text
#Перейдите в корзину
basket = driver.find_element_by_id("wpmenucartli").click()
#Используя явное ожидание, проверьте что в Subtotal отобразилась стоимость
subtotal = WebDriverWait(driver, 10).until(
    EC.invisibility_of_element_located((By.CSS_SELECTOR, "#page-34 > div > div.woocommerce > div.cart-collaterals > div > table")))
#Используя явное ожидание, проверьте что в Total отобразилась стоимость
total = WebDriverWait(driver, 10).until(
    EC.invisibility_of_element_located((By.CSS_SELECTOR, "#page-34 > div > div.woocommerce > div.cart-collaterals > div > table > tbody > tr.order-total > td > strong > span")))
driver.quit()

#9
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.maximize_window()
driver.implicitly_wait(5)
#Открыть сайт
driver.get("https://practice.automationtesting.in/")
#Нажать на вкладку "Shop"
shop = driver.find_element_by_id("menu-item-40").click()
#Добавьте в корзину книги "HTML5 WebApp Development" и "JS Data Structures and Algorithm"
# Перед добавлением первой книги, проскролльте вниз на 300 пикселей
# После добавления 1-й книги добавьте sleep
driver.execute_script("window.scrollBy(0, 300);")
add_to_basket_webapp_develpment = driver.find_element_by_tag_name('[data-product_id="182"]').click()
time.sleep(3)
add_to_basket_js_data = driver.find_element_by_tag_name('[data-product_id="180"]').click()
#Перейдите в корзину
basket = driver.find_element_by_id("wpmenucartli").click()
#Удалите первую книгу
# Перед удалением добавьте sleep
time.sleep(3)
del_first_book = driver.find_element_by_css_selector("tr:nth-child(1) > td.product-remove > a").click()
#Нажмите на Undo (отмена удаления)
#driver.back()
#undo = driver.find_element_by_css_selector("#page-34 > div > div.woocommerce > div.woocommerce-message > a").click()
undo = driver.find_element_by_link_text("Undo?").click()
#В Quantity увеличьте количество товара до 3 шт для "JS Data Structures and Algorithm“
# Предварительно очистите поле с помощью локатор_поля.clear()
quantity_js_data_del = driver.find_element_by_name("cart[045117b0e0a11a242b9765e79cbf113f][qty]").clear()
quantity_js_data = driver.find_element_by_name("cart[045117b0e0a11a242b9765e79cbf113f][qty]").send_keys(3)
#Нажмите на кнопку "UPDATE BASKET"
update_basket_btn = driver.find_element_by_name("update_cart").click()
#Добавьте тест, что value элемента quantity для "JS Data Structures and Algorithm" равно 3
quantity_js_data = driver.find_element_by_name("cart[045117b0e0a11a242b9765e79cbf113f][qty]")
quantity_js_data_check = quantity_js_data.get_attribute("value")
assert quantity_js_data_check == "3"
time.sleep(3)
#Нажмите на кнопку "APPLY COUPON"
# Перед нажатием добавьте sleep
apply_coupon = driver.find_element_by_name("apply_coupon").click()
#Добавьте тест, что возникло сообщение: "Please enter a coupon code."
message = driver.find_element_by_css_selector("#page-34 > div > div.woocommerce > ul > li")
message_get_text = message.text
assert message_get_text == "Please enter a coupon code."
driver.quit()

#10
from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.maximize_window()
driver.implicitly_wait(5)
#Открыть сайт
driver.get("https://practice.automationtesting.in/")
#Нажмите на вкладку "Shop" и проскролльте на 300 пикселей вниз
shop = driver.find_element_by_id("menu-item-40").click()
driver.execute_script("window.scrollBy(0, 300);")
#Добавьте в корзину книгу "HTML5 WebApp Development"
add_to_basket_webapp_develpment = driver.find_element_by_tag_name('[data-product_id="182"]').click()
#Перейдите в корзину
view_basket = driver.find_element_by_link_text("View Basket").click()
#Нажмите "PROCEED TO CHECKOUT"
# Перед нажатием, добавьте явное ожидание
proceed_to_checkout_btn = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "#page-34 > div > div.woocommerce > div > div > div > a")) )
proceed_to_checkout_btn.click()
#Заполните все обязательные поля
# Перед заполнением first name, добавьте явное ожидание
# Для заполнения country нужно: нажать на селектор - > ввести название в поле ввода - > нажать на вариант который отобразится ниже ввода
# Чтобы выбрать селектор нижний вариант после ввода, используйте кнопку нажмите на неё, затем на вариант в списке ниже
#element = WebDriverWait(driver, 10).until(
#    EC.visibility_of_element_located(By.ID, "billing_first_name"))
first_name = driver.find_element_by_name("billing_first_name")
first_name.send_keys("Kate")
last_name = driver.find_element_by_name("billing_last_name")
last_name.send_keys("Ivanova")
email_address = driver.find_element_by_name("billing_email")
email_address.send_keys("kateiva@mail.ru")
phone = driver.find_element_by_name("billing_phone")
phone.send_keys("89995553322")
country = driver.find_element_by_id("select2-chosen-1").click()
address_1 = driver.find_element_by_id("billing_address_1")
address_1.send_keys("1st Floor")
address_2 = driver.find_element_by_id("billing_address_2")
address_2.send_keys("C 2a/82")
city = driver.find_element_by_id("billing_city")
city.send_keys("New Delhi")
state = driver.find_element_by_id("select2-result-label-25").click()
postcode = driver.find_element_by_id("billing_postcode")
postcode.send_keys("12345")
#Выберите способ оплаты "Check Payments"
# Перед выбором, проскролльте на 600 пикселей вниз и добавьте sleep
driver.execute_script("window.scrollBy(0, 600);")
time.sleep(3)
option = driver.find_element_by_css_selector("[value='cheque']")
option.click()
#Нажмите PLACE ORDER
place_order_btn = driver.find_element_by_id("place_order").click()
#Используя явное ожидание, проверьте что отображается надпись "Thank you. Your order has been received."
phrase = WebDriverWait(driver, 10).until(
    EC.text_to_be_present_in_element((By.CSS_SELECTOR, "#page-35 > div > div.woocommerce > p.woocommerce-thankyou-order-received"), "Thank you. Your order has been received."))
#Используя явное ожидание, проверьте что в Payment Method отображается текст "Check Payments"
payment_method = WebDriverWait(driver, 10).until(
    EC.text_to_be_present_in_element((By.CSS_SELECTOR, "#page-35 > div > div.woocommerce > ul > li.method > strong"), "Check Payments"))
driver.quit()
