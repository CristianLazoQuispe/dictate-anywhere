<div align="center">

# 🎙️ dictate-anywhere

### Voice input for everything on your Mac

**Hold <kbd>Control</kbd>, speak, release.** Your words appear at the cursor, in any app.<br/>
Whisper runs locally on Apple Silicon: private, offline and free.

[![CI](https://github.com/CristianLazoQuispe/dictate-anywhere/actions/workflows/ci.yml/badge.svg)](https://github.com/CristianLazoQuispe/dictate-anywhere/actions/workflows/ci.yml)
![macOS](https://img.shields.io/badge/macOS-Apple%20Silicon-000000?logo=apple&logoColor=white)
![Python](https://img.shields.io/badge/python-3.12%2B-3776AB?logo=python&logoColor=white)
![Whisper](https://img.shields.io/badge/Whisper-large--v3--turbo-412991)
![Offline](https://img.shields.io/badge/audio-never%20leaves%20your%20Mac-2ea44f)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/LICENSE)

[Quick start](#-quick-start) · [How it works](#-how-it-works) · [Use](#-use) · [Docs](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/README.md)

</div>

---

## ✨ One key, every app

```mermaid
flowchart TB
    YOU(["🗣️ Hold Control and speak"]) --> DICTATE{{"🎙️ dictate-anywhere"}}
    DICTATE --> AGENTS["🤖 Coding agents"]
    DICTATE --> NOTES["📝 Notes"]
    DICTATE --> STUDY["📚 Studying"]
    DICTATE --> CHAT["💬 Chat & email"]

    classDef you fill:#fde68a,stroke:#b45309,color:#1f2937
    classDef core fill:#c7d2fe,stroke:#4338ca,color:#1f2937,stroke-width:2px
    classDef app fill:#d1fae5,stroke:#047857,color:#1f2937
    class YOU you
    class DICTATE core
    class AGENTS,NOTES,STUDY,CHAT app
```

Speaking is about three times faster than typing, and a prompt to an AI agent is mostly prose. `dictate-anywhere`
doesn't plug into any app: it **types into it**. So it works with every editor, agent, model and provider.

| | |
|---|---|
| 🤖 **Coding agents** | Claude Code, Cursor, Codex: explain the change out loud instead of typing a long prompt |
| 📝 **Notes** | Obsidian, Notion, Apple Notes: capture ideas, meeting notes and to-dos as you think them |
| 📚 **Studying** | Explain a chapter back in your own words; the transcript is your summary |
| 💬 **Chat & email** | Slack, mail, the browser: reply and write without the keyboard |

## 🚀 Quick start

```bash
git clone https://github.com/CristianLazoQuispe/dictate-anywhere.git
cd dictate-anywhere
scripts/install.sh   # CLI + Whisper model + menu bar icon + Claude Code skill
dictate on
```

Or from PyPI: `uv tool install dictate-anywhere && dictate download && dictate on`, then `dictate bar-on` for the
menu bar icon and `dictate skill-install` for the Claude Code skill.

Grant **Microphone**, **Accessibility** and **Input Monitoring** to the Python the installer prints, then
`dictate off && dictate on`. Details in [Installation](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/installation.md).

> **Requires** macOS on Apple Silicon (M1 or newer), [uv](https://docs.astral.sh/uv/) and ~1.5 GB for the model.
> [SwiftBar](https://swiftbar.app) is optional, for the menu bar icon.

## ⚙️ How it works

```mermaid
flowchart LR
    A["⌨️ Control<br/>held"] --> B["🎤 Microphone<br/>16 kHz"]
    B --> C["🔇 Voice filter<br/>drops silence"]
    C --> D["🧠 Whisper<br/>MLX · GPU"]
    D --> E["📋 ⌘V<br/>at your cursor"]

    classDef step fill:#e0e7ff,stroke:#4338ca,color:#1f2937
    classDef out fill:#d1fae5,stroke:#047857,color:#1f2937,stroke-width:2px
    class A,B,C,D step
    class E out
```

| | |
|---|---|
| 🔒 **Private and offline** | [`whisper-large-v3-turbo`](https://huggingface.co/mlx-community/whisper-large-v3-turbo) on your GPU through [MLX], about 1–2 s per phrase |
| 🙌 **Hands-free mode** | Double-tap <kbd>Control</kbd>, talk as long as you want, tap once to stop |
| 🧹 **No invented text** | A voice filter removes silence first, so a stray tap never types *"Thanks for watching!"* |
| 🔁 **Always there** | Runs as a background agent: starts at login, restarts if it dies |
| 🌍 **Multilingual** | Detects the language per phrase, or pin one; teach it your jargon with a prompt |
| 🧩 **Agent skill** | A Claude Code skill to start, stop and troubleshoot it by just asking |

Built with a clean **hexagonal architecture**. See [Architecture](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/architecture.md).

## 🎛️ Use

| To | Do |
|---|---|
| Dictate a phrase | Hold <kbd>Control</kbd> → speak → release |
| Dictate hands-free | Double-tap <kbd>Control</kbd> → speak → tap <kbd>Control</kbd> |
| Use Ctrl+C, Ctrl+R, … | As usual: Control with another key cancels the recording |

```bash
dictate on       # start the background agent (or just: dictate)
dictate off      # stop it until the next `on`
dictate status   # off, or on: loading · idle · recording · transcribing
dictate watch    # the same, live
dictate run      # foreground, in this terminal
```

The menu bar shows ⚫ off · ⚪ ready · 🔴 recording · 🟡 transcribing. Text is pasted with a trailing space and is
**not** sent: press Enter yourself.

## 📚 Documentation

Start at the **[docs index](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/README.md)**, or jump straight in:

| Guide | |
|---|---|
| [Installation](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/installation.md) | Install, permissions, upgrade, uninstall |
| [Usage](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/usage.md) | Controls, commands, workflows, menu bar, agent skill |
| [Configuration](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/configuration.md) | Model, language, vocabulary prompt |
| [Architecture](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/architecture.md) | Ports and adapters, how a phrase flows, design decisions |
| [Troubleshooting](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/troubleshooting.md) | Common problems and their fixes |
| [Contributing](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/docs/contributing.md) | Branches, development setup, tests |

## 🤝 Contributing

Contributions are very welcome, from a typo fix to a Linux port. The hexagonal design means most ideas are a single
new adapter: a different hotkey, another speech model, another operating system.

- 💬 Questions, ideas and *show and tell* go to [Discussions](https://github.com/CristianLazoQuispe/dictate-anywhere/discussions)
- 🐛 Bugs and feature requests go to [Issues](https://github.com/CristianLazoQuispe/dictate-anywhere/issues/new/choose)
- 🌱 New here? Look for [`good first issue`](https://github.com/CristianLazoQuispe/dictate-anywhere/labels/good%20first%20issue)

Read [CONTRIBUTING.md](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/CONTRIBUTING.md) to get started. If dictate-anywhere saves you typing, a ⭐ helps others find
it.

## 📄 License

[MIT](https://github.com/CristianLazoQuispe/dictate-anywhere/blob/main/LICENSE) © Cristian Lazo Quispe

[MLX]: https://github.com/ml-explore/mlx
