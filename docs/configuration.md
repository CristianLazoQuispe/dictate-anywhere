# Configuration

Dictate reads `DICTATE_*` environment variables. Set them in your shell profile (`~/.zshrc`) and restart the agent:
`dictate on` copies every `DICTATE_*` variable of the current shell into the launchd agent.

```bash
dictate off && dictate on
```

| Variable | Default | What it does |
|---|---|---|
| `DICTATE_MODEL` | `mlx-community/whisper-large-v3-turbo` | Any MLX Whisper model on Hugging Face. Run `dictate download` after changing it |
| `DICTATE_LANGUAGE` | detected per phrase | Pin a language (`es`, `en`, `pt`, …) |
| `DICTATE_PROMPT` | none | A sentence that biases spelling and language (see below) |
| `DICTATE_HOME` | `~/.cache/dictate` | Where the log and the state file go |

## Vocabulary prompt

Whisper spells names and jargon better when it has seen them. Write one natural sentence, in the language you
usually dictate in, that uses those words:

```bash
export DICTATE_PROMPT="I work on Kubernetes, PyTorch and FastAPI; I review pull requests on GitHub and write notes in Obsidian."
```

The prompt also nudges the language: a Spanish sentence makes Spanish transcriptions more likely when the language is
not pinned.

## Choosing a model

| Model | Size | Notes |
|---|---|---|
| `mlx-community/whisper-large-v3-turbo` | ~1.5 GB | Default: best accuracy for its speed |
| `mlx-community/whisper-large-v3-mlx` | ~3 GB | Slightly more accurate, about twice as slow |
| `mlx-community/whisper-small-mlx` | ~0.5 GB | For 8 GB Macs; less accurate |

## Language behaviour

Whisper detects one language per phrase. Mixing a few English words into Spanish is fine, but a phrase can come out
in the wrong language (translated). If that happens often, set `DICTATE_LANGUAGE`.
