"""Ports: the interfaces the use case needs. Adapters in `dictate.adapters` implement them."""

from typing import Protocol

import numpy as np

from dictate.domain import State


class Recorder(Protocol):
    def start(self) -> None:
        """Drop any previous audio and start keeping what the microphone hears."""
        ...

    def stop(self) -> np.ndarray:
        """Stop keeping audio and return it: mono float32 at `SAMPLE_RATE`."""
        ...


class SpeechFilter(Protocol):
    def keep_speech(self, audio: np.ndarray) -> np.ndarray:
        """Return only the parts of `audio` with speech; empty if there is none."""
        ...


class Transcriber(Protocol):
    def warm_up(self) -> None:
        """Load the model now, so the first dictation is not slow."""
        ...

    def transcribe(self, audio: np.ndarray) -> str: ...


class TextOutput(Protocol):
    def insert(self, text: str) -> None:
        """Put `text` at the cursor of the focused app."""
        ...


class StatusReporter(Protocol):
    def report(self, state: State) -> None: ...
