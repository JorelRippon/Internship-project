from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import presence_of_element_located
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome
driver.maximize_window()
wait = WebDriverWait

product_name = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR,