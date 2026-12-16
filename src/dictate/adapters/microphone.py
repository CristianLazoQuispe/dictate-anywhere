import numpy as np
import sounddevice as sd

from dictate.domain import SAMPLE_RATE


class Microphone:
    """Recorder on the default input device. The stream stays open; audio is kept only between start and stop."""

    def __init__(self) -> None:
        self._chunks: list[np.ndarray] = []
        self._active = False
        self._stream = sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype="float32", callback=self._on_audio)

    def __enter__(self) -> "Microphone":
        self._stream.start()
        return self

    def __exit__(self, *exc: object) -> None:
        self._stream.close()

    def _on_audio(self, data: np.ndarray, frames: int, at: object, status: object) -> None:
        if self._active:
            self._chunks.append(data[:, 0].copy())

    def start(self) -> None:
        self._chunks.clear()
        self._active = True

    def stop(self) -> np.ndarray:
        self._active = False
        audio = np.concatenate(self._chunks) if self._chunks else np.zeros(0, np.float32)
        self._chunks = []
        return audio
