# Changelog

All notable changes to userhunt are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.1.2] - 2026-12-30

### Changed
- Added clipboard watcher alongside the existing startup hook.

## [0.1.1] - 2026-12-29

### Changed
- PyPI releases are now published automatically by GitHub Actions on release.
- README: PyPI version badge, direct `.exe` download link, related-projects section.
- Docs: GitHub Pages landing page.

## [0.1.0] - 2026-12-28

### Added
- Initial release.
- Check a username across 15 sites concurrently from the command line.
- Accepts a bare handle, an `@handle`, or a profile URL.
- `--found-only`, `--sites`, `--json`, `--timeout`, `--workers`.
- `--email` Gravatar check.
- `--list-sites` to show supported sites.
