# pythondemo
Testing using pytest framework in python

pytest will run all test in current/subdirectory

To execute the test we run `python -m pytest` 

Id we want to see the summary of the tests executed in Python, we can use

`python -m pytest -rA` 

To see the list of markers available in Python we can run

`python -m pytest —-markers` 

To see the list of available fixtures we can run

`python -m pytest —-fixtures` 

To run only a given test within the pytest test file with name test_login

`python -m pytest test_dummy.py -k test_login` 

To run a set of tests within a pytest file test_dummy.py
`python -m pytest test_dummy.py -k "test_login or test_logout"` 

To generate an xml report:
 `python -m pytest -rA --junitxml="Report1.xml"` 

To see more info in verbose

`python -m pytest -v` 

**To Do:** Setting up Python Interpreter in IntelliJ Idea

Default HTML Report: https://pypi.org/project/pytest-html/

Refer Documentation to specify flag that extracts html report via command line

**pytest allure report:** https://allurereport.org/docs/pytest/

If we wish to execute a custom marker thats named smoke or regression:

`pytest pytest_demo_file.py -m “smoke or regression”` 

to execute using uv

`uv run pytest -m “smoke or regression”`  || `uv run pytest -m “testing”` 

**Note:** the custom markers needs to be registered in either `pyproject.toml` or `pyest.ini` file

### Running browser tests

Run tests marked for Chrome:

```bash
uv run pytest -m "browser(type='chrome')"
```

Run all tests with the `browser` marker, regardless of browser type:

```bash
uv run pytest -m "browser"
```

Run all tests except those with the `browser` marker:

```bash
uv run pytest -m "not browser"
```

### Running tests in parallel in pytest

**Link**: https://pypi.org/project/pytest-parallel/

`uv add --dev pytest-xdist`  //to run in parallel

`uv add --dev pytest-parallel`  //does parallelism and concurrency

To remove above dependency: `uv  remove --dev  pytest-xdist` 

Execute a test within a python file `uv run pytest test_py_new.py::test_new`
