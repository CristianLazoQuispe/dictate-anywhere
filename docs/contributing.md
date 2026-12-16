# Contributing

## Branches

```mermaid
gitGraph
    commit id: "release"
    branch develop
    checkout develop
    branch experiment
    checkout experiment
    commit id: "try an idea"
    commit id: "refine it"
    checkout develop
    merge experiment id: "PR: experiment → develop"
    checkout main
    merge develop id: "PR: develop → main"
```

| Branch | Purpose | Merges into |
|---|---|---|
| `main` | Released, always installable | — |
| `develop` | Integration of finished work | `main`, by pull request |
| `experiment` | Day-to-day work and trials | `develop`, by pull request |

- **Contributors**: fork the repo, branch off `develop` (`feat/…`, `fix/…`, `docs/…`) and open a pull request into
  `develop`. See [CONTRIBUTING.md](../CONTRIBUTING.md).
- **Maintainer**: works on `experiment` (or a short-lived branch off it) and opens pull requests into `develop`.
- `develop` is promoted to `main` by pull request when it is ready to release.

`main` and `develop` are protected: changes land only through pull requests, and CI must pass before merging.

Commits follow [Conventional Commits](https://www.conventionalcommits.org): `feat:`, `fix:`, `docs:`, `refactor:`,
`test:`, `chore:`.

## Development setup

```bash
uv sync                    # creates .venv with the runtime and dev dependencies
uv run pytest              # tests: no microphone, model or keyboard needed
uv run ruff check          # lint
uv run ruff format         # format
uv run dictate run         # try your change in the foreground (stop the agent first: dictate off)
```

## Where a change goes

See [Architecture](architecture.md). In short:

- A new rule about keys or timing → `domain/trigger.py`, with a test in `tests/test_push_to_talk.py`.
- A new step in the flow → `application/dictation.py`, tested with fakes in `tests/test_dictation.py`.
- A new model, hotkey or output → a new adapter implementing the existing port, wired in `bootstrap.py`.

## Releasing

1. Bump `version` in `pyproject.toml` and `__version__` in `src/dictate/__init__.py`, and move the `Unreleased`
   entries of `CHANGELOG.md` under the new version. Merge into `develop`, then `develop` into `main`.
2. Publish a GitHub release on `main` with tag `vX.Y.Z`.
3. The `release` workflow builds the package, publishes it to TestPyPI and, only if that worked, to PyPI. Both use
   trusted publishing through the `testpypi` and `pypi` environments.
