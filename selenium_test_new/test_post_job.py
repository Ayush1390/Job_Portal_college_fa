import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class TestPostJob(unittest.TestCase):
    
    def scroll_to_element(self, element):
        """Scroll element into view using JavaScript to avoid ElementClickInterceptedException"""
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.5)  # Small pause to let the page settle after scrolling
    
    def setUp(self):
        print("\n----- Setting up browser for Job Posting Test -----")
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        
        # Login as recruiter
        print("Logging in as recruiter")
        login_link = self.driver.find_element(By.LINK_TEXT, "Login")
        self.scroll_to_element(login_link)
        login_link.click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("ayush_26")
        self.driver.find_element(By.ID, "password").send_keys("ayush_26")
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        self.scroll_to_element(submit_button)
        submit_button.click()
        
        # Wait for dashboard to load
        try:
            self.wait.until(EC.url_contains("dashboard.php"))
            print("Successfully logged in as recruiter")
            
            # Verify we're on recruiter dashboard
            post_job_link = self.wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Post New Job")))
            self.assertTrue(post_job_link.is_displayed(), "Post New Job link not found - not on recruiter dashboard")
            print("Verified recruiter dashboard with Post New Job link")
            
        except Exception as e:
            print(f"Setup failed during login: {str(e)}")
            self.driver.save_screenshot("setup_failure.png")
            self.fail(f"Setup failed: {str(e)}")
        
    def tearDown(self):
        print("----- Closing browser after Job Posting Test -----")
        # Logout if we're logged in
        try:
            if "dashboard" in self.driver.current_url:
                self.driver.find_element(By.LINK_TEXT, "Logout").click()
                print("Logged out successfully")
        except:
            pass
        self.driver.quit()
        
    def test_post_job_empty_fields(self):
        """Test job posting with empty fields"""
        print("\n----- Testing Job Posting with Empty Fields -----")
        
        # Navigate to post job page
        post_job_link = self.driver.find_element(By.LINK_TEXT, "Post New Job")
        self.scroll_to_element(post_job_link)
        post_job_link.click()
        print("Navigated to Post New Job page")
        
        # Wait for form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "title")))
        print("Job posting form loaded")
        
        # Submit empty form
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        self.scroll_to_element(submit_button)
        submit_button.click()
        print("Submitted empty job posting form")
        
        # Check for validation errors - handle both server-side and HTML5 validation
        time.sleep(1)  # Give time for server response
        
        try:
            # First check for server-side validation messages
            error_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-danger")
            
            if len(error_messages) > 0:
                # Server-side validation found
                print("Server-side validation detected:")
                for error in error_messages:
                    print(f"  - Error message: {error.text}")
                self.assertTrue(True)
            else:
                # Check for HTML5 validation (required attribute)
                print("Checking for HTML5 validation...")
                
                # Verify we're still on the post job page
                self.assertTrue("post-job.php" in self.driver.current_url, 
                               "Not on post job page after empty form submission")
                print("Still on post job page after submission - good")
                
                # Check if fields have the 'required' attribute for HTML5 validation
                form_fields = [
                    self.driver.find_element(By.ID, "title"),
                    self.driver.find_element(By.ID, "description"),
                    self.driver.find_element(By.ID, "location")
                ]
                
                required_attrs = [field.get_attribute("required") for field in form_fields]
                
                if any(required_attrs):
                    print("HTML5 validation (required attribute) is working")
                    self.assertTrue(True)
                else:
                    print("No validation found for empty fields!")
                    self.fail("No validation found for empty job posting form")
        except Exception as e:
            print(f"Error during empty fields validation: {str(e)}")
            self.fail(f"Empty fields validation test failed: {str(e)}")
    
    def test_post_job_missing_required_field(self):
        """Test job posting with some required fields missing"""
        print("\n----- Testing Job Posting with Missing Required Fields -----")
        
        # Navigate to post job page
        post_job_link = self.driver.find_element(By.LINK_TEXT, "Post New Job")
        self.scroll_to_element(post_job_link)
        post_job_link.click()
        print("Navigated to Post New Job page")
        
        # Wait for form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "title")))
        print("Job posting form loaded")
        
        # Fill in only some required fields
        self.driver.find_element(By.ID, "title").send_keys("Test Engineer")
        print("Entered job title: Test Engineer")
        
        # Leave description empty (required field)
        
        # Fill in optional fields
        self.driver.find_element(By.ID, "requirements").send_keys("Bachelor's degree, 2+ years experience")
        print("Entered job requirements")
        
        self.driver.find_element(By.ID, "salary").send_keys("$50,000 - $70,000")
        print("Entered salary range")
        
        # Submit the form
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        self.scroll_to_element(submit_button)
        submit_button.click()
        print("Submitted form with missing required fields")
        
        # Wait for error message
        time.sleep(1)
        
        # Check for validation errors
        try:
            # First check for server-side validation messages
            error_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-danger")
            
            if len(error_messages) > 0:
                # Server-side validation found
                print("Server-side validation detected:")
                for error in error_messages:
                    print(f"  - Error message: {error.text}")
                self.assertTrue("description" in error_messages[0].text.lower(), 
                              "Error message should mention missing description field")
                print("Missing required field properly detected")
            else:
                # Check for HTML5 validation
                print("Checking for HTML5 validation...")
                
                # Verify we're still on the post job page
                self.assertTrue("post-job.php" in self.driver.current_url, 
                               "Not on post job page after form submission with missing fields")
                print("Still on post job page after submission - good")
                
                # Description field should be highlighted for HTML5 validation
                description_field = self.driver.find_element(By.ID, "description")
                self.assertTrue(description_field.get_attribute("required"), 
                              "Description field should have required attribute")
                print("HTML5 validation working for missing required field")
        except Exception as e:
            print(f"Error during missing field validation: {str(e)}")
            self.fail(f"Missing field validation test failed: {str(e)}")
    
    def test_post_job_successful(self):
        """Test successful job posting"""
        print("\n----- Testing Successful Job Posting -----")
        
        # Navigate to post job page
        post_job_link = self.driver.find_element(By.LINK_TEXT, "Post New Job")
        self.scroll_to_element(post_job_link)
        post_job_link.click()
        print("Navigated to Post New Job page")
        
        # Wait for form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "title")))
        print("Job posting form loaded")
        
        # Fill in form with valid data
        job_title = f"Automation Test Engineer {int(time.time())}"  # Add timestamp for uniqueness
        
        self.driver.find_element(By.ID, "title").send_keys(job_title)
        print(f"Entered job title: {job_title}")
        
        self.driver.find_element(By.ID, "description").send_keys("This is an automated test job posting. Please ignore.")
        print("Entered job description")
        
        self.driver.find_element(By.ID, "requirements").send_keys("Bachelor's degree, 2+ years experience in test automation")
        print("Entered job requirements")
        
        self.driver.find_element(By.ID, "location").send_keys("Remote")
        print("Entered job location: Remote")
        
        self.driver.find_element(By.ID, "salary").send_keys("$50,000 - $80,000")
        print("Entered salary range: $50,000 - $80,000")
        
        # Submit the form
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        self.scroll_to_element(submit_button)
        submit_button.click()
        print("Submitted form with valid job details")
        
        # Wait for success message or redirect
        try:
            # Check if redirected to dashboard
            self.wait.until(EC.url_contains("dashboard.php"))
            print("Successfully redirected to dashboard after job posting")
            
            # Look for success message
            success_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-success")
            
            if len(success_messages) > 0:
                print(f"Success message: {success_messages[0].text}")
            
            # Verify job appears in the list
            page_source = self.driver.page_source
            self.assertTrue(job_title in page_source, 
                          f"Posted job '{job_title}' not found in dashboard")
            print(f"Job '{job_title}' successfully posted and visible in dashboard")
            
        except Exception as e:
            print(f"Job posting verification failed: {str(e)}")
            self.fail(f"Job posting test failed: {str(e)}")

if __name__ == "__main__":
    unittest.main()