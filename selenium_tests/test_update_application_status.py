from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import unittest
import time

class TestUpdateApplicationStatus(unittest.TestCase):
    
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
        
    def test_update_status_to_shortlisted(self):
        # Find the first application in the list and click View
        view_buttons = self.driver.find_elements(By.LINK_TEXT, "View")
        if not view_buttons:
            self.skipTest("No applications available to update")
        
        # Click on the first View button
        view_buttons[0].click()
        
        # Wait for application details page to load
        self.wait.until(EC.presence_of_element_located((By.XPATH, "//h3[text()='Application Details']")))
        
        # Get current status
        status_badge = self.driver.find_element(By.CSS_SELECTOR, ".status-badge")
        current_status = status_badge.text.lower()
        
        # Select 'shortlisted' from the dropdown
        status_select = Select(self.driver.find_element(By.NAME, "status"))
        status_select.select_by_value("shortlisted")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[text()='Update Status']").click()
        
        # Wait for the page to refresh
        time.sleep(1)
        
        # Verify the status has been updated
        updated_status_badge = self.driver.find_element(By.CSS_SELECTOR, ".status-badge")
        self.assertEqual(updated_status_badge.text.lower(), "shortlisted")
        
        # Verify the status dropdown shows the selected value
        status_select = Select(self.driver.find_element(By.NAME, "status"))
        self.assertEqual(status_select.first_selected_option.get_attribute("value"), "shortlisted")
    
    def test_update_status_to_rejected(self):
        # Find the first application in the list and click View
        view_buttons = self.driver.find_elements(By.LINK_TEXT, "View")
        if not view_buttons:
            self.skipTest("No applications available to update")
        
        # Click on the first View button
        view_buttons[0].click()
        
        # Wait for application details page to load
        self.wait.until(EC.presence_of_element_located((By.XPATH, "//h3[text()='Application Details']")))
        
        # Get current status
        status_badge = self.driver.find_element(By.CSS_SELECTOR, ".status-badge")
        current_status = status_badge.text.lower()
        
        # Select 'rejected' from the dropdown
        status_select = Select(self.driver.find_element(By.NAME, "status"))
        status_select.select_by_value("rejected")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[text()='Update Status']").click()
        
        # Wait for the page to refresh
        time.sleep(1)
        
        # Verify the status has been updated
        updated_status_badge = self.driver.find_element(By.CSS_SELECTOR, ".status-badge")
        self.assertEqual(updated_status_badge.text.lower(), "rejected")
        
        # Verify the status dropdown shows the selected value
        status_select = Select(self.driver.find_element(By.NAME, "status"))
        self.assertEqual(status_select.first_selected_option.get_attribute("value"), "rejected")
    
    def test_update_status_to_pending(self):
        # Find the first application in the list and click View
        view_buttons = self.driver.find_elements(By.LINK_TEXT, "View")
        if not view_buttons:
            self.skipTest("No applications available to update")
        
        # Click on the first View button
        view_buttons[0].click()
        
        # Wait for application details page to load
        self.wait.until(EC.presence_of_element_located((By.XPATH, "//h3[text()='Application Details']")))
        
        # Get current status
        status_badge = self.driver.find_element(By.CSS_SELECTOR, ".status-badge")
        current_status = status_badge.text.lower()
        
        # Select 'pending' from the dropdown
        status_select = Select(self.driver.find_element(By.NAME, "status"))
        status_select.select_by_value("pending")
        
        # Submit the form
        self.driver.find_element(By.XPATH, "//button[text()='Update Status']").click()
        
        # Wait for the page to refresh
        time.sleep(1)
        
        # Verify the status has been updated
        updated_status_badge = self.driver.find_element(By.CSS_SELECTOR, ".status-badge")
        self.assertEqual(updated_status_badge.text.lower(), "pending")
        
        # Verify the status dropdown shows the selected value
        status_select = Select(self.driver.find_element(By.NAME, "status"))
        self.assertEqual(status_select.first_selected_option.get_attribute("value"), "pending")

if __name__ == "__main__":
    unittest.main()