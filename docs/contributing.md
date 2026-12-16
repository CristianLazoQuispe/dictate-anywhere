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

Releases follow [`.github/workflows/release.yml`](../.github/workflows/release.yml). A tag builds and checks the
package and creates the GitHub release; publishing to PyPI is a separate, manual step that uses
[Trusted Publishing](https://docs.pypi.org/trusted-publishers/), so no token is stored anywhere.

```mermaid
flowchart LR
    TAG["git push tag vX.Y.Z"] --> BUILD["Build, check and<br/>smoke-test the wheel"] --> REL["GitHub release<br/>(notes from CHANGELOG)"]
    RUN["Run workflow<br/>publish = pypi"] --> BUILD2["Build"] --> TEST["TestPyPI"] --> PYPI["PyPI"]
```

1. Move the `Unreleased` entries of `CHANGELOG.md` to `## [X.Y.Z] - YYYY-MM-DD` and set the version in
   `pyproject.toml` and `src/dictate/__init__.py`. Merge into `develop`, then `develop` into `main`.
2. Tag `main`: `git tag -a vX.Y.Z -m "dictate-anywhere X.Y.Z" && git push origin vX.Y.Z`. The workflow checks that
   the tag matches the version, builds, runs `twine check`, smoke-tests the wheel and creates the GitHub release.
3. Actions → *Release* → *Run workflow*, **use workflow from** the tag `vX.Y.Z`, `publish` = `testpypi`. Check it:

   ```bash
   uvx --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ --index-strategy unsafe-best-match --from dictate-anywhere==X.Y.Z dictate --version
   ```

4. Run it again from the same tag with `publish` = `pypi`: TestPyPI first (already there, skipped), then PyPI.
   A version can be uploaded only once; fix mistakes with a new version.

Publishing runs only while the repository variable `PYPI_PUBLISHING_ENABLED` is `true`. The pending publishers on
pypi.org and test.pypi.org use workflow `release.yml` with environments `pypi` and `testpypi`.
