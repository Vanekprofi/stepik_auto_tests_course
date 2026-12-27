from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get("https://suninjuly.github.io/execute_script.html")

    # 1. Считываем значение x
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    
    # 2. Вычисляем результат по формуле
    y = calc(x)

    # 3. Находим текстовое поле для ответа
    answer_input = browser.find_element(By.ID, "answer")
    
    # 4. ПРОКРУТКА СТРАНИЦЫ: используем execute_script, чтобы элемент попал в область видимости
    # Это обойдет проблему с огромным футером, перекрывающим элементы
    browser.execute_script("arguments[0].scrollIntoView(true);", answer_input)
    
    # 5. Вводим полученный результат
    answer_input.send_keys(y)

    # 6. Отмечаем checkbox "I'm the robot"
    robot_checkbox = browser.find_element(By.ID, "robotCheckbox")
    robot_checkbox.click()

    # 7. Выбираем radiobutton "Robots rule!"
    robots_rule_radio = browser.find_element(By.ID, "robotsRule")
    robots_rule_radio.click()

    # 8. Находим кнопку Submit и тоже прокручиваем к ней страницу на всякий случай
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    browser.execute_script("arguments[0].scrollIntoView(true);", button)
    button.click()

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла