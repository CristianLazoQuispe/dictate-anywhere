import logging
import time
from collections.abc import Callable

from dictate.application.ports import Recorder, SpeechFilter, StatusReporter, TextOutput, Transcriber
from dictate.domain import MIN_SPEECH_SECONDS, SAMPLE_RATE, Action, PushToTalk, State

log = logging.getLogger(__name__)


class Dictation:
    """The use case: key events in, text at the cursor out. Driven by a hotkey adapter."""

    def __init__(
        self,
        recorder: Recorder,
        speech_filter: SpeechFilter,
        transcriber: Transcriber,
        output: TextOutput,
        status: StatusReporter,
        trigger: PushToTalk | None = None,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self._recorder = recorder
        self._filter = speech_filter
        self._transcriber = transcriber
        self._output = output
        self._status = status
        self._trigger = trigger or PushToTalk()
        self._clock = clock

    def start(self) -> None:
        self._status.report(State.LOADING)
        self._transcriber.warm_up()
        self._status.report(State.IDLE)

    def trigger_pressed(self) -> None:
        self._act(self._trigger.press(self._clock()))

    def trigger_released(self) -> None:
        self._act(self._trigger.release(self._clock()))

    def other_key_pressed(self) -> None:
        self._act(self._trigger.other_key())

    def _act(self, action: Action) -> None:
        match action:
            case Action.START:
                self._recorder.start()
                self._status.report(State.RECORDING)
            case Action.HANDS_FREE:
                self._recorder.start()  # the tap that started it is not speech
                self._status.report(State.HANDS_FREE)
            case Action.CANCEL:
                self._recorder.stop()
                self._status.report(State.IDLE)
            case Action.FINISH:
                self._finish()

    def _finish(self) -> None:
        speech = self._filter.keep_speech(self._recorder.stop())
        if len(speech) < MIN_SPEECH_SECONDS * SAMPLE_RATE:  # a stray tap, or only silence and noise
            self._status.report(State.IDLE)
            return
        self._status.report(State.TRANSCRIBING)
        try:
            text = self._transcriber.transcribe(speech)
            log.info("→ %s", text)
            if text:
                self._output.insert(text + " ")
        finally:
            self._status.report(State.IDLE)
