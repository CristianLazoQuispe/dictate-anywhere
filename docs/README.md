<div align="center">

# 📚 dictate-anywhere docs

Everything about installing, using, tuning and extending **dictate-anywhere**.

[← Back to the project](../README.md)

</div>

---

## 🗺️ Where to go

```mermaid
flowchart TD
    START(["👋 Where are you?"]) --> NEW{"First time?"}
    NEW -- yes --> INSTALL["🛠️ Installation"]
    INSTALL --> USAGE["🎛️ Usage"]
    NEW -- "no, it works" --> TUNE{"Want better results?"}
    TUNE -- yes --> CONFIG["⚙️ Configuration"]
    NEW -- "no, it doesn't work" --> TROUBLE["🩺 Troubleshooting"]
    START --> CODE{"Want to change the code?"}
    CODE --> ARCH["🏛️ Architecture"]
    ARCH --> CONTRIB["🤝 Contributing"]

    click INSTALL "installation.md"
    click USAGE "usage.md"
    click CONFIG "configuration.md"
    click TROUBLE "troubleshooting.md"
    click ARCH "architecture.md"
    click CONTRIB "contributing.md"

    classDef q fill:#fde68a,stroke:#b45309,color:#1f2937
    classDef user fill:#d1fae5,stroke:#047857,color:#1f2937
    classDef dev fill:#e0e7ff,stroke:#4338ca,color:#1f2937
    class START,NEW,TUNE,CODE q
    class INSTALL,USAGE,CONFIG,TROUBLE user
    class ARCH,CONTRIB dev
```

## 👤 For users

| Guide | What's inside |
|---|---|
| 🛠️ [Installation](installation.md) | One-command installer, manual install, the three macOS permissions and why, menu bar icon, upgrade and uninstall |
| 🎛️ [Usage](usage.md) | Controls and their state diagram, workflows for vibe coding, notes and studying, every `dictate` command, menu bar icons, the Claude Code skill |
| ⚙️ [Configuration](configuration.md) | `DICTATE_*` variables, the vocabulary prompt for names and jargon, choosing a model, pinning a language |
| 🩺 [Troubleshooting](troubleshooting.md) | Symptom → cause → fix table: permissions, model download, wrong language, double typing |

## 🧑‍💻 For contributors

| Guide | What's inside |
|---|---|
| 🏛️ [Architecture](architecture.md) | Hexagonal layout, layers and ports, the path of one phrase end to end, and the design decisions behind it |
| 🤝 [Contributing](contributing.md) | `main` ← `develop` ← `experiment` branch flow, Conventional Commits, dev setup, where each kind of change goes |

## ⚡ In one minute

- **What:** a background agent that turns speech into text at your cursor, with Whisper on your Mac's GPU.
- **How:** hold <kbd>Control</kbd> to talk, or double-tap it for hands-free.
- **Commands:** `dictate on` · `off` · `status` · `watch` · `run` · `download`.
- **Files:** log at `~/.cache/dictate/log`, state at `~/.cache/dictate/state`.
- **Config:** `DICTATE_MODEL`, `DICTATE_LANGUAGE`, `DICTATE_PROMPT`, `DICTATE_HOME`.
