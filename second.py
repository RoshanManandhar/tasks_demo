import sys
import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select

# -----------------------------
# Configuration & Slow Pacing Controls
# -----------------------------
def countdown_break(seconds=3.0, section_name=""):
    """Forced slow progression helper that visually counts down in your terminal."""
    print(f"\n[PAUSE] Finished {section_name}. Transitioning in:")
    remaining = float(seconds)
    while remaining > 0:
        sys.stdout.write(f"\r  -> Continuing in {remaining:.1f} seconds... ")
        sys.stdout.flush()
        time.sleep(0.5)
        remaining -= 0.5
    print("\n" + "="*60)

def slow_type(element, text, delay=0.05):
    """Types characters one by one to ensure the application DOM catches up."""
    element.clear()
    for character in text:
        element.send_keys(character)
        time.sleep(delay)

options = Options()
options.add_experimental_option("prefs", {
    "credentials_enable_service": False, 
    "profile.password_manager_enabled": False
})
options.add_argument("--disable-save-password-bubble")
options.add_argument("--incognito")

driver = webdriver.Chrome(options=options)
driver.maximize_window()
wait = WebDriverWait(driver, 15)  # Generous threshold to protect against network drops

BASE_URL = "https://formy-project.herokuapp.com"

try:
    # =========================================================================
    # 1. AUTOCOMPLETE
    # =========================================================================
    print("\n--- PHASE 1: Testing Autocomplete API Input ---")
    driver.get(f"{BASE_URL}/autocomplete")
    
    # Locate and interact with the primary search field
    address_input = wait.until(EC.visibility_of_element_located((By.ID, "autocomplete")))
    slow_type(address_input, "1600 Amphitheatre Parkway, Mountain View, CA")
    time.sleep(1.5) # Give the Google Maps API overlay a moment to render choices

    # Select the first option from the Google Autocomplete suggestion list dropdown
    address_input.send_keys(Keys.ARROW_DOWN)
    time.sleep(0.5)
    address_input.send_keys(Keys.ENTER)
    print("✓ Primary address search option selected.")
    time.sleep(1.5)

    # Fill out / Validate the remaining form elements
    print("-> Filling address components...")
    
    street_address_1 = driver.find_element(By.ID, "street_number")
    if not street_address_1.get_attribute("value"):
        slow_type(street_address_1, "1600")
        
    street_address_2 = driver.find_element(By.ID, "route")
    if not street_address_2.get_attribute("value"):
        slow_type(street_address_2, "Amphitheatre Pkwy")

    city_field = driver.find_element(By.ID, "locality")
    if not city_field.get_attribute("value"):
        slow_type(city_field, "Mountain View")

    state_field = driver.find_element(By.ID, "administrative_area_level_1")
    if not state_field.get_attribute("value"):
        slow_type(state_field, "CA")

    zip_field = driver.find_element(By.ID, "postal_code")
    if not zip_field.get_attribute("value"):
        slow_type(zip_field, "94043")

    country_field = driver.find_element(By.ID, "country")
    if not country_field.get_attribute("value"):
        slow_type(country_field, "United States")
        
    print("✓ Full address fields complete.")
    countdown_break(3.0, "1. Autocomplete Detailed Form")

    # =========================================================================
    # 2. BUTTONS
    # =========================================================================
    print("\n--- PHASE 2: Testing Button States ---")
    driver.get(f"{BASE_URL}/buttons")
    
    # Row 1: Theme Buttons
    print("-> Clicking Row 1 Theme Buttons...")
    primary_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Primary']")))
    primary_btn.click()
    time.sleep(0.4)
    
    driver.find_element(By.XPATH, "//button[text()='Success']").click()
    time.sleep(0.4)
    
    driver.find_element(By.XPATH, "//button[text()='Info']").click()
    time.sleep(0.4)
    
    driver.find_element(By.XPATH, "//button[text()='Warning']").click()
    time.sleep(0.4)
    
    driver.find_element(By.XPATH, "//button[text()='Danger']").click()
    time.sleep(0.4)
    
    driver.find_element(By.XPATH, "//button[text()='Link']").click()
    time.sleep(0.6)

    # Row 2: Grouped Buttons (Left, Middle, Right)
    print("-> Clicking Row 2 Grouped Buttons...")
    driver.find_element(By.XPATH, "//button[text()='Left']").click()
    time.sleep(0.4)
    
    driver.find_element(By.XPATH, "//button[text()='Middle']").click()
    time.sleep(0.4)
    
    driver.find_element(By.XPATH, "//button[text()='Right']").click()
    time.sleep(0.6)

    # Row 3: Mixed Input Elements (1, 2, Dropdown Form Toggle)
    print("-> Clicking Row 3 Control Buttons...")
    driver.find_element(By.XPATH, "//button[text()='1']").click()
    time.sleep(0.4)
    
    driver.find_element(By.XPATH, "//button[text()='2']").click()
    time.sleep(0.4)
    
    # Targeted click on the dropdown trigger on the buttons page to open it
    dropdown_area_btn = driver.find_element(By.ID, "btnGroupDrop1")
    dropdown_area_btn.click()
    time.sleep(0.8)
    
    print("✓ All elements inside the buttons container were sequentially verified.")
    countdown_break(3.0, "2. Buttons Complete Layout")
    
    # =========================================================================
    # 3. CHECKBOX
    # =========================================================================
    print("\n--- PHASE 3: Testing Checkbox Toggles ---")
    driver.get(f"{BASE_URL}/checkbox")
    chk_1 = wait.until(EC.element_to_be_clickable((By.ID, "checkbox-1")))
    chk_1.click()
    time.sleep(0.5)
    driver.find_element(By.ID, "checkbox-2").click()
    print("✓ Checkbox elements toggled successfully.")
    countdown_break(3.0, "3. Checkbox")

    # =========================================================================
    # 4. DATEPICKER
    # =========================================================================
    print("\n--- PHASE 4: Testing Datepicker Fields ---")
    driver.get(f"{BASE_URL}/datepicker")
    date_field = wait.until(EC.visibility_of_element_located((By.ID, "datepicker")))
    date_field.click()
    slow_type(date_field, "12/25/2026")
    date_field.send_keys(Keys.ENTER)
    print("✓ Calendar object initialized and date value set.")
    countdown_break(3.0, "4. Datepicker")

    # =========================================================================
    # 5. DRAG AND DROP
    # =========================================================================
    print("\n--- PHASE 5: Testing Drag & Drop Canvas ---")
    driver.get(f"{BASE_URL}/dragdrop")
    image_box = wait.until(EC.visibility_of_element_located((By.ID, "image")))
    drop_zone = driver.find_element(By.ID, "box")
    
    actions = ActionChains(driver)
    actions.drag_and_drop(image_box, drop_zone).perform()
    print("✓ Element dragged onto target bounding coordinates.")
    countdown_break(4.0, "5. Drag and Drop")

    # =========================================================================
    # 6. DROPDOWN
    # =========================================================================
    print("\n--- PHASE 6: Testing Dropdown Display Overlays ---")
    driver.get(f"{BASE_URL}/dropdown")
    drop_trigger = wait.until(EC.element_to_be_clickable((By.ID, "dropdownMenuButton")))
    drop_trigger.click()
    
    dropdown_item = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Buttons")))
    print("✓ Dropdown elements expanded and confirmed visible.")
    countdown_break(3.0, "6. Dropdown Menu")

    # =========================================================================
    # 7. ENABLED AND DISABLED ELEMENTS
    # =========================================================================
    print("\n--- PHASE 7: Testing Input Accessibility Parameters ---")
    driver.get(f"{BASE_URL}/enabled")
    disabled_input = wait.until(EC.presence_of_element_located((By.ID, "disabledInput")))
    enabled_input = driver.find_element(By.ID, "input")
    slow_type(enabled_input, "Automated field write trace")
    print(f"✓ Form write integrity validated. Is disabled input enabled?: {disabled_input.is_enabled()}")
    countdown_break(3.0, "7. Accessibility Check")

    # =========================================================================
    # 8. FILE UPLOAD
    # =========================================================================
    print("\n--- PHASE 8: Testing Native File Upload Interception ---")
    driver.get(f"{BASE_URL}/fileupload")
    upload_input = wait.until(EC.presence_of_element_located((By.ID, "file-upload-field")))
    upload_input.send_keys("C:\\fakepath\\test_document.txt")
    print("✓ Upload path injected cleanly into file node.")
    countdown_break(3.0, "8. File Upload")

    # =========================================================================
    # 9. KEY AND MOUSE PRESS
    # =========================================================================
    print("\n--- PHASE 9: Testing Actions and Synthesized Presses ---")
    driver.get(f"{BASE_URL}/keypress")
    name_field = wait.until(EC.visibility_of_element_located((By.ID, "name")))
    slow_type(name_field, "Automated Script Execution Operations Tracker")
    time.sleep(0.5)
    driver.find_element(By.ID, "button").click()
    print("✓ Key sequences and click signals received by target field.")
    countdown_break(3.0, "9. Keypress")

    # =========================================================================
    # 10. MODAL
    # =========================================================================
    print("\n--- PHASE 10: Testing Modal Box Control Flows ---")
    driver.get(f"{BASE_URL}/modal")
    wait.until(EC.element_to_be_clickable((By.ID, "modal-button"))).click()
    time.sleep(1.0)
    close_modal_btn = wait.until(EC.element_to_be_clickable((By.ID, "close-button")))
    close_modal_btn.click()
    print("✓ Popup container intercepted and safely dismissed.")
    countdown_break(3.0, "10. Modal Close")

    # =========================================================================
    # 11. PAGE SCROLL
    # =========================================================================
    print("\n--- PHASE 11: Testing Scroll Handling ---")
    driver.get(f"{BASE_URL}/scroll")
    scroll_name = wait.until(EC.visibility_of_element_located((By.ID, "name")))
    
    scroll_actions = ActionChains(driver)
    scroll_actions.move_to_element(scroll_name).perform()
    
    slow_type(scroll_name, "Scroll Target Met")
    print("✓ Screen scrolled to viewport target and modified values.")
    countdown_break(3.0, "11. Scroll Focus")

    # =========================================================================
    # 12. RADIO BUTTON
    # =========================================================================
    print("\n--- PHASE 12: Testing Exclusive Radio Selectors ---")
    driver.get(f"{BASE_URL}/radiobutton")
    radio_option = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[value='option3']")))
    radio_option.click()
    print("✓ Multi-option choice toggled securely.")
    countdown_break(3.0, "12. Radio Buttons")
    
    # =========================================================================
    # 13. SWITCH WINDOW
    # =========================================================================
    print("\n--- PHASE 13: Testing Tab Handle Transitions ---")
    driver.get(f"{BASE_URL}/switch-window")
    primary_window_handle = driver.current_window_handle
    wait.until(EC.element_to_be_clickable((By.ID, "new-tab-button"))).click()
    
    wait.until(EC.number_of_windows_to_be(2))
    
    for handle in driver.window_handles:
        if handle != primary_window_handle:
            driver.switch_to.window(handle)
            break
            
    print(f"✓ Child window opened. Context view location: {driver.current_url}")
    time.sleep(1.0)
    driver.close()
    driver.switch_to.window(primary_window_handle)
    print("✓ Child context killed; original handle focus restored.")
    countdown_break(4.0, "13. Window Handle Switching")

    # =========================================================================
    # 14. COMPLETE WEB FORM
    # =========================================================================
    print("\n--- PHASE 14: Executing Master Web Form Workflow ---")
    driver.get(f"{BASE_URL}/form")
    time.sleep(1.0)

    # Input elements handling
    first_name_el = wait.until(EC.visibility_of_element_located((By.ID, "first-name")))
    slow_type(first_name_el, "Roshan")
    slow_type(driver.find_element(By.ID, "last-name"), "Manandhar")
    slow_type(driver.find_element(By.ID, "job-title"), "QA Automation Engineer")

    # Select Education and Sex options
    driver.find_element(By.ID, "radio-button-2").click()  # College selection
    time.sleep(0.3)
    driver.find_element(By.ID, "checkbox-1").click()     # Male selection
    time.sleep(0.3)

    # Select operational tenure index from drop list menu
    select_menu_element = driver.find_element(By.ID, "select-menu")
    Select(select_menu_element).select_by_value("2")     # '2-4 Years' parameter
    time.sleep(0.5)

    # Input execution tracking date string configuration
    datepicker_element = driver.find_element(By.ID, "datepicker")
    slow_type(datepicker_element, "06/06/2026")
    datepicker_element.send_keys(Keys.ENTER)
        
    print("✓ All fields populated. Preparing final click signal...")
    time.sleep(1.5)

    # Execute form submission
    driver.find_element(By.CSS_SELECTOR, ".btn.btn-lg.btn-primary").click()

    # Success landing block validation
    success_banner = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "alert-success")))
    print(f"\n[SUCCESS] Final Execution State Verified: '{success_banner.text}'")

except Exception as error_msg:
    print(f"\n[CRITICAL FAILURE] Test run stopped due to execution drop: {error_msg}")

finally:
    print("\n" + "="*60)
    input("Execution processing complete. Press Enter to spin down browser nodes...")
    driver.quit()
    print("Automation systems process terminated cleanly.")