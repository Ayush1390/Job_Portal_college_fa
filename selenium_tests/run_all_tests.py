import unittest
import sys
import os

# Import all test classes
from test_registration import TestRegistration
from test_login import TestLogin
from test_post_job import TestPostJob
from test_apply_job import TestApplyJob
from test_view_application import TestViewApplication
from test_update_application_status import TestUpdateApplicationStatus
from test_dashboard import TestDashboard
from test_logout import TestLogout

def create_test_suite():
    # Create a test suite combining all test cases
    test_suite = unittest.TestSuite()
    
    # Use TestLoader instead of makeSuite (which is deprecated)
    loader = unittest.TestLoader()
    
    # Add all tests to the suite
    test_suite.addTest(loader.loadTestsFromTestCase(TestRegistration))
    test_suite.addTest(loader.loadTestsFromTestCase(TestLogin))
    test_suite.addTest(loader.loadTestsFromTestCase(TestPostJob))
    test_suite.addTest(loader.loadTestsFromTestCase(TestApplyJob))
    test_suite.addTest(loader.loadTestsFromTestCase(TestViewApplication))
    test_suite.addTest(loader.loadTestsFromTestCase(TestUpdateApplicationStatus))
    test_suite.addTest(loader.loadTestsFromTestCase(TestDashboard))
    test_suite.addTest(loader.loadTestsFromTestCase(TestLogout))
    
    return test_suite

def run_specific_test(test_name):
    # Map test names to test classes
    test_map = {
        'registration': TestRegistration,
        'login': TestLogin,
        'post_job': TestPostJob,
        'apply_job': TestApplyJob,
        'view_application': TestViewApplication,
        'update_application_status': TestUpdateApplicationStatus,
        'dashboard': TestDashboard,
        'logout': TestLogout
    }
    
    if test_name in test_map:
        # Use TestLoader instead of makeSuite (which is deprecated)
        loader = unittest.TestLoader()
        suite = loader.loadTestsFromTestCase(test_map[test_name])
        runner = unittest.TextTestRunner(verbosity=2)
        runner.run(suite)
    else:
        print(f"Error: Test '{test_name}' not found.")
        print(f"Available tests: {', '.join(test_map.keys())}")

if __name__ == "__main__":
    # Check if a specific test was requested
    if len(sys.argv) > 1:
        run_specific_test(sys.argv[1])
    else:
        # Run all tests
        runner = unittest.TextTestRunner(verbosity=2)
        runner.run(create_test_suite())
        
    print("\nUsage:")
    print("  python run_all_tests.py            # Run all tests")
    print("  python run_all_tests.py login      # Run only login tests")