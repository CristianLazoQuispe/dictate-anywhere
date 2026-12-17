"""Run dictate as a macOS launchd agent: it starts at login, restarts if it dies and survives closing terminals."""

import os
import plistlib
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

from dictate.adapters.state_file import StateFile
from dictate.config import ENV_PREFIX, Settings
from dictate.domain import State

LABEL = "io.github.cristianlazoquispe.dictate"

DESCRIPTIONS = {
    State.LOADING: "loading the model",
    State.IDLE: "idle: hold Control to talk, or double-tap it for hands-free",
    State.RECORDING: "● recording while Control is held",
    State.HANDS_FREE: "● recording hands-free: tap Control to stop",
    State.TRANSCRIBING: "transcribing",
}


def launch_command() -> list[str]:
    """The command launchd runs.

    macOS gives Accessibility and Input Monitoring to the program launchd starts. For a `uv tool install` that is
    `uv`, so the permissions survive upgrades and Python updates, and a Mac that already trusts `uv` needs nothing new.
    """
    uv = shutil.which("uv", path=os.pathsep.join([os.environ.get("PATH", ""), str(Path.home() / ".local/bin")]))
    if uv and (Path(sys.prefix) / "uv-receipt.toml").exists():  # uv writes the receipt into every tool it installs
        return [uv, "tool", "run", "--offline", "--from", "dictate-anywhere", "dictate", "run"]
    return [sys.executable, "-m", "dictate", "run"]


class Agent:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings
        self._state = StateFile(settings.state_file)
        self._plist = Path.home() / f"Library/LaunchAgents/{LABEL}.plist"
        self._target = f"gui/{os.getuid()}/{LABEL}"

    def pid(self) -> int | None:
        out = subprocess.run(["launchctl", "print", self._target], capture_output=True, text=True).stdout
        match = re.search(r"^\tpid = (\d+)", out, re.MULTILINE)
        return int(match.group(1)) if match else None

    def describe(self) -> str:
        pid = self.pid()
        if pid is None:
            return "dictate is off"
        state = self._state.read()
        what = DESCRIPTIONS.get(state, f"state unknown; log: {self._settings.log_file}") if state else "starting"
        return f"dictate is on (pid {pid}), {what}"

    def start(self, timeout: float = 60) -> str:
        if self.pid() is not None:
            return self.describe()
        self._settings.home.mkdir(parents=True, exist_ok=True)
        self._state.clear()
        self._settings.log_file.unlink(missing_ok=True)
        self._write_plist()
        domain = self._target.rsplit("/", 1)[0]
        subprocess.run(["launchctl", "bootout", self._target], capture_output=True)
        subprocess.run(["launchctl", "enable", self._target], check=True)
        subprocess.run(["launchctl", "bootstrap", domain, str(self._plist)], check=True)
        deadline = time.monotonic() + timeout  # the model takes a few seconds to load
        while time.monotonic() < deadline:
            if self._settings.log_file.exists() and "ready" in self._settings.log_file.read_text():
                return "dictate on: hold Control to talk. 'dictate off' stops it."
            time.sleep(1)
        return f"dictate is starting; log: {self._settings.log_file}"

    def stop(self) -> str:
        subprocess.run(["launchctl", "bootout", self._target], capture_output=True)
        subprocess.run(["launchctl", "disable", self._target], check=True)  # so it does not come back at login
        for _ in range(50):  # bootout returns before the process is gone
            if self.pid() is None:
                break
            time.sleep(0.2)
        self._state.clear()
        return "dictate off"

    def _write_plist(self) -> None:
        env = {k: v for k, v in os.environ.items() if k.startswith(ENV_PREFIX)}  # keep the user's configuration
        env |= {"PYTHONUNBUFFERED": "1", "PATH": os.environ.get("PATH", "/usr/bin:/bin")}
        self._plist.parent.mkdir(parents=True, exist_ok=True)
        with self._plist.open("wb") as f:
            plistlib.dump(
                {
                    "Label": LABEL,
                    "ProgramArguments": launch_command(),
                    "EnvironmentVariables": env,
                    "RunAtLoad": True,
                    "KeepAlive": True,
                    "StandardOutPath": str(self._settings.log_file),
                    "StandardErrorPath": str(self._settings.log_file),
                },
                f,
            )
