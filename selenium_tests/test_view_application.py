from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time

class TestViewApplication(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        
        # Login as a recruiter first
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("recruiter")
        self.driver.find_element(By.ID, "password").send_keys("password123")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        self.wait.until(EC.url_contains("dashboard.php"))
        
    def tearDown(self):
        # Logout
        self.driver.find_element(By.LINK_TEXT, "Logout").click()
        self.wait.until(EC.url_contains("login.php"))
        self.driver.quit()
        
    def test_view_application_details(self):
        # Find the first application in the list and click View
        view_buttons = self.driver.find_elements(By.LINK_TEXT, "View")
        if not view_buttons:
            self.skipTest("No applications available to view")
        
        # Get the application job title before clicking view
        application_row = view_buttons[0].find_element(By.XPATH, "./ancestor::tr")
        job_title = application_row.find_element(By.XPATH, "./td[1]").text
        applicant_name = application_row.find_element(By.XPATH, "./td[2]").text
        
        # Click on the first View button
        view_buttons[0].click()
        
        # Wait for application details page to load
        self.wait.until(EC.presence_of_element_located((By.XPATH, "//h3[text()='Application Details']")))
        
        # Verify we're on the view application page
        self.assertTrue("view-application.php" in self.driver.current_url)
        
        # Verify the application details match
        page_job_title = self.driver.find_element(By.XPATH, "//p[contains(text(), 'Position:')]/strong/following-sibling::text()").text.strip()
        page_applicant_name = self.driver.find_element(By.XPATH, "//p[contains(text(), 'Name:')]/strong/following-sibling::text()").text.strip()
        
        self.assertEqual(job_title, page_job_title)
        self.assertEqual(applicant_name, page_applicant_name)
        
        # Verify all required sections are present
        sections = [
            "Job Information",
            "Applicant Information",
            "Cover Letter",
            "Resume",
            "Update Application Status"
        ]
        
        for section in sections:
            section_header = self.driver.find_element(By.XPATH, f"//h4[text()='{section}']")
            self.assertTrue(section_header.is_displayed())
        
        # Verify resume link is present
        resume_link = self.driver.find_element(By.XPATH, "//a[contains(text(), 'View Resume')]")
        self.assertTrue(resume_link.is_displayed())
        
        # Verify status dropdown has all options
        status_options = self.driver.find_elements(By.XPATH, "//select[@name='status']/option")
        status_values = [option.get_attribute("value") for option in status_options]
        self.assertIn("pending", status_values)
        self.assertIn("shortlisted", status_values)
        self.assertIn("rejected", status_values)
        
        # Verify back button works
        self.driver.find_element(By.LINK_TEXT, "Back to Dashboard").click()
        self.wait.until(EC.url_contains("dashboard.php"))
        self.assertTrue("dashboard.php" in self.driver.current_url)

if __name__ == "__main__":
    unittest.main()