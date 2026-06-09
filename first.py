from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

# -----------------------------
# Pause Function
# -----------------------------
def pause():
    time.sleep(3)

# -----------------------------
# Chrome Options
# -----------------------------
options = Options()
options.add_experimental_option(
    "prefs",
    {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    }
)
options.add_argument("--disable-save-password-bubble")
options.add_argument("--incognito")

# -----------------------------
# Launch Browser
# -----------------------------
driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 20)
actions = ActionChains(driver)

try:
    # -----------------------------
    # Open Website
    # -----------------------------
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    print("Website Opened Successfully")
    pause()

    # -----------------------------
    # Login
    # -----------------------------
    wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys("standard_user")

    print("Username Entered")
    pause()

    driver.find_element(By.ID, "password").send_keys("secret_sauce")

    print("Password Entered")
    pause()

    driver.find_element(By.ID, "login-button").click()

    print("Login Successful")
    pause()

    # -----------------------------
    # Verify Products Page
    # -----------------------------
    wait.until(
        EC.visibility_of_element_located((By.XPATH, "//span[text()='Products']"))
    )

    print("Products Page Loaded")
    pause()

    # -----------------------------
    # Sort Products High to Low
    # -----------------------------
    sort_dropdown = wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "product_sort_container"))
    )

    select = Select(sort_dropdown)
    select.select_by_value("hilo")

    print("Products Sorted: Price (High to Low)")
    pause()

    # -----------------------------
    # DYNAMIC STEP: Add ALL Products from First to Last
    # -----------------------------
    print("Finding all 'Add to cart' buttons on the page...")
    
    # This finds every button whose ID starts with "add-to-cart-"
    add_to_cart_buttons = driver.find_elements(By.CSS_SELECTOR, 'button[id^="add-to-cart-"]')
    
    print(f"Found {len(add_to_cart_buttons)} products. Adding all to cart from top to bottom...")
    
    # Loop through each button found and click it
    for index, button in enumerate(add_to_cart_buttons, start=1):
        # Optional: Scroll to the item so you can watch it get added
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        time.sleep(0.5) 
        
        button.click()
        print(f"-> Product {index} added to cart.")
        time.sleep(1) # Short pause between clicks to visually follow along

    print("All items successfully added to cart!")
    pause()

    # -----------------------------
    # Open Cart
    # -----------------------------
    wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))
    ).click()

    print("Cart Opened")
    pause()

    # -----------------------------
    # Verify Cart Page
    # -----------------------------
    wait.until(
        EC.visibility_of_element_located((By.XPATH, "//span[text()='Your Cart']"))
    )

    print("Cart Page Verified")
    print("Current URL:", driver.current_url)
    pause()

    # -----------------------------
    # Scroll Operations inside Cart Window
    # -----------------------------
    print("Executing downscroll operation to footer view...")
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    pause()

    print("Executing upscroll operation back to the top area...")
    driver.execute_script("window.scrollTo(0, 0);")
    pause()

    # -----------------------------
    # Checkout
    # -----------------------------
    checkout_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "checkout"))
    )

    driver.execute_script("arguments[0].scrollIntoView();", checkout_btn)
    pause()

    checkout_btn.click()

    print("Checkout Clicked")
    pause()

    # -----------------------------
    # Customer Information
    # -----------------------------
    wait.until(
        EC.visibility_of_element_located((By.ID, "first-name"))
    ).send_keys("Roshan")

    print("First Name Entered")
    pause()

    driver.find_element(By.ID, "last-name").send_keys("Manandhar")

    print("Last Name Entered")
    pause()

    driver.find_element(By.ID, "postal-code").send_keys("44600")

    print("Postal Code Entered")
    pause()

    driver.find_element(By.ID, "continue").click()

    print("Continue Button Clicked")
    pause()

    # -----------------------------
    # Checkout Overview
    # -----------------------------
    wait.until(
        EC.visibility_of_element_located((By.XPATH, "//span[text()='Checkout: Overview']"))
    )

    print("Checkout Overview Loaded")
    pause()

    # -----------------------------
    # Finish Order
    # -----------------------------
    wait.until(
        EC.element_to_be_clickable((By.ID, "finish"))
    ).click()

    print("Finish Button Clicked")
    pause()

    # -----------------------------
    # Verify Success Message
    # -----------------------------
    success_msg = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'Thank you for your order')]"))
    )

    print("SUCCESS:", success_msg.text)
    pause()

    # -----------------------------
    # Back To Products
    # -----------------------------
    wait.until(
        EC.element_to_be_clickable((By.ID, "back-to-products"))
    ).click()

    print("Returned To Products")
    pause()

    # -----------------------------
    # Mouse Hover on Burger Menu Button
    # -----------------------------
    menu_button = wait.until(
        EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))
    )
    
    print("Hovering mouse cursor over the main menu button...")
    actions.move_to_element(menu_button).perform()
    pause()

    menu_button.click()
    print("Menu Opened")
    pause()

    # -----------------------------
    # Logout
    # -----------------------------
    wait.until(
        EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))
    ).click()

    print("Logout Successful")
    pause()

except Exception as e:
    print("\nERROR OCCURRED:")
    print(e)

finally:
    input("\nPress Enter to close browser...")
    driver.quit()
    print("Browser Closed")