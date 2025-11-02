from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time
import random

class TestPostJob(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        
        try:
            # Login as a recruiter first
            self.driver.find_element(By.LINK_TEXT, "Login").click()
            self.wait.until(EC.presence_of_element_located((By.ID, "username")))
            self.driver.find_element(By.ID, "username").send_keys("ayush_26")
            self.driver.find_element(By.ID, "password").send_keys("ayush_26")
            self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
            
            # Wait for dashboard with more robust checking
            self.wait.until(lambda driver: "dashboard.php" in driver.current_url or 
                           len(driver.find_elements(By.LINK_TEXT, "Post New Job")) > 0)
            
            # Verify we're on the dashboard by checking for Post New Job link
            post_job_link = self.driver.find_elements(By.LINK_TEXT, "Post New Job")
            if not post_job_link:
                self.fail("Login failed: Could not find 'Post New Job' link on dashboard")
        except Exception as e:
            self.driver.save_screenshot("login_error.png")
            self.fail(f"Setup failed during login: {str(e)}")
        
    def tearDown(self):
        # Logout
        self.driver.find_element(By.LINK_TEXT, "Logout").click()
        self.wait.until(EC.url_contains("login.php"))
        self.driver.quit()
        
    def test_post_job_successful(self):
        # Generate random job title to make it unique
        random_num = random.randint(1000, 9999)
        test_job_title = f"Software Engineer {random_num}"
        test_description = "We are looking for a skilled software engineer to join our team."
        test_requirements = "- 3+ years of experience\n- Strong knowledge of Python\n- Bachelor's degree in Computer Science"
        test_location = "New York, NY"
        test_salary = "$80,000 - $120,000"
        
        # Navigate to post job page
        self.driver.find_element(By.LINK_TEXT, "Post New Job").click()
        
        # Wait for post job form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "title")))
        
        # Fill in job posting form
        self.driver.find_element(By.ID, "title").send_keys(test_job_title)
        self.driver.find_element(By.ID, "description").send_keys(test_description)
        self.driver.find_element(By.ID, "requirements").send_keys(test_requirements)
        self.driver.find_element(By.ID, "location").send_keys(test_location)
        self.driver.find_element(By.ID, "salary").send_keys(test_salary)
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Wait for redirect to dashboard after successful job posting
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify successful job posting by checking if the job appears in the Posted Jobs section
        posted_jobs = self.driver.find_elements(By.CSS_SELECTOR, ".job-listing h5")
        job_posted = False
        for job in posted_jobs:
            if test_job_title in job.text:
                job_posted = True
                break
        self.assertTrue(job_posted)
    
    def test_post_job_validation(self):
        try:
            # Navigate to post job page
            self.driver.find_element(By.LINK_TEXT, "Post New Job").click()
            
            # Wait for post job form to load
            self.wait.until(EC.presence_of_element_located((By.ID, "title")))
            
            # Submit empty form
            self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
            
            # Wait for validation messages
            time.sleep(1)
            
            # Check for validation errors - handle both server-side and HTML5 validation
            error_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-danger p")
            
            if len(error_messages) > 0:
                # Server-side validation found
                print("Job posting validation: Server-side validation messages found")
                
                # Verify specific required field errors
                error_texts = [error.text for error in error_messages]
                missing_fields = []
                
                if not any("title" in text.lower() for text in error_texts):
                    missing_fields.append("title")
                if not any("description" in text.lower() for text in error_texts):
                    missing_fields.append("description")
                if not any("location" in text.lower() for text in error_texts):
                    missing_fields.append("location")
                
                if missing_fields:
                    self.fail(f"Missing validation errors for fields: {', '.join(missing_fields)}")
            else:
                # Check for HTML5 validation (required attribute)
                title_field = self.driver.find_element(By.ID, "title")
                description_field = self.driver.find_element(By.ID, "description")
                location_field = self.driver.find_element(By.ID, "location")
                
                # Verify we're still on the post job page with form visible
                self.assertTrue("post_job.php" in self.driver.current_url, 
                               "Not on post job page after empty form submission")
                
                # Check if fields have the 'required' attribute for HTML5 validation
                required_attrs = [
                    title_field.get_attribute("required"),
                    description_field.get_attribute("required"),
                    location_field.get_attribute("required")
                ]
                
                self.assertTrue(any(required_attrs), 
                               "No HTML5 validation (required attribute) found on form fields")
                print("Job posting validation: HTML5 validation (required attribute) is working")
        except Exception as e:
            self.fail(f"Job posting validation test failed: {str(e)}")
    
    def test_post_job_cancel(self):
        # Navigate to post job page
        self.driver.find_element(By.LINK_TEXT, "Post New Job").click()
        
        # Wait for post job form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "title")))
        
        # Fill in some data
        self.driver.find_element(By.ID, "title").send_keys("Test Job")
        
        # Click cancel button
        self.driver.find_element(By.LINK_TEXT, "Cancel").click()
        
        # Verify we're back on the dashboard
        self.wait.until(EC.url_contains("dashboard.php"))
        self.assertTrue("dashboard.php" in self.driver.current_url)

if __name__ == "__main__":
    unittest.main()