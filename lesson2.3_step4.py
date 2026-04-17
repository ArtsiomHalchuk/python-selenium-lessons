from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import math

def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))

try:
    link = "http://suninjuly.github.io/alert_accept.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # нажимаем кнопку
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    # принимаем confirm
    confirm = browser.switch_to.alert
    confirm.accept()


    # решаем пример
    x_value = browser.find_element(By.ID, "input_value")
    x = x_value.text
    y = calc(x)

    input1 = browser.find_element(By.ID, "answer")
    input1.send_keys(y)


    # отправляем форму
    browser.find_element(By.CSS_SELECTOR, "button.btn").click()

    time.sleep(5)

finally:
    browser.quit()