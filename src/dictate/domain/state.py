from enum import StrEnum


class State(StrEnum):
    """What dictate is doing now. The values are written to the state file and read by `dictate status`."""

    LOADING = "loading"
    IDLE = "idle"
    RECORDING = "recording"
    HANDS_FREE = "recording hands-free"
    TRANSCRIBING = "transcribing"
