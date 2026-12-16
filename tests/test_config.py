from pathlib import Path

from dictate.config import Settings


def test_defaults():
    s = Settings.from_env({})
    assert s.model == "mlx-community/whisper-large-v3-turbo"
    assert s.prompt is None and s.language is None
    assert s.state_file == Path.home() / ".cache/dictate/state"


def test_env_overrides():
    s = Settings.from_env(
        {"DICTATE_MODEL": "m", "DICTATE_PROMPT": "p", "DICTATE_LANGUAGE": "es", "DICTATE_HOME": "/tmp/d"}
    )
    assert (s.model, s.prompt, s.language, s.log_file) == ("m", "p", "es", Path("/tmp/d/log"))
