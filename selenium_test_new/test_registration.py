import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import random

class TestRegistration(unittest.TestCase):
    
    def setUp(self):
        print("\n----- Setting up browser for Registration Test -----")
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        print("Browser launched and navigated to job portal homepage")
        
    def tearDown(self):
        print("----- Closing browser after Registration Test -----")
        self.driver.quit()
        
    def test_registration_empty_fields(self):
        """Test registration with empty fields"""
        print("\n----- Testing Registration with Empty Fields -----")
        
        # Navigate to registration page
        self.driver.find_element(By.LINK_TEXT, "Register").click()
        print("Navigated to registration page")
        
        # Wait for registration form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        print("Registration form loaded")
        
        # Submit empty form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        print("Submitted empty registration form")
        
        # Check for validation errors - handle both server-side and HTML5 validation
        time.sleep(1)  # Give time for server response
        
        # Check for server-side validation messages
        error_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-danger p")
        
        if len(error_messages) > 0:
            # Server-side validation found
            print("Server-side validation detected:")
            for error in error_messages:
                print(f"  - Error message: {error.text}")
            self.assertTrue(True)
        else:
            # Check for HTML5 validation (required attribute)
            print("Checking for HTML5 validation...")
            username_field = self.driver.find_element(By.ID, "username")
            email_field = self.driver.find_element(By.ID, "email")
            password_field = self.driver.find_element(By.ID, "password")
            
            # Verify we're still on the registration page with form visible
            self.assertTrue("register.php" in self.driver.current_url, 
                           "Not on registration page after empty form submission")
            print("Still on registration page after submission - good")
            
            # Check if fields have the 'required' attribute for HTML5 validation
            required_attrs = [
                username_field.get_attribute("required"),
                email_field.get_attribute("required"),
                password_field.get_attribute("required")
            ]
            
            if any(required_attrs):
                print("HTML5 validation (required attribute) is working")
                self.assertTrue(True)
            else:
                print("No validation found for empty fields!")
                self.fail("No validation found for empty registration form")
    
    def test_registration_password_mismatch(self):
        """Test registration with mismatched passwords"""
        print("\n----- Testing Registration with Password Mismatch -----")
        
        # Navigate to registration page
        self.driver.find_element(By.LINK_TEXT, "Register").click()
        print("Navigated to registration page")
        
        # Wait for registration form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        print("Registration form loaded")
        
        # Generate random username to avoid conflicts
        random_num = random.randint(1000, 9999)
        test_username = f"testuser{random_num}"
        
        # Fill form with mismatched passwords
        self.driver.find_element(By.ID, "username").send_keys(test_username)
        print(f"Entered username: {test_username}")
        
        self.driver.find_element(By.ID, "email").send_keys(f"{test_username}@example.com")
        print(f"Entered email: {test_username}@example.com")
        
        self.driver.find_element(By.ID, "password").send_keys("Password123!")
        print("Entered password: Password123!")
        
        self.driver.find_element(By.ID, "confirm_password").send_keys("DifferentPassword123!")
        print("Entered different confirm password: DifferentPassword123!")
        
        # Select 'jobseeker' role
        role_select = Select(self.driver.find_element(By.ID, "role"))
        role_select.select_by_value("jobseeker")
        print("Selected role: jobseeker")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        print("Submitted form with mismatched passwords")
        
        # Wait for error message
        time.sleep(1)
        
        # Check for password mismatch error
        error_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-danger p")
        
        if len(error_messages) == 0:
            print("No validation errors displayed for password mismatch!")
            self.fail("No validation errors displayed for password mismatch")
            
        password_mismatch = False
        for error in error_messages:
            if "password" in error.text.lower() and "match" in error.text.lower():
                password_mismatch = True
                print(f"Password mismatch validation detected: '{error.text}'")
                break
                
        self.assertTrue(password_mismatch, "Password mismatch error not displayed")
    
    def test_registration_jobseeker(self):
        """Test successful jobseeker registration"""
        print("\n----- Testing Successful Jobseeker Registration -----")
        
        # Navigate to registration page
        self.driver.find_element(By.LINK_TEXT, "Register").click()
        print("Navigated to registration page")
        
        # Wait for registration form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        print("Registration form loaded")
        
        # Generate random username to avoid conflicts
        random_num = random.randint(1000, 9999)
        test_username = f"testuser{random_num}"
        
        # Fill in registration form
        self.driver.find_element(By.ID, "username").send_keys(test_username)
        print(f"Entered username: {test_username}")
        
        self.driver.find_element(By.ID, "email").send_keys(f"{test_username}@example.com")
        print(f"Entered email: {test_username}@example.com")
        
        self.driver.find_element(By.ID, "password").send_keys("Password123!")
        print("Entered password: Password123!")
        
        self.driver.find_element(By.ID, "confirm_password").send_keys("Password123!")
        print("Entered matching confirm password: Password123!")
        
        # Select 'jobseeker' role
        role_select = Select(self.driver.find_element(By.ID, "role"))
        role_select.select_by_value("jobseeker")
        print("Selected role: jobseeker")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        print("Submitted registration form")
        
        # Wait for redirect to dashboard after successful registration
        try:
            self.wait.until(EC.url_contains("dashboard.php"))
            print("Successfully redirected to dashboard after registration")
            
            # Verify jobseeker dashboard elements
            welcome_message = self.driver.find_element(By.CSS_SELECTOR, "h2").text
            print(f"Dashboard welcome message: {welcome_message}")
            
            self.assertTrue("dashboard" in self.driver.current_url.lower())
            self.assertTrue("welcome" in welcome_message.lower() or "dashboard" in welcome_message.lower())
            print("Jobseeker registration successful!")
        except Exception as e:
            print(f"Registration failed or dashboard not loaded: {str(e)}")
            self.fail(f"Jobseeker registration failed: {str(e)}")

if __name__ == "__main__":
    unittest.main()