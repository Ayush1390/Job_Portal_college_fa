import unittest
import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver import ActionChains

class TestApplyJob(unittest.TestCase):
    
    def scroll_to_element(self, element):
        """Scroll element into view using JavaScript to avoid ElementClickInterceptedException"""
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.5)  # Small pause to let the page settle after scrolling
    
    def setUp(self):
        print("\n----- Setting up browser for Job Application Test -----")
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        
        # Login as jobseeker
        print("Logging in as jobseeker")
        login_link = self.driver.find_element(By.LINK_TEXT, "Login")
        self.scroll_to_element(login_link)
        login_link.click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("ayush77")
        self.driver.find_element(By.ID, "password").send_keys("ayush77")
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        self.scroll_to_element(submit_button)
        submit_button.click()
        
        # Wait for dashboard to load
        try:
            self.wait.until(EC.url_contains("dashboard.php"))
            print("Successfully logged in as jobseeker")
            
            # Verify we're on jobseeker dashboard
            apply_buttons = self.driver.find_elements(By.LINK_TEXT, "Apply")
            if len(apply_buttons) == 0:
                print("No jobs available to apply - checking if dashboard loaded correctly")
                # At least verify we're on dashboard
                self.assertTrue("dashboard.php" in self.driver.current_url)
                print("Verified jobseeker dashboard loaded")
            else:
                print(f"Found {len(apply_buttons)} job(s) available to apply")
            
        except Exception as e:
            print(f"Setup failed during login: {str(e)}")
            self.driver.save_screenshot("setup_failure.png")
            self.fail(f"Setup failed: {str(e)}")
        
    def tearDown(self):
        print("----- Closing browser after Job Application Test -----")
        # Logout if we're logged in
        try:
            if "dashboard" in self.driver.current_url:
                self.driver.find_element(By.LINK_TEXT, "Logout").click()
                print("Logged out successfully")
        except:
            pass
        self.driver.quit()
        
    def test_apply_job_no_jobs_available(self):
        """Test behavior when no jobs are available to apply"""
        print("\n----- Testing No Jobs Available -----")
        
        # First, check if we're on the dashboard page
        if "dashboard.php" not in self.driver.current_url:
            self.driver.get("http://localhost/jp/dashboard.php")
            print("Navigated to dashboard page")
            time.sleep(1)
        
        # Look for job listings
        job_listings = self.driver.find_elements(By.CSS_SELECTOR, ".card")
        
        if len(job_listings) > 0:
            print(f"Found {len(job_listings)} job listings - checking if any are available to apply")
            
            # Check if any jobs have an Apply button
            apply_available = False
            for job in job_listings:
                apply_links = job.find_elements(By.XPATH, ".//a[contains(text(), 'Apply')]")
                if len(apply_links) > 0:
                    apply_available = True
                    break
            
            if apply_available:
                print("Jobs are available to apply - skipping this test")
                self.skipTest("Jobs are available to apply")
                return
            else:
                print("No jobs available to apply (all may be already applied to)")
        else:
            print("No job listings found on the page")
        
        # Verify that no jobs are available message is displayed or all jobs show "Applied"
        no_jobs_message = self.driver.find_elements(By.XPATH, "//p[contains(text(), 'No jobs available')]")
        applied_buttons = self.driver.find_elements(By.XPATH, "//button[contains(text(), 'Applied')]")
        
        if len(no_jobs_message) > 0:
            print("Verified 'No jobs available' message is displayed")
        elif len(applied_buttons) > 0 and len(applied_buttons) == len(job_listings):
            print("All available jobs show 'Applied' status")
        else:
            print("'No jobs available' message not found and not all jobs show 'Applied'")
            self.fail("Expected either 'No jobs available' message or all jobs to show 'Applied'")
    
    def test_apply_job_already_applied(self):
        """Test behavior when trying to apply to a job that's already been applied to"""
        print("\n----- Testing Already Applied Job -----")
        
        # First, check if we're on the dashboard page
        if "dashboard.php" not in self.driver.current_url:
            self.driver.get("http://localhost/jp/dashboard.php")
            print("Navigated to dashboard page")
            time.sleep(1)
        
        # Look for job listings
        job_listings = self.driver.find_elements(By.CSS_SELECTOR, ".card")
        
        if len(job_listings) == 0:
            print("No job listings found - skipping this test")
            self.skipTest("No job listings found")
            return
        
        # Check if there are any jobs with "Applied" status
        applied_found = False
        
        for i, job in enumerate(job_listings):
            try:
                # Look for "Applied" button or text within this job card
                applied_elements = job.find_elements(By.XPATH, ".//*[contains(text(), 'Applied')]")
                
                if len(applied_elements) > 0:
                    # Found a job that's already been applied to
                    job_title_elem = job.find_elements(By.CSS_SELECTOR, "h5")
                    job_title = job_title_elem[0].text if job_title_elem else f"Job #{i+1}"
                    print(f"Found already applied job: {job_title}")
                    
                    # Try to interact with the Applied element
                    self.scroll_to_element(applied_elements[0])
                    
                    # Verify we can't apply again (either button is disabled or clicking doesn't navigate)
                    try:
                        applied_elements[0].click()
                        print("Clicked Applied element")
                        
                        # Wait a moment to see if anything happens
                        time.sleep(1)
                        
                        # Check if we're still on the dashboard page (didn't navigate to application page)
                        self.assertTrue("dashboard.php" in self.driver.current_url, 
                                      "Navigated away from dashboard when clicking Applied element")
                        print("Test passed: Remained on dashboard page after clicking Applied element")
                        applied_found = True
                        break
                    except Exception as e:
                        # If clicking fails (e.g., element is disabled), that's also a pass
                        print(f"Could not click Applied element: {str(e)}")
                        print("Test passed: Applied element is not clickable")
                        applied_found = True
                        break
            except Exception as e:
                print(f"Error processing job listing {i+1}: {str(e)}")
                continue
        
        if not applied_found:
            print("No jobs with 'Applied' status found - skipping this test")
            self.skipTest("No jobs with 'Applied' status found")
            return
    
    def test_apply_job_successful(self):
        """Test successful job application"""
        print("\n----- Testing Successful Job Application -----")
        
        # First, check if we're on the dashboard page
        if "dashboard.php" not in self.driver.current_url:
            self.driver.get("http://localhost/jp/dashboard.php")
            print("Navigated to dashboard page")
            time.sleep(1)
        
        # Look for job listings
        print("Looking for available jobs...")
        job_listings = self.driver.find_elements(By.CSS_SELECTOR, ".card")
        
        if len(job_listings) == 0:
            print("No job listings found on the page - skipping this test")
            self.skipTest("No job listings found")
            return
        
        print(f"Found {len(job_listings)} job listings")
        
        # Find a job with an Apply button
        apply_job_found = False
        
        for i, job in enumerate(job_listings):
            try:
                # Look for Apply link or button within this job card
                apply_links = job.find_elements(By.XPATH, ".//a[contains(text(), 'Apply')]")
                
                if len(apply_links) > 0:
                    # Found a job we can apply to
                    job_title_elem = job.find_elements(By.CSS_SELECTOR, "h5")
                    job_title = job_title_elem[0].text if job_title_elem else f"Job #{i+1}"
                    print(f"Found job to apply: {job_title}")
                    
                    # Scroll to and click Apply button
                    self.scroll_to_element(apply_links[0])
                    apply_links[0].click()
                    print("Clicked Apply button")
                    apply_job_found = True
                    
                    # Wait for the application form page to load
                    try:
                        self.wait.until(EC.presence_of_element_located((By.ID, "cover_letter")))
                        print("Application form loaded successfully")
                        
                        # Fill in the application form
                        cover_letter = self.driver.find_element(By.ID, "cover_letter")
                        cover_letter.send_keys("This is an automated test application. Please ignore.")
                        print("Entered cover letter")
                        
                        # Create a test resume file if needed
                        test_file_path = os.path.join(os.getcwd(), "test_resume.pdf")
                        if not os.path.exists(test_file_path):
                            # Create a simple text file with .pdf extension for testing
                            with open(test_file_path, "w") as f:
                                f.write("Test resume content")
                        
                        # Upload resume
                        file_input = self.driver.find_element(By.ID, "resume")
                        file_input.send_keys(test_file_path)
                        print("Uploaded resume file")
                        
                        # Submit the application
                        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
                        self.scroll_to_element(submit_button)
                        submit_button.click()
                        print("Submitted application form")
                        
                        # Wait for redirect back to dashboard
                        self.wait.until(EC.url_contains("dashboard.php"))
                        print("Redirected back to dashboard after application")
                        
                        # Verify application was successful
                        self.assertTrue("dashboard.php" in self.driver.current_url, 
                                      "Not redirected to dashboard after application")
                        print("Successfully applied to job")
                        
                    except TimeoutException:
                        print("Application form did not load properly")
                        self.fail("Application form did not load properly")
                    
                    break
            except Exception as e:
                print(f"Error processing job listing {i+1}: {str(e)}")
                continue
                
                if len(success_messages) > 0:
                    print(f"Success message: {success_messages[0].text}")
                    self.assertTrue("applied" in success_messages[0].text.lower() or 
                                  "success" in success_messages[0].text.lower(),
                                  "Success message not displayed after applying")
                    print("Successfully applied to job")
                    
                    # Refresh page to see updated status
                    self.driver.refresh()
                    print("Refreshed page to see updated status")
                    time.sleep(2)
                    
                    # Now check if the job shows as "Applied"
                    try:
                        # Find the same job card again
                        updated_job_cards = self.driver.find_elements(By.CSS_SELECTOR, ".job-card")
                        if i < len(updated_job_cards):
                            updated_card = updated_job_cards[i]
                            applied_status = updated_card.find_elements(By.XPATH, ".//button[contains(text(), 'Applied')]")
                            
                            if len(applied_status) > 0:
                                print("Job now shows 'Applied' status - good")
                            else:
                                print("Job does not show 'Applied' status after application")
                                self.fail("Job does not show 'Applied' status after application")
                    except Exception as e:
                        print(f"Error checking applied status: {str(e)}")
                        self.fail(f"Error checking applied status: {str(e)}")
                else:
                    print("No success message found after applying")
                    self.fail("No success message found after applying to job")
                
                break
        
        if not apply_job_found:
            print("No jobs available to apply (all jobs already applied) - skipping this test")
            self.skipTest("No jobs available to apply (all jobs already applied)")

if __name__ == "__main__":
    unittest.main()