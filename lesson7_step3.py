from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

try:
    browser = webdriver.Chrome()
    # Можно менять ссылку на selects2.html для проверки универсальности
    browser.get("https://suninjuly.github.io/selects1.html")

    # 1. Находим числа на странице. В этом задании они обычно обернуты в классы num1 и num2
    num1_element = browser.find_element(By.CSS_SELECTOR, ".num1")
    num2_element = browser.find_element(By.CSS_SELECTOR, ".num2")
    
    # 2. Получаем их текст и преобразуем в целые числа для сложения
    num1 = int(num1_element.text)
    num2 = int(num2_element.text)
    
    # 3. Считаем сумму
    total = num1 + num2

    # 4. Находим выпадающий список и оборачиваем его в класс Select
    dropdown = browser.find_element(By.CSS_SELECTOR, "select")
    select = Select(dropdown)
    
    # 5. Выбираем значение по видимому тексту. 
    # ВАЖНО: преобразуем число total в строку str(total), иначе будет ошибка!
    select.select_by_visible_text(str(total))

    # 6. Находим и нажимаем кнопку Submit
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    # успеваем скопировать код за 10-15 секунд
    time.sleep(15)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла