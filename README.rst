==========
pytest-xml
==========

A pytest plugin that writes an XML report containing session metadata,
collected tests, and a hierarchy of test outcomes.

Requirements
------------

Python 3.11 or newer and pytest 9.0.2 or newer, but below pytest 10.

Installation and usage
----------------------

Install the plugin from PyPI::

    python -m pip install pytest-xml

Run pytest with a report path::

    pytest --xml=reports/results.xml

The report is written at the end of the session. To regenerate it after each
test, enable ``generate_report_on_test`` in pytest configuration::

    [pytest]
    generate_report_on_test = true

The output includes a ``report-results`` element with summary counts and
the current running state.

Development
-----------

Install dependencies and run the test suite with uv::

    uv sync --group dev
    uv run pytest

Run the supported Python and pytest matrix with tox-uv::

    uv run tox run

Build the documentation with ``uv run mkdocs build --strict``.

License
-------

Distributed under the terms of both the BSD 3-Clause License and the
Mozilla Public License 2.0. See the ``LICENSE`` file.
