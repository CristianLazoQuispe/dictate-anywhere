"""Pure rules of dictation: no audio, no keyboard, no model. Everything here is testable without hardware."""

from dictate.domain.audio import MIN_SPEECH_SECONDS, SAMPLE_RATE
from dictate.domain.state import State
from dictate.domain.trigger import Action, PushToTalk

__all__ = ["MIN_SPEECH_SECONDS", "SAMPLE_RATE", "Action", "PushToTalk", "State"]
