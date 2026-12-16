"""Composition root: the only place that knows every adapter."""

import logging

from dictate.adapters.clipboard import ClipboardPaste
from dictate.adapters.control_key import listen
from dictate.adapters.microphone import Microphone
from dictate.adapters.state_file import StateFile
from dictate.adapters.vad import WebRtcVad
from dictate.adapters.whisper import MlxWhisper
from dictate.application import Dictation
from dictate.config import Settings


def run(settings: Settings) -> None:
    """Run dictation in the foreground until Ctrl+C."""
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    status = StateFile(settings.state_file)
    microphone = Microphone()
    dictation = Dictation(
        recorder=microphone,
        speech_filter=WebRtcVad(),
        transcriber=MlxWhisper(settings.model, settings.prompt, settings.language),
        output=ClipboardPaste(),
        status=status,
    )
    try:
        dictation.start()  # loads the model before the microphone opens
        with microphone:
            print("ready: hold Control to dictate, or double-tap Control and tap again to stop; Ctrl+C to quit")
            listen(dictation)
    except KeyboardInterrupt:  # Ctrl+C is how it is stopped, not an error
        print("\nstopped")
    finally:
        status.clear()
