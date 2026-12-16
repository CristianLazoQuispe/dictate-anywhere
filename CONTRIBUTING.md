# Contributing to dictate-anywhere

Thanks for wanting to help! Every contribution counts: a bug report, a typo fix, a new idea in
[Discussions](https://github.com/CristianLazoQuispe/dictate-anywhere/discussions) or a whole new adapter.

## 💡 Ways to help

| You have… | Do this |
|---|---|
| 5 minutes | ⭐ Star the repo, or share how you use it in [Show and tell](https://github.com/CristianLazoQuispe/dictate-anywhere/discussions) |
| A problem | Open a [bug report](https://github.com/CristianLazoQuispe/dictate-anywhere/issues/new?template=bug_report.yml) |
| An idea | Open a [feature request](https://github.com/CristianLazoQuispe/dictate-anywhere/issues/new?template=feature_request.yml) or start a discussion |
| An afternoon | Pick an issue labeled [`good first issue`](https://github.com/CristianLazoQuispe/dictate-anywhere/labels/good%20first%20issue) |
| A bigger plan | Open an issue first so we agree on the approach, then send the pull request |

Ideas that fit the design well, because each one is a new adapter behind an existing port:

- A configurable trigger key
- A `faster-whisper` transcriber for Intel Macs
- Linux or Windows support (hotkey, clipboard and service adapters)
- A transcription history

## 🔀 Pull requests

1. **Fork** the repo and create a branch from `develop`: `feat/…`, `fix/…` or `docs/…`.
2. Set up and check your change:

   ```bash
   uv sync
   uv run pytest
   uv run ruff check && uv run ruff format
   ```

3. Commit with [Conventional Commits](https://www.conventionalcommits.org) (`feat:`, `fix:`, `docs:`, …).
4. Open the pull request **into `develop`** and fill in the template. CI must pass.

Keep pull requests small and focused: one change per pull request is reviewed fastest.

## 📖 More

- [Development guide](docs/contributing.md): branch flow, where each kind of change goes
- [Architecture](docs/architecture.md): ports, adapters and design decisions
- [Code of Conduct](CODE_OF_CONDUCT.md): be kind; it applies everywhere in this project
- [Security policy](SECURITY.md): report vulnerabilities privately, not in issues
