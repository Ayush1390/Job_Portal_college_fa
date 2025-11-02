import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import unittest
import time
import random

class TestRegistration(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        
    def tearDown(self):
        self.driver.quit()
        
    def test_registration_jobseeker(self):
        # Generate random username to avoid duplicates
        random_num = random.randint(1000, 9999)
        test_username = f"testuser{random_num}"
        test_email = f"testuser{random_num}@example.com"
        test_password = "Password123!"
        
        # Navigate to registration page
        self.driver.find_element(By.LINK_TEXT, "Register").click()
        
        # Wait for registration form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        
        # Fill in registration form
        self.driver.find_element(By.ID, "username").send_keys(test_username)
        self.driver.find_element(By.ID, "email").send_keys(test_email)
        self.driver.find_element(By.ID, "password").send_keys(test_password)
        self.driver.find_element(By.ID, "confirm_password").send_keys(test_password)
        
        # Select 'jobseeker' role
        role_select = Select(self.driver.find_element(By.ID, "role"))
        role_select.select_by_value("jobseeker")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Wait for redirect to dashboard after successful registration
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify successful registration by checking if we're on the dashboard
        self.assertTrue("dashboard.php" in self.driver.current_url)
        
        # Verify welcome message contains username
        welcome_message = self.driver.find_element(By.TAG_NAME, "h2").text
        self.assertTrue(test_username in welcome_message)
    
    def test_registration_recruiter(self):
        # Generate random username to avoid duplicates
        random_num = random.randint(1000, 9999)
        test_username = f"recruiter{random_num}"
        test_email = f"recruiter{random_num}@example.com"
        test_password = "Password123!"
        
        # Navigate to registration page
        self.driver.find_element(By.LINK_TEXT, "Register").click()
        
        # Wait for registration form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        
        # Fill in registration form
        self.driver.find_element(By.ID, "username").send_keys(test_username)
        self.driver.find_element(By.ID, "email").send_keys(test_email)
        self.driver.find_element(By.ID, "password").send_keys(test_password)
        self.driver.find_element(By.ID, "confirm_password").send_keys(test_password)
        
        # Select 'recruiter' role
        role_select = Select(self.driver.find_element(By.ID, "role"))
        role_select.select_by_value("recruiter")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Wait for redirect to dashboard after successful registration
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify successful registration by checking if we're on the dashboard
        self.assertTrue("dashboard.php" in self.driver.current_url)
        
        # Verify welcome message contains username
        welcome_message = self.driver.find_element(By.TAG_NAME, "h2").text
        self.assertTrue(test_username in welcome_message)
        
        # Verify recruiter-specific element (Post New Job button)
        post_job_btn = self.driver.find_element(By.LINK_TEXT, "Post New Job")
        self.assertTrue(post_job_btn.is_displayed())
    
    def test_registration_validation(self):
        """Test validation when submitting an empty registration form"""
        # Navigate to registration page
        self.driver.find_element(By.LINK_TEXT, "Register").click()
        
        # Wait for registration form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        
        # Test empty form submission
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Check for validation errors - handle both server-side and HTML5 validation
        try:
            # First check for server-side validation messages
            time.sleep(1)  # Give time for server response
            error_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-danger p")
            
            if len(error_messages) > 0:
                # Server-side validation found
                print("Empty form validation: Server-side validation messages found")
                self.assertTrue(True)
            else:
                # Check for HTML5 validation (required attribute)
                username_field = self.driver.find_element(By.ID, "username")
                email_field = self.driver.find_element(By.ID, "email")
                password_field = self.driver.find_element(By.ID, "password")
                
                # Verify we're still on the registration page with form visible
                self.assertTrue("register.php" in self.driver.current_url, 
                               "Not on registration page after empty form submission")
                self.assertTrue(username_field.is_displayed(), 
                               "Username field not visible after empty form submission")
                
                # Check if fields have the 'required' attribute for HTML5 validation
                required_attrs = [
                    username_field.get_attribute("required"),
                    email_field.get_attribute("required"),
                    password_field.get_attribute("required")
                ]
                
                self.assertTrue(any(required_attrs), 
                               "No HTML5 validation (required attribute) found on form fields")
                print("Empty form validation: HTML5 validation (required attribute) is working")
        except Exception as e:
            self.fail(f"Empty form validation test failed: {str(e)}")
    
    def test_password_mismatch(self):
        """Test validation when passwords don't match"""
        try:
            # Navigate to registration page
            self.driver.find_element(By.LINK_TEXT, "Register").click()
            
            # Wait for registration form to load
            self.wait.until(EC.presence_of_element_located((By.ID, "username")))
            
            # Fill form with mismatched passwords
            self.driver.find_element(By.ID, "username").send_keys("testuser")
            self.driver.find_element(By.ID, "email").send_keys("testuser@example.com")
            self.driver.find_element(By.ID, "password").send_keys("Password123!")
            self.driver.find_element(By.ID, "confirm_password").send_keys("DifferentPassword123!")
            
            # Select 'jobseeker' role
            role_select = Select(self.driver.find_element(By.ID, "role"))
            role_select.select_by_value("jobseeker")
            
            # Submit the form
            self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
            
            # Wait for error message
            time.sleep(1)
            
            # Check for password mismatch error
            error_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-danger p")
            
            if len(error_messages) == 0:
                self.fail("No validation errors displayed for password mismatch")
                
            password_mismatch = False
            for error in error_messages:
                if "password" in error.text.lower() and "match" in error.text.lower():
                    password_mismatch = True
                    print(f"Password mismatch validation: Found error message '{error.text}'")
                    break
                    
            self.assertTrue(password_mismatch, "Password mismatch error not displayed")
        except Exception as e:
            self.fail(f"Password mismatch test failed: {str(e)}")

if __name__ == "__main__":
    unittest.main()