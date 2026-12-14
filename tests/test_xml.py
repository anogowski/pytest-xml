"""Verify XML reporting through pytest's command-line interface."""

from xml.etree import ElementTree

import pytest


@pytest.mark.parametrize("incremental", [False, True])
def test_report_contains_results(
	pytester: pytest.Pytester, incremental: bool
) -> None:
	"""Generate a parseable report for a passing test.

	Steps
	-----
	1. Run pytest with XML output enabled.
	2. Parse the report and check its title and result counts.
	"""
	pytester.makepyfile("def test_example(): pass")
	if incremental:
		pytester.makeini("[pytest]\ngenerate_report_on_test = true")

	result = pytester.runpytest_subprocess("--xml=reports/result&details.xml")

	assert result.ret == pytest.ExitCode.OK
	root = ElementTree.parse(
		pytester.path / "reports" / "result&details.xml"
	).getroot()
	assert root.findtext("report-title") == "result&details.xml"
	results = root.find("report-results")
	assert results is not None
	assert results.attrib["running-state"] == "finished"
	assert results.attrib["passed"] == "1"
	assert results.attrib["tests-to-run"] == "1"


def test_no_report_without_xml_option(pytester: pytest.Pytester) -> None:
	"""Leave report generation disabled unless requested.

	Steps
	-----
	1. Run a passing test without the XML option.
	2. Verify that no XML report was written.
	"""
	pytester.makepyfile("def test_example(): pass")

	result = pytester.runpytest_subprocess()

	assert result.ret == pytest.ExitCode.OK
	assert list(pytester.path.rglob("*.xml")) == []


def test_report_records_failure(pytester: pytest.Pytester) -> None:
	"""Report a failed test without masking pytest's exit status.

	Steps
	-----
	1. Run a failing test with XML reporting enabled.
	2. Check the exit status and reported failure count.
	"""
	pytester.makepyfile("def test_example(): assert False")

	result = pytester.runpytest_subprocess("--xml=report.xml")

	assert result.ret == pytest.ExitCode.TESTS_FAILED
	root = ElementTree.parse(pytester.path / "report.xml").getroot()
	results = root.find("report-results")
	assert results is not None
	assert results.attrib["failed"] == "1"
