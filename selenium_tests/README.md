# Job Portal Selenium Tests

This directory contains Selenium automation tests for the Job Portal web application. Each test file focuses on a specific functionality of the website.

## Prerequisites

Before running the tests, make sure you have the following installed:

1. Python 3.x
2. Selenium WebDriver: `pip install selenium`
3. Chrome WebDriver (compatible with your Chrome browser version)
4. The Job Portal application running on a local server (XAMPP)

## Test Files

The following test files are included:

1. `test_registration.py` - Tests user registration functionality
2. `test_login.py` - Tests user login functionality
3. `test_post_job.py` - Tests job posting functionality for recruiters
4. `test_apply_job.py` - Tests job application functionality for jobseekers
5. `test_view_application.py` - Tests viewing applications by recruiters
6. `test_update_application_status.py` - Tests updating application status by recruiters
7. `test_dashboard.py` - Tests dashboard functionality for both user types
8. `test_logout.py` - Tests logout functionality

## Running the Tests

### Running All Tests

To run all tests at once, use the `run_all_tests.py` script:

```
python run_all_tests.py
```

### Running Specific Tests

To run a specific test file, you can either:

1. Run the test file directly:

```
python test_login.py
```

2. Use the `run_all_tests.py` script with the test name as an argument:

```
python run_all_tests.py login
```

Available test names: registration, login, post_job, apply_job, view_application, update_application_status, dashboard, logout

## Test Data

The tests assume the following test accounts exist in the system:

- Jobseeker: username="jobseeker", password="password123"
- Recruiter: username="recruiter", password="password123"

Make sure these accounts are created in your database before running the tests.

## Notes

- The tests are designed to run against a local instance of the Job Portal application at `http://localhost/jp/`
- Each test is independent and sets up its own WebDriver instance
- Tests may fail if the website structure changes or if the test accounts don't exist