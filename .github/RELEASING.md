# Release

1. Merge the tested release changes into `main`.
2. Create and push a version tag in the form `vX.Y.Z`.
3. Check the publishing workflow. It runs the compatibility matrix, builds
   distributions, publishes to TestPyPI and PyPI, and creates a GitHub release.

Configure trusted publishers for the `testpypi` and `pypi` environments, and
configure GitHub Pages to deploy from GitHub Actions.