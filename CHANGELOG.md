# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org).

## [Unreleased]

### Added

- Community files: contributing guide, code of conduct, security policy, issue and pull request templates.
- Release workflow that publishes to PyPI when a GitHub release is published.

## [0.1.0] - 2026-12-16

### Added

- Push-to-talk dictation: hold Control to speak, double-tap for hands-free, Control with another key cancels.
- Local transcription with `whisper-large-v3-turbo` on Apple Silicon through MLX, offline after `dictate download`.
- Voice filter (webrtcvad) that drops silence so Whisper does not invent text.
- `dictate` CLI: `on`, `off`, `status`, `watch`, `run`, `download`, `bar-off`; launchd background agent.
- SwiftBar menu bar plugin, Claude Code skill and one-command installer.
- Configuration through `DICTATE_MODEL`, `DICTATE_LANGUAGE`, `DICTATE_PROMPT` and `DICTATE_HOME`.

[Unreleased]: https://github.com/CristianLazoQuispe/dictate-anywhere/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/CristianLazoQuispe/dictate-anywhere/releases/tag/v0.1.0
