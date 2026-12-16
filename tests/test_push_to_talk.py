from dictate.domain import Action, PushToTalk


def test_hold_and_release_finishes():
    ptt = PushToTalk()
    assert ptt.press(0.0) is Action.START
    assert ptt.release(1.0) is Action.FINISH
    assert not ptt.recording


def test_short_tap_cancels():
    ptt = PushToTalk()
    ptt.press(0.0)
    assert ptt.release(0.1) is Action.CANCEL
    assert not ptt.recording


def test_double_tap_starts_hands_free_and_next_tap_finishes():
    ptt = PushToTalk()
    ptt.press(0.0)
    ptt.release(0.1)
    assert ptt.press(0.2) is Action.START
    assert ptt.release(0.3) is Action.HANDS_FREE
    assert ptt.hands_free
    assert ptt.other_key() is Action.NONE  # typing while hands-free keeps recording
    assert ptt.press(5.0) is Action.NONE
    assert ptt.release(5.05) is Action.FINISH
    assert not ptt.recording and not ptt.hands_free


def test_slow_second_tap_is_not_a_double_tap():
    ptt = PushToTalk()
    ptt.press(0.0)
    ptt.release(0.1)
    ptt.press(1.0)
    assert ptt.release(1.1) is Action.CANCEL


def test_shortcut_cancels_recording():
    ptt = PushToTalk()
    ptt.press(0.0)
    assert ptt.other_key() is Action.CANCEL
    assert ptt.release(1.0) is Action.NONE


def test_other_key_when_idle_does_nothing():
    assert PushToTalk().other_key() is Action.NONE
