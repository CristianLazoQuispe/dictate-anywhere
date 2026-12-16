from pynput import keyboard

from dictate.application import Dictation

# Control, not Option: a double Option tap is taken by other apps (e.g. the Claude desktop app's Quick Entry).
TRIGGER = {keyboard.Key.ctrl, keyboard.Key.ctrl_r}


def listen(dictation: Dictation) -> None:
    """Driving adapter: feed global key events to the use case until the process is stopped."""

    def on_press(key: keyboard.Key | keyboard.KeyCode | None) -> None:
        if key in TRIGGER:
            dictation.trigger_pressed()
        else:
            dictation.other_key_pressed()

    def on_release(key: keyboard.Key | keyboard.KeyCode | None) -> None:
        if key in TRIGGER:
            dictation.trigger_released()

    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()
