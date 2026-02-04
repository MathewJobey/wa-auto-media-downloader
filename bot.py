import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service #Use write chrome instead of edge to use chrome browser
from webdriver_manager.microsoft import EdgeChromiumDriverManager #ChromeDriverManager for chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

#Browser as it is after finishing the task
options=webdriver.EdgeOptions()
options.add_experimental_option("detach", True)

print("Launching Edge Browser...")
driver=webdriver.Edge(service=Service(EdgeChromiumDriverManager().install()), options=options) #Change Edge to Chrome for chrome browser

driver.get("https://web.whatsapp.com")

# --- STEP 2: THE HUMAN PAUSE ---
print("\n--- ACTION REQUIRED ---")
print("1. Scan the QR code with your phone.")
print("2. Wait until your chat list loads completely.")
input("3. Then, press ENTER here in the terminal to continue...")

# --- STEP 3: FIND THE GROUP ---
target_name = input("Enter the EXACT name of the group/person: ")

print(f"Searching for '{target_name}'...")
try:
    # This logic is IDENTICAL to Chrome.
    # The HTML of the website doesn't change just because we changed browsers.
    search_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]'  )
    