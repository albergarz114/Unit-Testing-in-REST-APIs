## pip install pytest pytest-django


# Run all tests in the project
python manage.py test

# Run tests for a specific app
python manage.py test api

# Run tests for a specific test class
python manage.py test api.tests.BlogPostModelTest

# Run a specific test method
python manage.py test api.tests.BlogPostModelTest.setUp

# Run with verbose output
python manage.py test --verbosity=2

# Run tests without creating test database (use existing)
python manage.py test --keepdb