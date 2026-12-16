import numpy as np
import webrtcvad

from dictate.domain import MIN_SPEECH_SECONDS, SAMPLE_RATE

FRAME = 480  # 30 ms at 16 kHz, a frame size webrtcvad accepts
PAD = 10  # frames (300 ms) kept around each voiced frame, so word edges are not cut


class WebRtcVad:
    """Speech filter: Whisper turns silence and room noise into invented text, so it only gets the voiced parts."""

    def __init__(self, aggressiveness: int = 3) -> None:  # 0-3; at 2, room noise still passes a few frames
        self._vad = webrtcvad.Vad(aggressiveness)

    def keep_speech(self, audio: np.ndarray) -> np.ndarray:
        pcm = (np.clip(audio, -1, 1) * 32767).astype(np.int16)
        n = len(pcm) // FRAME
        speech = np.array(
            [self._vad.is_speech(pcm[i * FRAME : (i + 1) * FRAME].tobytes(), SAMPLE_RATE) for i in range(n)], bool
        )
        if speech.sum() * FRAME < MIN_SPEECH_SECONDS * SAMPLE_RATE:  # a few stray noise frames, not a phrase
            return np.zeros(0, np.float32)
        keep = np.convolve(speech, np.ones(2 * PAD + 1), "same") > 0  # each voiced frame and PAD frames around it
        return audio[: n * FRAME].reshape(n, FRAME)[keep].ravel()
