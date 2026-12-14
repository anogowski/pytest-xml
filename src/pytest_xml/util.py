# This Source Code Form is subject to the terms of the Mozilla Public
# License, v. 2.0. If a copy of the MPL was not distributed with this
# file, You can obtain one at http://mozilla.org/MPL/2.0/.
"""Load the XML report template."""

from importlib.resources import files

from jinja2 import Environment, Template


def _read_template() -> Template:
	"""Load the packaged XML report template.

	Steps
	-----
	1. Read the packaged template as UTF-8.
	2. Compile and return the template.
	"""
	template = files("pytest_xml").joinpath("xml_template.xml.jinja")
	return Environment(autoescape=False).from_string(template.read_text(encoding="utf-8"))
