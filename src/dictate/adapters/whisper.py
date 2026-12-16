import os

import numpy as np

from dictate.domain import SAMPLE_RATE


class MlxWhisper:
    """Transcriber: Whisper on the Apple Silicon GPU through MLX, offline once the weights are downloaded."""

    def __init__(self, model: str, prompt: str | None = None, language: str | None = None) -> None:
        os.environ.setdefault("HF_HUB_OFFLINE", "1")  # read at import: no update check on every start
        import mlx_whisper

        self._mlx_whisper = mlx_whisper
        self._model = model
        self._prompt = prompt
        self._language = language

    def warm_up(self) -> None:
        self.transcribe(np.zeros(SAMPLE_RATE, np.float32))

    def transcribe(self, audio: np.ndarray) -> str:
        result = self._mlx_whisper.transcribe(
            audio,
            path_or_hf_repo=self._model,
            initial_prompt=self._prompt,
            language=self._language,
            condition_on_previous_text=False,  # a long dictation does not loop repeating its previous segment
        )
        return result["text"].strip()


def download(model: str) -> str:
    """Fetch the model weights into the Hugging Face cache; return the local path."""
    os.environ["HF_HUB_OFFLINE"] = "0"
    from huggingface_hub import snapshot_download

    return snapshot_download(model)
