from dataclasses import dataclass
from enum import Enum, auto


class Action(Enum):
    """What the application should do after a key event."""

    NONE = auto()
    START = auto()  # start recording
    HANDS_FREE = auto()  # restart recording, now without holding the key
    CANCEL = auto()  # stop recording and discard the audio
    FINISH = auto()  # stop recording and transcribe


@dataclass
class PushToTalk:
    """Turns presses and releases of the trigger key into actions.

    - Hold the key, speak, release: one phrase.
    - Double-tap the key: hands-free recording until the next tap.
    - The key together with another key (a shortcut like Ctrl+C) cancels the recording.

    Times come from the caller, so the rules are tested without a clock.
    """

    min_hold: float = 0.3  # a shorter press is a tap, not a held key
    double_tap: float = 0.4  # two taps this close start hands-free recording
    recording: bool = False
    hands_free: bool = False
    _pressed_at: float = 0.0
    _last_tap: float = float("-inf")  # no previous tap

    def press(self, now: float) -> Action:
        self._pressed_at = now
        if self.recording:
            return Action.NONE
        self.recording = True
        return Action.START

    def other_key(self) -> Action:
        if self.recording and not self.hands_free:
            self.recording = False
            return Action.CANCEL
        return Action.NONE

    def release(self, now: float) -> Action:
        if not self.recording:
            return Action.NONE
        if self.hands_free or now - self._pressed_at >= self.min_hold:
            self.recording = self.hands_free = False
            return Action.FINISH
        if now - self._last_tap < self.double_tap:
            self.hands_free = True
            self._last_tap = float("-inf")
            return Action.HANDS_FREE
        self._last_tap = now  # first tap of a possible double tap
        self.recording = False
        return Action.CANCEL
