from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

try:
    browser = webdriver.Chrome()
    browser.get("http://suninjuly.github.io/file_input.html")

    # 1. Заполняем текстовые поля (используем атрибут name, как в стандартной форме Stepik)
    browser.find_element(By.NAME, "firstname").send_keys("Ivan")
    browser.find_element(By.NAME, "lastname").send_keys("Petrov")
    browser.find_element(By.NAME, "email").send_keys("ivan.petrov@example.com")

    # 2. Подготовка файла для загрузки
    # Получаем абсолютный путь к директории, где лежит этот скрипт
    current_dir = os.path.abspath(os.path.dirname(__file__))
    # Формируем полный путь к новому файлу
    file_path = os.path.join(current_dir, 'test_file.txt')
    
    # Создаем пустой текстовый файл (или перезаписываем существующий)
    with open(file_path, 'w') as file:
        pass  # файл остается пустым

    # 3. Находим элемент input type="file" и отправляем ему АБСОЛЮТНЫЙ путь к файлу
    file_input = browser.find_element(By.CSS_SELECTOR, "input[type='file']")
    file_input.send_keys(file_path)

    # 4. Находим и нажимаем кнопку Submit
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

    # Опционально: можно вывести текст алерта в консоль, чтобы точно его не пропустить
    # alert = browser.switch_to.alert
    # print("Проверочный код:", alert.text)

finally:
    # успеваем скопировать код за 15 секунд
    time.sleep(15)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла
