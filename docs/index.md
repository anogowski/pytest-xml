# pytest-xml

Generate an XML report containing session metadata, collected tests, and a
hierarchy of outcomes.

## Installation

Install on Python 3.11 or newer with pytest 9.0.2 or newer, but below pytest 10:

```shell
python -m pip install pytest-xml
```

## Generate a report

Pass an output path to pytest:

```shell
pytest --xml=reports/results.xml
```

The report is written at the end of the session. The `report-results` element
contains outcome counts and the running state. The report also includes
session metadata and test hierarchies.

To update the report after every test, configure pytest:

```ini
[pytest]
generate_report_on_test = true
```

## Development

Install the development dependencies and run the test suite:

```shell
uv sync --group dev
uv run pytest
```

Run the supported Python and pytest combinations with `uv run tox run`. Build
the documentation with `uv run mkdocs build --strict`.
