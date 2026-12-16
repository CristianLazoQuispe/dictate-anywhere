import numpy as np

from dictate.application import Dictation
from dictate.domain import SAMPLE_RATE, State


class FakeRecorder:
    def __init__(self, seconds: float) -> None:
        self.audio = np.ones(int(seconds * SAMPLE_RATE), np.float32)
        self.started = 0

    def start(self) -> None:
        self.started += 1

    def stop(self) -> np.ndarray:
        return self.audio


class PassThrough:
    def keep_speech(self, audio: np.ndarray) -> np.ndarray:
        return audio


class FakeTranscriber:
    def __init__(self, text: str = "hello world") -> None:
        self.text = text
        self.calls = 0

    def warm_up(self) -> None:
        pass

    def transcribe(self, audio: np.ndarray) -> str:
        self.calls += 1
        return self.text


class Collect:
    def __init__(self) -> None:
        self.items: list = []

    def insert(self, text: str) -> None:
        self.items.append(text)

    def report(self, state: State) -> None:
        self.items.append(state)


class Clock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


def build(seconds: float = 1.0, text: str = "hello world"):
    clock, output, status, transcriber = Clock(), Collect(), Collect(), FakeTranscriber(text)
    dictation = Dictation(FakeRecorder(seconds), PassThrough(), transcriber, output, status, clock=clock)
    return dictation, clock, output, status, transcriber


def test_start_loads_the_model():
    dictation, _, _, status, _ = build()
    dictation.start()
    assert status.items == [State.LOADING, State.IDLE]


def test_hold_speak_release_pastes_text():
    dictation, clock, output, status, _ = build()
    dictation.trigger_pressed()
    clock.now = 1.0
    dictation.trigger_released()
    assert output.items == ["hello world "]
    assert status.items == [State.RECORDING, State.TRANSCRIBING, State.IDLE]


def test_too_little_speech_is_not_transcribed():
    dictation, clock, output, status, transcriber = build(seconds=0.1)
    dictation.trigger_pressed()
    clock.now = 1.0
    dictation.trigger_released()
    assert transcriber.calls == 0 and output.items == []
    assert status.items[-1] is State.IDLE


def test_empty_transcription_pastes_nothing():
    dictation, clock, output, _, _ = build(text="")
    dictation.trigger_pressed()
    clock.now = 1.0
    dictation.trigger_released()
    assert output.items == []


def test_shortcut_cancels_without_transcribing():
    dictation, _, output, status, transcriber = build()
    dictation.trigger_pressed()
    dictation.other_key_pressed()
    assert transcriber.calls == 0 and output.items == []
    assert status.items == [State.RECORDING, State.IDLE]


def test_hands_free_round_trip():
    dictation, clock, output, status, _ = build()
    for t in (0.0, 0.2):
        clock.now = t
        dictation.trigger_pressed()
        clock.now = t + 0.05
        dictation.trigger_released()
    assert status.items[-1] is State.HANDS_FREE
    clock.now = 10.0
    dictation.trigger_pressed()
    dictation.trigger_released()
    assert output.items == ["hello world "]
