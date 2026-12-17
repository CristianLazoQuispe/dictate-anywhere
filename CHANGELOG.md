# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org).

## [Unreleased]

## [0.2.2] - 2026-12-16

### Fixed

- With a `uv tool install`, the agent starts through `uv`, so macOS keeps the Accessibility and Input Monitoring
  permissions across upgrades and a Mac that already trusts `uv` needs no new permission.

## [0.2.1] - 2026-12-16

### Changed

- The menu bar shows the name next to the icon (`⚪ dictate`), so it is easy to tell apart from other icons.

## [0.2.0] - 2026-12-16

### Added

- `dictate bar-on` adds the menu bar icon and `dictate skill-install` the Claude Code skill, also when installed from
  PyPI: both now ship inside the package.
- Releases go to TestPyPI first, then to PyPI.

## [0.1.0] - 2026-12-16

### Added

- Push-to-talk dictation: hold Control to speak, double-tap for hands-free, Control with another key cancels.
- Local transcription with `whisper-large-v3-turbo` on Apple Silicon through MLX, offline after `dictate download`.
- Voice filter (webrtcvad) that drops silence so Whisper does not invent text.
- `dictate` CLI: `on`, `off`, `status`, `watch`, `run`, `download`, `bar-off`; launchd background agent.
- SwiftBar menu bar plugin, Claude Code skill and one-command installer.
- Configuration through `DICTATE_MODEL`, `DICTATE_LANGUAGE`, `DICTATE_PROMPT` and `DICTATE_HOME`.
- Published on PyPI: `uv tool install dictate-anywhere`.
- Contributing guide, code of conduct, security policy, issue and pull request templates.

[Unreleased]: https://github.com/CristianLazoQuispe/dictate-anywhere/compare/v0.2.2...HEAD
[0.2.2]: https://github.com/CristianLazoQuispe/dictate-anywhere/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/CristianLazoQuispe/dictate-anywhere/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/CristianLazoQuispe/dictate-anywhere/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/CristianLazoQuispe/dictate-anywhere/releases/tag/v0.1.0
