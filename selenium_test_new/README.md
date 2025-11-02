# Job Portal Selenium Tests

This folder contains automated Selenium tests for the Job Portal application, covering the following functionalities:
- Registration
- Login
- Job Posting
- Job Application

## Test Files

- `test_registration.py` - Tests for user registration functionality
- `test_login.py` - Tests for login functionality
- `test_post_job.py` - Tests for job posting functionality
- `test_apply_job.py` - Tests for job application functionality

## Setup

1. Install the required dependencies:
```
pip install -r requirements.txt
```

2. Make sure you have Chrome browser installed

## Running Tests

To run a specific test file:
```
python test_login.py
```

## Test Credentials

The tests use the following credentials:
- Jobseeker: username `ayush77`, password `ayush77`
- Recruiter: username `ayush_26`, password `ayush_26`

## Test Features

Each test file includes:
- Detailed terminal logging for each step
- Tests for empty fields validation
- Tests for invalid input validation
- Tests for successful operations