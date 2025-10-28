from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

import time
import os


# # setup Webdriver
# service = Service(executable_path="chromedriver.exe")
# driver = webdriver.Chrome(options=options)

chrome_options = Options()  
prefs ={
    "profile.default_content_setting_values.notifications": 1,
    "profile.default_content_setting_values.geolocation": 1
}

chrome_options.add_experimental_option("prefs", prefs)



driver = webdriver.Chrome(options=chrome_options)

try:
    # Open Login page 
    driver.get("https://hotpoint-sandbox-986896129517.us-central1.run.app/login")
    
    driver.maximize_window()
    
    #Fill out the login form
    email_field = driver.find_element(By.NAME,"username")
    password_field = driver.find_element(By.NAME, "password")
    login_button = driver.find_element(By.CLASS_NAME, "submit-btn")

    email_field.send_keys("XXXXXXXXXXXXXXXXXX")
    password_field.send_keys("XXXXXXXXXXXXXXXXXX")

    # Click 'Remember me'
    # remember_checkbox = driver.find_element(By.NAME, "remember")
    # remember_checkbox.click()

    # Click login button
    login_button.click()

    # Wait for the page to load
    time.sleep(5)

    # Optional: print current page title to confirm login
    print("Logged in. Current page:", driver.title)

    # On the navbar click the dropdow nmenu
    b2b_link = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((By.XPATH, "//span[text()='B2B']/ancestor::a"))
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", b2b_link)
    b2b_link.click()

    print("Clicked on B2B")

    # wait for submenu
    meetings_element = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((By.XPATH, "//span[text()='Meetings']/ancestor::a"))
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", meetings_element)
    meetings_element.click()

    print("Clicked on Meetings")

    time.sleep(5)

    # click on add-meeting button
    add_meeting_button = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'ADD MEETING')]"))
    )
    add_meeting_button.click()

    print("Clicked on Add Meeting")

    time.sleep(5)

    # wait for modal to appear the fill out the form
    meeting_modal = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "events_modal"))
    )
    print("Modal is visible")

    # fill out the form
    # account_select = meeting_modal.find_element(By.ID, "account_id")
    # driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", account_select)
    # account_select.click()
    account_container = WebDriverWait(meeting_modal, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//span[@id='select2-account_id-container']"))
    )

    account_container.click() 

    account_input = WebDriverWait(meeting_modal,10).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@class='select2-search__field']"))
    )
    account_input.send_keys("Testing")

    first_option = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//li[contains(@class,'select2-results__option') and not(contains(@class,'select2-results__option--Searching'))]")
        )
    )
    time.sleep(0.5)

    ActionChains(driver).move_to_element(first_option).click().perform()

    print("Account selected")

    name_input = meeting_modal.find_element(By.ID, "name")
    name_input.send_keys("Test Meeting 101")

    print("Meeting Name entered")

    time.sleep(2)

    location_input = meeting_modal.find_element(By.ID, "event_location")
    location_input.send_keys("Corner Plaza")
    first_suggestion = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".pac-item"))
    )
    ActionChains(driver).move_to_element(first_suggestion).click().perform()

    print("Location selected")

    time.sleep(2)

    description_input = meeting_modal.find_element(By.ID, "description")
    description_input.send_keys("This is a test meeting 101")

    print("Description entered")

    time.sleep(2)

    start_input = meeting_modal.find_element(By.ID, "start_time")
    start_input.send_keys("2025-10-25T14:30")

    end_input = meeting_modal.find_element(By.ID, "end_time")
    end_input.send_keys("2025-10-25T15:30")

    print("Start and end time entered")

    # WebDriverWait(driver,5).until(
    #     EC.text_to_be_present_in_element((By.CSS_SELECTOR, "li.select2-results__option--highlighted"),"Testing")
    # )

    submit_btn = WebDriverWait(meeting_modal, 20).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn.btn-sm.btn-primary.submit-btn"))
    )
    submit_btn.click()

    print("Meeting created")

    time.sleep(5)

    WebDriverWait(driver, 20).until(
        EC.invisibility_of_element_located((By.ID, "events_modal"))
    )

    print("Modal is invisible")


    time.sleep(5)



finally:
    # Close the browser
    driver.quit()    