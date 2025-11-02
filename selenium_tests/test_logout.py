from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest
import time

class TestLogout(unittest.TestCase):
    
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()
        self.driver.get("http://localhost/jp/")
        self.wait = WebDriverWait(self.driver, 10)
        
    def tearDown(self):
        self.driver.quit()
    
    def test_logout_jobseeker(self):
        # Login as a jobseeker
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("jobseeker")
        self.driver.find_element(By.ID, "password").send_keys("password123")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify we're logged in
        welcome_message = self.driver.find_element(By.TAG_NAME, "h2").text
        self.assertTrue("jobseeker" in welcome_message.lower())
        
        # Click logout
        self.driver.find_element(By.LINK_TEXT, "Logout").click()
        
        # Verify redirect to login page
        self.wait.until(EC.url_contains("login.php"))
        self.assertTrue("login.php" in self.driver.current_url)
        
        # Verify login form is displayed
        login_form = self.driver.find_element(By.TAG_NAME, "form")
        self.assertTrue(login_form.is_displayed())
        
        # Verify session is destroyed by trying to access dashboard
        self.driver.get("http://localhost/jp/dashboard.php")
        self.wait.until(EC.url_contains("login.php"))
        self.assertTrue("login.php" in self.driver.current_url)
    
    def test_logout_recruiter(self):
        # Login as a recruiter
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("recruiter")
        self.driver.find_element(By.ID, "password").send_keys("password123")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Verify we're logged in
        welcome_message = self.driver.find_element(By.TAG_NAME, "h2").text
        self.assertTrue("recruiter" in welcome_message.lower())
        
        # Click logout
        self.driver.find_element(By.LINK_TEXT, "Logout").click()
        
        # Verify redirect to login page
        self.wait.until(EC.url_contains("login.php"))
        self.assertTrue("login.php" in self.driver.current_url)
        
        # Verify login form is displayed
        login_form = self.driver.find_element(By.TAG_NAME, "form")
        self.assertTrue(login_form.is_displayed())
        
        # Verify session is destroyed by trying to access dashboard
        self.driver.get("http://localhost/jp/dashboard.php")
        self.wait.until(EC.url_contains("login.php"))
        self.assertTrue("login.php" in self.driver.current_url)
    
    def test_logout_redirect_to_home(self):
        # Login as a jobseeker
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("jobseeker")
        self.driver.find_element(By.ID, "password").send_keys("password123")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        self.wait.until(EC.url_contains("dashboard.php"))
        
        # Click logout
        self.driver.find_element(By.LINK_TEXT, "Logout").click()
        
        # Verify redirect to login page
        self.wait.until(EC.url_contains("login.php"))
        
        # Click on home link
        self.driver.find_element(By.LINK_TEXT, "Home").click()
        
        # Verify we're on the home page
        self.wait.until(EC.url_contains("index.php"))
        self.assertTrue("index.php" in self.driver.current_url)
        
        # Verify we're not logged in by checking for Login/Register links
        login_link = self.driver.find_element(By.LINK_TEXT, "Login")
        register_link = self.driver.find_element(By.LINK_TEXT, "Register")
        self.assertTrue(login_link.is_displayed())
        self.assertTrue(register_link.is_displayed())

if __name__ == "__main__":
    unittest.main()