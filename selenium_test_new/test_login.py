import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestLogin(unittest.TestCase):
    
    def setUp(self):
        print("\n----- Setting up browser for Login Test -----")
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        print("Browser launched and navigated to job portal homepage")
        
    def tearDown(self):
        print("----- Closing browser after Login Test -----")
        self.driver.quit()
        
    def test_login_empty_fields(self):
        """Test login with empty fields"""
        print("\n----- Testing Login with Empty Fields -----")
        
        # Navigate to login page
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        print("Navigated to login page")
        
        # Wait for login form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        print("Login form loaded")
        
        # Submit empty form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        print("Submitted empty login form")
        
        # Check for validation errors - handle both server-side and HTML5 validation
        time.sleep(1)  # Give time for server response
        
        try:
            # First check for server-side validation messages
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
                password_field = self.driver.find_element(By.ID, "password")
                
                # Verify we're still on the login page with form visible
                self.assertTrue("login.php" in self.driver.current_url, 
                               "Not on login page after empty form submission")
                print("Still on login page after submission - good")
                
                # Check if fields have the 'required' attribute for HTML5 validation
                required_attrs = [
                    username_field.get_attribute("required"),
                    password_field.get_attribute("required")
                ]
                
                if any(required_attrs):
                    print("HTML5 validation (required attribute) is working")
                    self.assertTrue(True)
                else:
                    print("No validation found for empty fields!")
                    self.fail("No validation found for empty login form")
        except Exception as e:
            print(f"Error during empty fields validation: {str(e)}")
            self.fail(f"Empty fields validation test failed: {str(e)}")
    
    def test_login_invalid_credentials(self):
        """Test login with invalid credentials"""
        print("\n----- Testing Login with Invalid Credentials -----")
        
        # Navigate to login page
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        print("Navigated to login page")
        
        # Wait for login form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        print("Login form loaded")
        
        # Fill in login form with invalid credentials
        self.driver.find_element(By.ID, "username").send_keys("invalid_user")
        print("Entered username: invalid_user")
        
        self.driver.find_element(By.ID, "password").send_keys("invalid_password")
        print("Entered password: invalid_password")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        print("Submitted form with invalid credentials")
        
        # Wait for error message
        time.sleep(1)
        
        # Check for invalid credentials error
        error_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-danger")
        
        if len(error_messages) == 0:
            print("No error message displayed for invalid credentials!")
            self.fail("No error message displayed for invalid credentials")
        
        # Verify error message content
        error_text = error_messages[0].text
        print(f"Error message received: {error_text}")
        
        self.assertTrue("invalid" in error_text.lower() or 
                       "incorrect" in error_text.lower() or 
                       "wrong" in error_text.lower() or
                       "failed" in error_text.lower(),
                       "Appropriate error message not displayed for invalid credentials")
        
        print("Invalid credentials properly rejected")
    
    def test_login_jobseeker(self):
        """Test successful jobseeker login"""
        print("\n----- Testing Successful Jobseeker Login -----")
        
        # Navigate to login page
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        print("Navigated to login page")
        
        # Wait for login form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        print("Login form loaded")
        
        # Fill in login form with valid jobseeker credentials
        self.driver.find_element(By.ID, "username").send_keys("ayush77")
        print("Entered jobseeker username: ayush77")
        
        self.driver.find_element(By.ID, "password").send_keys("ayush77")
        print("Entered jobseeker password: ayush77")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        print("Submitted form with jobseeker credentials")
        
        # Wait for redirect to dashboard after successful login
        try:
            self.wait.until(EC.url_contains("dashboard.php"))
            print("Successfully redirected to dashboard after login")
            
            # Verify jobseeker dashboard elements
            welcome_message = self.driver.find_element(By.CSS_SELECTOR, "h2").text
            print(f"Dashboard welcome message: {welcome_message}")
            
            # Check for jobseeker-specific elements (like "Apply" buttons)
            apply_buttons = self.driver.find_elements(By.LINK_TEXT, "Apply")
            
            self.assertTrue("dashboard" in self.driver.current_url.lower())
            print("Jobseeker login successful!")
            
            # Logout for clean state
            self.driver.find_element(By.LINK_TEXT, "Logout").click()
            print("Logged out successfully")
            
        except Exception as e:
            print(f"Jobseeker login failed: {str(e)}")
            self.fail(f"Jobseeker login failed: {str(e)}")
    
    def test_login_recruiter(self):
        """Test successful recruiter login"""
        print("\n----- Testing Successful Recruiter Login -----")
        
        # Navigate to login page
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        print("Navigated to login page")
        
        # Wait for login form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        print("Login form loaded")
        
        # Fill in login form with valid recruiter credentials
        self.driver.find_element(By.ID, "username").send_keys("ayush_26")
        print("Entered recruiter username: ayush_26")
        
        self.driver.find_element(By.ID, "password").send_keys("ayush_26")
        print("Entered recruiter password: ayush_26")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        print("Submitted form with recruiter credentials")
        
        # Wait for redirect to dashboard after successful login
        try:
            self.wait.until(EC.url_contains("dashboard.php"))
            print("Successfully redirected to dashboard after login")
            
            # Verify recruiter dashboard elements
            welcome_message = self.driver.find_element(By.CSS_SELECTOR, "h2").text
            print(f"Dashboard welcome message: {welcome_message}")
            
            # Check for recruiter-specific elements (like "Post New Job" button)
            post_job_btn = self.driver.find_element(By.LINK_TEXT, "Post New Job")
            print("Found 'Post New Job' button - confirming recruiter dashboard")
            
            self.assertTrue("dashboard" in self.driver.current_url.lower())
            self.assertTrue(post_job_btn.is_displayed())
            print("Recruiter login successful!")
            
            # Logout for clean state
            self.driver.find_element(By.LINK_TEXT, "Logout").click()
            print("Logged out successfully")
            
        except Exception as e:
            print(f"Recruiter login failed: {str(e)}")
            self.fail(f"Recruiter login failed: {str(e)}")

if __name__ == "__main__":
    unittest.main()