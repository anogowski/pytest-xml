# Changelog

## [0.5.0] - 2026-12-13

### Changed

- **Breaking:** Require pytest 9.0.2 or newer, but earlier than pytest 10;
  pytest 8 is no longer supported.
- Require pytest-metadata 3.1.1 or newer and Jinja2 3.1.6 or newer.

### Fixed

- Load the packaged XML template on Windows UNC paths.
- Render and escape the report title in XML.
- Stop writing an unintended collection report outside the configured output path.

[0.5.0]: https://github.com/anogowski/pytest-xml/compare/v0.1.1...v0.5.0
