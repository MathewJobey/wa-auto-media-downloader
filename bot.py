import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

#Browser as it is after finishing the task
options=webdriver.ChromeOptions()
options.add_experimental_option("detach", True)

