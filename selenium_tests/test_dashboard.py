from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time

class TestDashboard(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        
    def tearDown(self):
        self.driver.quit()
    
    def test_jobseeker_dashboard(self):
        # Login as a jobseeker
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("jobseeker")
        self.driver.find_element(By.ID, "password").send_keys("password123")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify dashboard elements for jobseeker
        welcome_message = self.driver.find_element(By.TAG_NAME, "h2").text
        self.assertTrue("jobseeker" in welcome_message.lower())
        
        # Verify Available Jobs section exists
        available_jobs = self.driver.find_element(By.XPATH, "//h4[text()='Available Jobs']")
        self.assertTrue(available_jobs.is_displayed())
        
        # Verify My Applications section exists
        my_applications = self.driver.find_element(By.XPATH, "//h4[text()='My Applications']")
        self.assertTrue(my_applications.is_displayed())
        
        # Verify job listings are displayed
        job_listings = self.driver.find_elements(By.CSS_SELECTOR, ".job-listing")
        self.assertTrue(len(job_listings) > 0)
        
        # Verify each job listing has required elements
        for job in job_listings:
            job_title = job.find_element(By.TAG_NAME, "h5")
            self.assertTrue(job_title.is_displayed())
            
            apply_button = job.find_element(By.LINK_TEXT, "Apply Now")
            self.assertTrue(apply_button.is_displayed())
        
        # Logout
        self.driver.find_element(By.LINK_TEXT, "Logout").click()
        self.wait.until(EC.url_contains("login.php"))
    
    def test_recruiter_dashboard(self):
        # Login as a recruiter
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("recruiter")
        self.driver.find_element(By.ID, "password").send_keys("password123")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify dashboard elements for recruiter
        welcome_message = self.driver.find_element(By.TAG_NAME, "h2").text
        self.assertTrue("recruiter" in welcome_message.lower())
        
        # Verify Post New Job button exists
        post_job_btn = self.driver.find_element(By.LINK_TEXT, "Post New Job")
        self.assertTrue(post_job_btn.is_displayed())
        
        # Verify Posted Jobs section exists
        posted_jobs = self.driver.find_element(By.XPATH, "//h4[text()='Posted Jobs']")
        self.assertTrue(posted_jobs.is_displayed())
        
        # Verify Applications Received section exists
        applications_received = self.driver.find_element(By.XPATH, "//h4[text()='Applications Received']")
        self.assertTrue(applications_received.is_displayed())
        
        # Logout
        self.driver.find_element(By.LINK_TEXT, "Logout").click()
        self.wait.until(EC.url_contains("login.php"))
    
    def test_dashboard_redirect_when_not_logged_in(self):
        # Try to access dashboard without logging in
        self.driver.get("http://localhost/jp/dashboard.php")
        
        # Verify redirect to login page
        self.wait.until(EC.url_contains("login.php"))
        self.assertTrue("login.php" in self.driver.current_url)

if __name__ == "__main__":
    unittest.main()