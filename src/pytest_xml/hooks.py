# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
"""Declare extension hooks for XML report generation."""


def pytest_xml_report_title(report):
	"""Customize the report title before the session starts.

	Steps
	-----
	1. Update the report title through the provided report object.
	"""


def pytest_xml_results_summary(summary, session):
	"""Customize the summary before the session ends.

	Steps
	-----
	1. Add summary entries for the completed session.
	"""


def pytest_xml_duration_format(duration: str):
	"""Format a test duration.

	Steps
	-----
	1. Return a formatted duration or defer to the default formatter.
	"""
