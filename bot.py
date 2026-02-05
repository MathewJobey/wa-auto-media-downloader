import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# This is the 'fix' you found! 
# It tells Selenium to use the new Microsoft link instead of the broken old one.
os.environ["SE_DRIVER_MIRROR_URL"] = "https://msedgedriver.microsoft.com"
print("Launching Edge using the new Mirror URL...")

options = webdriver.EdgeOptions()
options.add_experimental_option("detach", True)

driver=webdriver.Edge(options=options)
driver.get("https://web.whatsapp.com")

# --- STEP 2: THE HUMAN PAUSE ---
print("\n--- ACTION REQUIRED ---")
print("1. Scan the QR code with your phone.")
print("2. Wait until your chat list loads completely.")
input("3. Then, press ENTER here in the terminal to continue...")

# --- STEP 3: FIND THE GROUP ---
target_name = input("Enter the EXACT name of the group/person: ") #saves what u write in terminal into a variable

print(f"Searching for '{target_name}'...")
try:
    # This logic is IDENTICAL to Chrome.
    # The HTML of the website doesn't change just because we changed browsers.
    search_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]') #look for div block with text editable area 
    search_box.click()
    search_box.clear()
    search_box.send_keys(target_name)
    
    time.sleep(2)  # Wait for search results to load
    
    search_box.send_keys(Keys.ENTER)  # Press Enter to open the chat using keys
    print(f"'{target_name}' chat opened successfully!")
    
except Exception as e:
    print(f"An error occurred: {e}")
    print("Please make sure the group/person name is correct and try again.")