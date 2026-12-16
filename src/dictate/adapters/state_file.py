from pathlib import Path

from dictate.domain import State


class StateFile:
    """Status reporter: one line in a file, read by `dictate status` and the menu bar plugin."""

    def __init__(self, path: Path) -> None:
        self._path = path

    def report(self, state: State) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self._path.with_suffix(".tmp")
        tmp.write_text(state + "\n")
        tmp.replace(self._path)  # atomic, so a reader never sees half a line

    def read(self) -> State | None:
        try:
            return State(self._path.read_text().strip())
        except (FileNotFoundError, ValueError):
            return None

    def clear(self) -> None:
        self._path.unlink(missing_ok=True)
