from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
    return str(math.log(abs(12 * math.sin(int(x)))))

try:
    browser = webdriver.Chrome()
    browser.get("https://suninjuly.github.io/math.html")

    # 1. Считываем значение x из элемента с id="input_value"
    x_element = browser.find_element(By.ID, "input_value")
    x = x_element.text
    
    # 2. Вычисляем результат по формуле
    y = calc(x)

    # 3. Вводим полученный результат в текстовое поле с id="answer"
    answer_input = browser.find_element(By.ID, "answer")
    answer_input.send_keys(y)

    # 4. Отмечаем checkbox "I'm the robot" (id="robotCheckbox")
    robot_checkbox = browser.find_element(By.ID, "robotCheckbox")
    robot_checkbox.click()

    # 5. Выбираем radiobutton "Robots rule!" (id="robotsRule")
    robots_rule_radio = browser.find_element(By.ID, "robotsRule")
    robots_rule_radio.click()

    # 6. Нажимаем кнопку Submit
    button = browser.find_element(By.CSS_SELECTOR, "button.btn")
    button.click()

finally:
    # успеваем скопировать код за 30 секунд
    time.sleep(30)
    # закрываем браузер после всех манипуляций
    browser.quit()

# не забываем оставить пустую строку в конце файла