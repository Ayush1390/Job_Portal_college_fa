import unittest
import sys
import time
from test_registration import TestRegistration
from test_login import TestLogin
from test_post_job import TestPostJob
from test_apply_job import TestApplyJob

def create_test_suite(test_name=None):
    """Create a test suite based on the test name"""
    suite = unittest.TestSuite()
    
    if test_name == "registration" or test_name is None:
        print("\n===== RUNNING REGISTRATION TESTS =====")
        suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestRegistration))
    
    if test_name == "login" or test_name is None:
        print("\n===== RUNNING LOGIN TESTS =====")
        suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestLogin))
    
    if test_name == "post_job" or test_name is None:
        print("\n===== RUNNING JOB POSTING TESTS =====")
        suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestPostJob))
    
    if test_name == "apply_job" or test_name is None:
        print("\n===== RUNNING JOB APPLICATION TESTS =====")
        suite.addTest(unittest.TestLoader().loadTestsFromTestCase(TestApplyJob))
    
    return suite

if __name__ == "__main__":
    # Get test name from command line arguments
    test_name = None
    if len(sys.argv) > 1:
        test_name = sys.argv[1]
    
    # Create and run the test suite
    suite = create_test_suite(test_name)
    
    # Run the tests
    start_time = time.time()
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    end_time = time.time()
    
    # Print summary
    print("\n===== TEST SUMMARY =====")
    print(f"Tests run: {result.testsRun}")
    print(f"Errors: {len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Skipped: {len(result.skipped)}")
    print(f"Time taken: {end_time - start_time:.2f} seconds")
    
    # Exit with appropriate status code
    sys.exit(not result.wasSuccessful())