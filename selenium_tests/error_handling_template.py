# Error Handling Template for Selenium Tests

"""
This template provides standardized error handling patterns for Selenium tests.
Copy and adapt these patterns to improve error reporting in all test files.
"""

# 1. Setup with robust error handling
def setUp_template(self):
    self.driver = webdriver.Chrome()
    self.driver.maximize_window()
    self.driver.get("http://localhost/jp/")
    self.wait = WebDriverWait(self.driver, 10)
    
    try:
        # Login steps here
        self.driver.find_element(By.LINK_TEXT, "Login").click()
        self.wait.until(EC.presence_of_element_located((By.ID, "username")))
        self.driver.find_element(By.ID, "username").send_keys("username")
        self.driver.find_element(By.ID, "password").send_keys("password")
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Wait for success with robust checking
        self.wait.until(lambda driver: "success_page.php" in driver.current_url or 
                       len(driver.find_elements(By.LINK_TEXT, "Expected Link")) > 0)
        
        # Verify success with clear error message
        success_element = self.driver.find_elements(By.LINK_TEXT, "Expected Link")
        if not success_element:
            self.fail("Login failed: Could not find expected element on success page")
    except Exception as e:
        self.driver.save_screenshot("setup_error.png")
        self.fail(f"Setup failed: {str(e)}")

# 2. Form validation test with robust error handling
def test_form_validation_template(self):
    try:
        # Navigate to form page
        self.driver.find_element(By.LINK_TEXT, "Form Page").click()
        
        # Wait for form to load
        self.wait.until(EC.presence_of_element_located((By.ID, "form_element")))
        
        # Submit empty form
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        
        # Wait for validation messages
        time.sleep(1)
        
        # Check for validation errors - handle both server-side and HTML5 validation
        error_messages = self.driver.find_elements(By.CSS_SELECTOR, ".alert-danger p")
        
        if len(error_messages) > 0:
            # Server-side validation found
            print("Validation test: Server-side validation messages found")
            
            # Verify specific required field errors
            error_texts = [error.text for error in error_messages]
            missing_fields = []
            
            required_fields = ["field1", "field2", "field3"]
            for field in required_fields:
                if not any(field in text.lower() for text in error_texts):
                    missing_fields.append(field)
            
            if missing_fields:
                self.fail(f"Missing validation errors for fields: {', '.join(missing_fields)}")
        else:
            # Check for HTML5 validation (required attribute)
            form_fields = [
                self.driver.find_element(By.ID, "field1"),
                self.driver.find_element(By.ID, "field2"),
                self.driver.find_element(By.ID, "field3")
            ]
            
            # Verify we're still on the form page
            self.assertTrue("form_page.php" in self.driver.current_url, 
                           "Not on form page after empty form submission")
            
            # Check if fields have the 'required' attribute for HTML5 validation
            required_attrs = [field.get_attribute("required") for field in form_fields]
            
            self.assertTrue(any(required_attrs), 
                           "No HTML5 validation (required attribute) found on form fields")
            print("Validation test: HTML5 validation (required attribute) is working")
    except Exception as e:
        self.driver.save_screenshot("validation_error.png")
        self.fail(f"Validation test failed: {str(e)}")

# 3. General test with clear error messages
def test_general_template(self):
    try:
        # Test steps here
        self.driver.find_element(By.LINK_TEXT, "Test Link").click()
        
        # Add descriptive assertions with clear error messages
        self.assertTrue(condition, "Clear error message explaining what failed")
        
        # Print informative messages for debugging
        print("Test step completed: Description of what was verified")
    except Exception as e:
        self.driver.save_screenshot("test_error.png")
        self.fail(f"Test failed: {str(e)}")