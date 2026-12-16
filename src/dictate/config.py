import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

ENV_PREFIX = "DICTATE_"


@dataclass(frozen=True)
class Settings:
    """Configuration, read from `DICTATE_*` environment variables."""

    model: str = "mlx-community/whisper-large-v3-turbo"
    prompt: str | None = None  # biases spelling and language, e.g. "I work with Kubernetes, PyTorch and SageMaker."
    language: str | None = None  # e.g. "es"; None detects the language per phrase
    home: Path = Path.home() / ".cache/dictate"

    @classmethod
    def from_env(cls, env: Mapping[str, str] = os.environ) -> "Settings":
        defaults = cls()
        return cls(
            model=env.get("DICTATE_MODEL") or defaults.model,
            prompt=env.get("DICTATE_PROMPT") or None,
            language=env.get("DICTATE_LANGUAGE") or None,
            home=Path(env["DICTATE_HOME"]).expanduser() if env.get("DICTATE_HOME") else defaults.home,
        )

    @property
    def state_file(self) -> Path:
        return self.home / "state"

    @property
    def log_file(self) -> Path:
        return self.home / "log"
