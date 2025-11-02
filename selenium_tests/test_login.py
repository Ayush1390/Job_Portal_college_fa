from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time

class TestLogin(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        
    def tearDown(self):
        self.driver.quit()
        
    def test_login_jobseeker(self):
        # Use a pre-registered jobseeker account
        test_username = "ayush77"
        test_password = "ayush77"
        
        # Navigate to login page
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        
        # Wait for login form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        
        # Fill in login form
        self.driver.find_element(By.ID, "username").send_keys(test_username)
        self.driver.find_element(By.ID, "password").send_keys(test_password)
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Wait for redirect to dashboard after successful login
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify successful login by checking if we're on the dashboard
        self.assertTrue("dashboard.php" in self.driver.current_url)
        
        # Verify welcome message contains username
        welcome_message = self.driver.find_element(By.TAG_NAME, "h2").text
        self.assertTrue(test_username in welcome_message)
        
        # Verify jobseeker-specific elements (Available Jobs section)
        available_jobs = self.driver.find_element(By.XPATH, "//h4[text()='Available Jobs']")
        self.assertTrue(available_jobs.is_displayed())
    
    def test_login_recruiter(self):
        # Use a pre-registered recruiter account
        test_username = "ayush_26"
        test_password = "ayush_26"
        
        # Navigate to login page
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        
        # Wait for login form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        
        # Fill in login form
        self.driver.find_element(By.ID, "username").send_keys(test_username)
        self.driver.find_element(By.ID, "password").send_keys(test_password)
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Wait for redirect to dashboard after successful login
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify successful login by checking if we're on the dashboard
        self.assertTrue("dashboard.php" in self.driver.current_url)
        
        # Verify welcome message contains username
        welcome_message = self.driver.find_element(By.TAG_NAME, "h2").text
        self.assertTrue(test_username in welcome_message)
        
        # Verify recruiter-specific element (Post New Job button)
        post_job_btn = self.driver.find_element(By.LINK_TEXT, "Post New Job")
        self.assertTrue(post_job_btn.is_displayed())
    
    def test_login_invalid_credentials(self):
        # Navigate to login page
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        
        # Wait for login form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        
        # Fill in login form with invalid credentials
        self.driver.find_element(By.ID, "username").send_keys("nonexistentuser")
        self.driver.find_element(By.ID, "password").send_keys("wrongpassword")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Check for error message
        error_message = self.driver.find_element(By.CSS_SELECTOR, ".alert-danger")
        self.assertTrue(error_message.is_displayed())
        self.assertTrue("Invalid username or password" in error_message.text)
        
        # Verify we're still on the login page
        self.assertTrue("login.php" in self.driver.current_url)
    
    def test_login_empty_fields(self):
        # Navigate to login page
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        
        # Wait for login form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        
        # Submit empty form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Wait for a moment to allow client-side validation to occur
        time.sleep(1)
        
        # Check for validation error - try both server-side and client-side validation
        try:
            # First try to find server-side validation message
            error_message = self.driver.find_element(By.CSS_SELECTOR, ".alert-danger")
            self.assertTrue(error_message.is_displayed())
            self.assertTrue("Both username and password are required" in error_message.text)
        except:
            # If server-side validation not found, check for HTML5 validation
            # Check if we're still on the login page
            self.assertTrue("login.php" in self.driver.current_url)
            
            # Verify the form is still present
            form = self.driver.find_element(By.TAG_NAME, "form")
            self.assertTrue(form.is_displayed())
            
            # Check if username field is required
            username_field = self.driver.find_element(By.ID, "username")
            self.assertEqual(username_field.get_attribute("required"), "true")
            
            # Check if password field is required
            password_field = self.driver.find_element(By.ID, "password")
            self.assertEqual(password_field.get_attribute("required"), "true")

if __name__ == "__main__":
    unittest.main()