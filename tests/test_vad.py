import numpy as np

from dictate.adapters.vad import WebRtcVad
from dictate.domain import SAMPLE_RATE


def test_silence_is_dropped():
    assert len(WebRtcVad().keep_speech(np.zeros(2 * SAMPLE_RATE, np.float32))) == 0


def test_too_short_input_is_dropped():
    assert len(WebRtcVad().keep_speech(np.zeros(100, np.float32))) == 0
