from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time
import os

class TestApplyJob(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        
        # Login as a jobseeker first
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("ayush77")
        self.driver.find_element(By.ID, "password").send_keys("ayush77")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        self.wait.until(EC.url_contains("dashboard.php"))
        
    def tearDown(self):
        # Logout
        self.driver.find_element(By.LINK_TEXT, "Logout").click()
        self.wait.until(EC.url_contains("login.php"))
        self.driver.quit()
        
    def test_apply_job_successful(self):
        # Find the first job in the list and click Apply Now
        apply_buttons = self.driver.find_elements(By.LINK_TEXT, "Apply Now")
        if not apply_buttons:
            self.skipTest("No jobs available to apply for")
        
        # Get the job title before clicking apply
        job_title = self.driver.find_element(By.XPATH, "//div[@class='job-listing mb-3 p-3 border rounded']/h5").text
        
        # Click on the first Apply Now button
        apply_buttons[0].click()
        
        # Wait for application form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "resume")))
        
        # Verify we're on the apply page and the job title matches
        page_job_title = self.driver.find_element(By.XPATH, "//div[@class='job-details mb-4']/h4").text
        self.assertEqual(job_title, page_job_title)
        
        # Fill in application form
        # Upload resume (sample PDF file)
        resume_path = os.path.abspath("sample_resume.pdf")
        self.driver.find_element(By.ID, "resume").send_keys(resume_path)
        
        # Fill in cover letter
        cover_letter = "I am very interested in this position and believe my skills and experience make me a strong candidate."
        self.driver.find_element(By.ID, "cover_letter").send_keys(cover_letter)
        
        # Submit the application
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Check for successful application message
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert-info")))
        success_message = self.driver.find_element(By.CSS_SELECTOR, ".alert-info").text
        self.assertTrue("You have already applied for this job" in success_message)
        
        # Navigate back to dashboard
        self.driver.find_element(By.LINK_TEXT, "Return to Dashboard").click()
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify the application appears in My Applications section
        my_applications = self.driver.find_elements(By.XPATH, "//div[@class='application-item mb-3 p-2 border rounded']/h6")
        application_found = False
        for application in my_applications:
            if job_title in application.text:
                application_found = True
                break
        self.assertTrue(application_found)
    
    def test_apply_job_no_resume(self):
        # Find the first job in the list and click Apply Now
        apply_buttons = self.driver.find_elements(By.LINK_TEXT, "Apply Now")
        if not apply_buttons:
            self.skipTest("No jobs available to apply for")
        
        # Click on the first Apply Now button
        apply_buttons[0].click()
        
        # Wait for application form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "resume")))
        
        # Fill in cover letter but don't upload resume
        cover_letter = "I am very interested in this position."
        self.driver.find_element(By.ID, "cover_letter").send_keys(cover_letter)
        
        # Submit the application
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Check for validation error
        error_message = self.driver.find_element(By.CSS_SELECTOR, ".alert-danger")
        self.assertTrue("Please upload your resume" in error_message.text)
    
    def test_apply_job_cancel(self):
        # Find the first job in the list and click Apply Now
        apply_buttons = self.driver.find_elements(By.LINK_TEXT, "Apply Now")
        if not apply_buttons:
            self.skipTest("No jobs available to apply for")
        
        # Click on the first Apply Now button
        apply_buttons[0].click()
        
        # Wait for application form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "resume")))
        
        # Click cancel button
        self.driver.find_element(By.LINK_TEXT, "Cancel").click()
        
        # Verify we're back on the dashboard
        self.wait.until(EC.url_contains("dashboard.php"))
        self.assertTrue("dashboard.php" in self.driver.current_url)

if __name__ == "__main__":
    unittest.main()