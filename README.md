# pythondemo
Python tests using pytest, Selenium and Allure.

## Continuous integration

Every push to `main` triggers the [Pytest workflow](.github/workflows/pytest.yml).
One Ubuntu runner runs non-browser tests with two pytest-xdist workers, then
runs Chrome tests one at a time in headless mode. The job has a five-minute
timeout. Both steps use `uv run --locked` to check the committed dependency lockfile.

If a non-browser test fails, the Chrome tests still run. When results are
available, CI generates a combined report even if tests failed. A test
failure still fails the job.

### Run pytest in GitHub Actions

1. Commit your changes on `main` and run `git push origin main`. Merging a pull request into `main` also triggers CI.
2. Open [Actions → Pytest](https://github.com/cdclydesdale/pythondemo/actions/workflows/pytest.yml) and select the run for your commit.
3. Open the **test** job and expand either pytest step to see individual test results and failure details.
4. To repeat the same commit, open the completed run and select **Re-run jobs → Re-run all jobs**.

### Generate and view the Allure report in CI

Both pytest steps append results to `allure-results/`. The **Generate Allure report**
step automatically converts them into one HTML report in `allure-report/` using
the same `npx` command shown below.

For a quick check, open the run's **Summary** page or expand **Show Allure summary**
in the **test** job. Both show the total and counts for passed, failed, broken,
skipped and unknown tests. No download is required for these counts.

For the full interactive report, follow these steps.

1. Under **Artifacts** on the run's Summary page, download **allure-report** within three days of the run.
2. Extract the ZIP into `allure-report/` so it contains `index.html`.
3. From the parent directory, run `npx --yes allure-commandline@2 open allure-report`.

Opening or generating a report with these commands requires Node.js with
`npx` and Java. Tags include `unit`, `browser`, `chrome`, `type_testing`,
`system` and `smoke`.

### Generate an Allure report locally

With uv and Chrome installed, run these commands from the repository root.
Only the first command clears previous raw results so both groups appear
in the same report. The generate command replaces the HTML in `allure-report/`.

```bash
uv run --locked pytest -v -m "not browser" -n 2 --alluredir=allure-results --clean-alluredir
CI=true uv run --locked pytest -v -m "browser" -n 0 --alluredir=allure-results
npx --yes allure-commandline@2 generate allure-results --clean -o allure-report
npx --yes allure-commandline@2 open allure-report
```

Omit `CI=true` to see Chrome during local runs. Git ignores both generated directories.

## Pytest commands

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

### Running tests with Flake Fighters enabled

```bash
uv run pytest --flakefighters
```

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
