from selenium import webdriver
import time
from selenium.webdriver.support.select import Select
driver = webdriver.Chrome(executable_path='C:/chromedriver.exe')
driver.maximize_window()
#Откройте https://practice.automationtesting.in/
driver.get("https://practice.automationtesting.in/")
time.sleep(3)
#Проскролльте страницу вниз на 600 пикселей
driver.execute_script("window.scrollBy(0, 600);")
time.sleep(3)
#Нажмите на название книги "Selenium Ruby" или на кнопку "READ MORE"
selenium_ruby = driver.find_element_by_tag_name('[alt="Selenium Ruby"]').click()
time.sleep(3)
#Нажмите на вкладку "REVIEWS"
reviews = driver.find_element_by_css_selector("li.reviews_tab > a").click()
time.sleep(3)
#Поставьте 5 звёзд
your_rating = driver.find_element_by_css_selector("a.star-5").click()
time.sleep(3)
#Заполните поле "Review" сообщением: "Nice book!"
review = driver.find_element_by_id("comment")
review.send_keys("Nice book!")
time.sleep(3)
#Заполните поле "Name"
name = driver.find_element_by_id("author")
name.send_keys("Kate")
time.sleep(3)
#Заполните "Email"
email = driver.find_element_by_id("email")
email.send_keys("kate@mail.ru")
time.sleep(3)
#Нажмите на кнопку "SUBMIT"
submit_btn = driver.find_element_by_id("submit").click()
driver.quit()