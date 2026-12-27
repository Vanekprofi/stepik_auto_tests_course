from selenium import webdriver
from selenium.webdriver.common.by import By
import time

try:
    browser = webdriver.Chrome()
    # Сначала проверяем на старой странице (должно пройти успешно)
    # Чтобы проверить баг на новой странице, просто замените ссылку на registration2.html
    link = "http://suninjuly.github.io/registration1.html" 
    browser.get(link)

    # Используем уникальные селекторы (по ID или уникальным классам/атрибутам)
    
    # 1. Поле First Name (ищем по уникальному id)
    input1 = browser.find_element(By.ID, "first_name")
    input1.send_keys("Ivan")
    
    # 2. Поле Last Name (ищем по уникальному id)
    input2 = browser.find_element(By.ID, "last_name")
    input2.send_keys("Petrov")
    
    # 3. Поле City (ищем по уникальному class)
    input3 = browser.find_element(By.CLASS_NAME, "city")
    input3.send_keys("Smolensk")
    
    # 4. Поле Country (ищем по уникальному id)
    input4 = browser.find_element(By.ID, "country")
    input4.send_keys("Russia")
    
    # 5. Кнопка отправки (ищем по CSS селектору) 
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    # успеваем скопировать код за 30 секунд (если появится алерт)
    time.sleep(10)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла