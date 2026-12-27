from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

link = "http://suninjuly.github.io/find_link_text"

try:
    browser = webdriver.Chrome()
    browser.get(link)

    # 1. Вычисляем зашифрованный текст ссылки по формуле из задания
    x = str(math.ceil(math.pow(math.pi, math.e) * 10000))
    
    # 2. Ищем ссылку по полному совпадению текста и кликаем по ней
    link_element = browser.find_element(By.LINK_TEXT, x)
    link_element.click()

    # 3. Заполняем открывшуюся форму (аналогично предыдущему заданию)
    input1 = browser.find_element(By.TAG_NAME, "input")
    input1.send_keys("Ivan")
    
    input2 = browser.find_element(By.NAME, "last_name")
    input2.send_keys("Petrov")
    
    input3 = browser.find_element(By.CLASS_NAME, "city")
    input3.send_keys("Smolensk")
    
    input4 = browser.find_element(By.ID, "country")
    input4.send_keys("Russia")
    
    # 4. Находим и нажимаем кнопку отправки
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла