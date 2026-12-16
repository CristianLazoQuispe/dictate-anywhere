"""`dictate` command line."""

import argparse
import subprocess
import time
from pathlib import Path

from dictate import __version__
from dictate.config import Settings


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="dictate",
        description="Local push-to-talk dictation for macOS. Hold Control, speak, release: the text is pasted at "
        "your cursor. Double-tap Control for hands-free; tap again to stop.",
    )
    parser.add_argument("--version", action="version", version=f"dictate {__version__}")
    commands = parser.add_subparsers(dest="command", metavar="command")
    commands.add_parser("on", help="start the background agent (default)")
    commands.add_parser("off", help="stop the background agent until the next 'on'")
    commands.add_parser("status", help="show whether it is on and what it is doing")
    commands.add_parser("watch", help="live status line; Ctrl+C to leave")
    commands.add_parser("run", help="run in the foreground, in this terminal")
    commands.add_parser("download", help="download the Whisper model (once, before the first 'on')")
    commands.add_parser("bar-on", help="add the menu bar icon (needs SwiftBar) and open it")
    commands.add_parser("bar-off", help="close the SwiftBar menu bar app; dictate keeps running")
    commands.add_parser("skill-install", help="install the Claude Code skill into ~/.claude/skills")
    args = parser.parse_args(argv)
    settings = Settings.from_env()

    match args.command or "on":
        case "run":
            from dictate.bootstrap import run  # imports MLX and the audio stack: only for this command

            run(settings)
        case "download":
            from dictate.adapters.whisper import download

            print(f"model at {download(settings.model)}")
        case "bar-on":
            from dictate.integrations import install_plugin, swiftbar_plugin_dir

            plugin_dir = swiftbar_plugin_dir()
            if plugin_dir is None:
                raise SystemExit(
                    "SwiftBar is not set up: brew install --cask swiftbar, open it once and choose a plugin folder, "
                    "then run 'dictate bar-on' again"
                )
            print(f"menu bar plugin at {install_plugin(plugin_dir)}")
            _open_menu_bar()
            subprocess.run(["open", "-g", "swiftbar://refreshallplugins"], capture_output=True)
        case "skill-install":
            from dictate.integrations import install_skill

            print(f"Claude Code skill at {install_skill(Path.home() / '.claude' / 'skills')}")
        case "bar-off":
            closed = subprocess.run(["pkill", "-x", "SwiftBar"]).returncode == 0
            print("SwiftBar closed" if closed else "SwiftBar was not running")
        case command:
            from dictate.service import Agent

            agent = Agent(settings)
            if command == "on":
                _open_menu_bar()
                print(agent.start())
            elif command == "off":
                print(agent.stop())
            elif command == "status":
                print(agent.describe())
            elif command == "watch":
                try:
                    while True:
                        print(f"\r\033[K{agent.describe()}", end="", flush=True)
                        time.sleep(0.2)
                except KeyboardInterrupt:
                    print()


def _open_menu_bar() -> None:
    """Open SwiftBar, if installed, for the menu bar icon; dictate does not need it."""
    if subprocess.run(["pgrep", "-qx", "SwiftBar"]).returncode != 0:
        subprocess.run(["open", "-a", "SwiftBar"], capture_output=True)
