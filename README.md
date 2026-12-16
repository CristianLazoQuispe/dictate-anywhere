# dictate-anywhere

**Voice input for everything on your Mac.** Hold <kbd>Control</kbd>, speak, release: the text appears at your cursor,
in any app. Talk to your coding agent, take notes, study, write messages. Whisper runs locally on Apple Silicon, so
your audio never leaves the machine and there is nothing to pay for.

```text
hold Control ──► speak ──► release ──► "text pasted where your cursor is "
```

## Why

Speaking is about three times faster than typing, and a prompt to an AI agent is mostly prose. `dictate-anywhere`
gives you one global key for voice, whatever is in front of you:

| Where | What you do |
|---|---|
| **Coding agents**: Claude Code, Cursor, Codex, Copilot Chat, Aider | Describe the change out loud instead of typing a long prompt (*vibe coding*) |
| **Notes**: Obsidian, Notion, Apple Notes | Capture ideas, meeting notes and to-dos as you think them |
| **Studying** | Summarize a chapter in your own words, explain a concept back, write flashcards |
| **Everything else**: Slack, email, docs, the browser | Reply and write without the keyboard |

It works with every model and provider, because it does not plug into the app: it types into it.

## Features

- **Any app**: if it takes ⌘V, it takes dictation.
- **Private and offline**: [`whisper-large-v3-turbo`](https://huggingface.co/mlx-community/whisper-large-v3-turbo)
  on the GPU through [MLX], about 1–2 s per phrase.
- **Hands-free mode**: double-tap <kbd>Control</kbd>, talk as long as you want, tap once to stop.
- **No hallucinated text**: a voice filter drops silence before Whisper sees it, so a stray tap never types
  "Thanks for watching!".
- **Always there**: runs as a launchd agent (starts at login, restarts if it dies), with an optional menu bar icon.
- **Multilingual**: detects the language per phrase, or pin one; teach it your jargon with a vocabulary prompt.
- **Agent skill included**: a Claude Code skill to start, stop and troubleshoot it by asking.

## Requirements

- macOS on Apple Silicon (M1 or newer)
- [uv](https://docs.astral.sh/uv/)
- About 1.5 GB of disk for the model
- Optional: [SwiftBar](https://swiftbar.app) for the menu bar icon

## Quick start

```bash
git clone https://github.com/CristianLazoQuispe/dictate-anywhere.git
cd dictate-anywhere
scripts/install.sh   # CLI + model + menu bar plugin + Claude Code skill
dictate on
```

Then grant **Microphone**, **Accessibility** and **Input Monitoring** to the Python the installer prints, and run
`dictate off && dictate on`. See [Installation](docs/installation.md).

## Use

| To | Do |
|---|---|
| Dictate a phrase | Hold <kbd>Control</kbd>, speak, release |
| Dictate hands-free | Double-tap <kbd>Control</kbd>, speak, tap <kbd>Control</kbd> to stop |
| Use Ctrl+C, Ctrl+R, … | As usual: Control with another key cancels the recording |

```bash
dictate on       # start the background agent (also: just `dictate`)
dictate off      # stop it until the next `on`
dictate status   # off, or on and loading / idle / recording / transcribing
dictate watch    # the same, live
dictate run      # foreground, in this terminal
```

The text is pasted with a trailing space and is not sent: press Enter yourself.

## Documentation

| | |
|---|---|
| [Installation](docs/installation.md) | Install, permissions, upgrade, uninstall |
| [Usage](docs/usage.md) | Controls, commands, menu bar, agent skill |
| [Configuration](docs/configuration.md) | Model, language, vocabulary prompt |
| [Architecture](docs/architecture.md) | Hexagonal layout, ports and adapters, how a phrase flows |
| [Troubleshooting](docs/troubleshooting.md) | Common problems and their fixes |
| [Contributing](docs/contributing.md) | Branches, development setup, tests |

## License

[MIT](LICENSE)

[MLX]: https://github.com/ml-explore/mlx
