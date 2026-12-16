import subprocess
import time

from pynput import keyboard


class ClipboardPaste:
    """Text output through the clipboard and ⌘V: typing key by key drops spaces in some terminals (VS Code)."""

    def __init__(self) -> None:
        self._keyboard = keyboard.Controller()

    def insert(self, text: str) -> None:
        previous = subprocess.run(["pbpaste"], capture_output=True, check=True).stdout
        subprocess.run(["pbcopy"], input=text.encode(), check=True)
        with self._keyboard.pressed(keyboard.Key.cmd):
            self._keyboard.tap("v")
        time.sleep(0.2)  # let the app read the clipboard before it is restored
        subprocess.run(["pbcopy"], input=previous, check=True)  # text only: an image on the clipboard is lost
