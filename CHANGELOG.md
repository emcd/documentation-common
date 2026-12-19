# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.10] - 2026-12-19

### Changed

- Testing guidance adopts the smallest-test default with smoke-test
  justification, prohibits wall-time synchronization, and treats
  coverage as signal with affected-platform validation.
- Python release guide requires a passing `qa` run on the exact
  release commit before tagging release candidates, final releases,
  and patches.

## [1.0.9] - 2026-11-14

### Changed

- Python guide uses PEP 695 `type` statements for reused types.

## [1.0.8] - 2026-11-12

### Fixed

- Distribution lookup example targets stdlib `importlib.metadata`;
  backport note scoped to pre-3.12 floors.

## [1.0.7] - 2026-11-04

### Fixed

- Pin website utility to 1.62.3 (single-installer closure; unblocks
  tag publication startup).

## [1.0.6] - 2026-11-04

### Changed

- Git Hooks guide prescribes per-user pre-commit install outside Hatch
  environments; hooks delegate to guest-local Hatch envs with prune
  recovery.

## [1.0.5] - 2026-10-16

### Changed

- Restored Python architecture overlay; neutral architecture guide
  rewritten as close-to-source synthesis.

## [1.0.4] - 2026-10-15

### Added

- Alpha checkpoint flow in the Python release guide (upstreamed runbook).
- Explicit production control on documenter dispatch (tags imply
  production, manual runs stage unless requested).

### Changed

- README with hyperlinked related projects and published-site link.
- Index opening aligned with README scope.

## [1.0.3] - 2026-10-15

### Added

- Neutral contribution skeleton (`common/contribution.md`) with relative
  links, language-overlay pointers, and AI section.
- Apache license at repository root with documentation reference page
  (`common/license.md`).
- Floating-major (`v1`) line in the published version table.

## [1.0.2] - 2026-10-14

### Added

- Sphinx site scaffold (Furo theme, MyST Markdown, nitpicky).
- Project README and maintenance guide.
- Track configuration (`v1` floating major, no `stable`/`development`).

### Fixed

- Sphinx build warnings (static path, subsystem README exclusion,
  heading anchors for fragment cross-links).

## [1.0.1] - 2026-10-14

### Added

- Staged common guides (verbatim copy of `python-project-common`
  `documentation/common` at docs-1.9).
- Documentation publication workflow invoking the reusable documenter
  (pinned website utility).

## [1.0] - 2026-10-14

### Added

- Initial site publication (versioned `1.0` subtree).
- OpenSpec proposals (publisher tracks, URL migration) with specs.
