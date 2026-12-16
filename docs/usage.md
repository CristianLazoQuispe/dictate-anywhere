# Usage

## Controls

| To | Do |
|---|---|
| Dictate a phrase | Hold <kbd>Control</kbd>, speak, release |
| Dictate hands-free | Double-tap <kbd>Control</kbd>, speak, tap <kbd>Control</kbd> once to stop |
| Use a shortcut (Ctrl+C, Ctrl+R, …) | As usual: Control with another key cancels the recording |

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Recording: press Control
    Recording --> Transcribing: release after ≥ 0.3 s
    Recording --> Idle: Control + another key
    Recording --> Idle: quick tap (< 0.3 s)
    Idle --> HandsFree: second quick tap within 0.4 s
    HandsFree --> Transcribing: tap Control
    Transcribing --> Idle: text pasted at the cursor
```

- The text is pasted with a trailing space and is **not** sent: press Enter yourself.
- Your clipboard is restored after the paste (text only: an image on the clipboard is lost).
- A press shorter than 0.3 s, or one with less than 0.3 s of actual speech, types nothing.

## Workflows

- **Vibe coding.** Focus your agent's prompt (Claude Code, Cursor, Codex…), double-tap <kbd>Control</kbd> and explain
  the change as you would to a colleague; tap to stop, read it, press Enter. Add your stack's words to the
  [vocabulary prompt](configuration.md#vocabulary-prompt) so names come out right.
- **Notes.** Keep a note open and hold <kbd>Control</kbd> for each thought; every phrase lands where the cursor is.
- **Studying.** After a section, explain it out loud in hands-free mode; the transcript is your summary, and gaps in
  it are what to review.

## Commands

| Command | What it does |
|---|---|
| `dictate` / `dictate on` | Start the background agent and wait until the model is loaded |
| `dictate off` | Stop it; it stays off across logins until the next `on` |
| `dictate status` | One line: off, or on and loading, idle, recording, recording hands-free or transcribing |
| `dictate watch` | `status`, repainted live; Ctrl+C to leave |
| `dictate run` | Run in the foreground, in this terminal (stop the agent first) |
| `dictate download` | Download the model; needed once per machine |
| `dictate bar-on` | Add the menu bar icon to SwiftBar and open it |
| `dictate bar-off` | Close the SwiftBar menu bar app; dictate keeps running |
| `dictate skill-install` | Install the Claude Code skill into `~/.claude/skills/dictate` |

Logs go to `~/.cache/dictate/log`; the current state, to `~/.cache/dictate/state`.

## Menu bar

With SwiftBar and `dictate bar-on` (see [Installation](installation.md)), the menu bar shows the icon followed by
`dictate` (for example `⚪ dictate`):

| Icon | Meaning |
|---|---|
| ⚫ | Off |
| ⚪ | Idle, ready |
| 🔴 | Recording |
| 🟡 | Loading the model or transcribing |

Its menu has **Start** / **Stop**.

## Agent skill

`src/dictate/integrations/claude-code/dictate/SKILL.md` teaches Claude Code (and any agent that reads `SKILL.md`
skills) to start, stop, check and troubleshoot dictate. `dictate skill-install` (or the installer) copies it into
`~/.claude/skills/dictate`; then ask things like
*"turn on dictation"* or *"dictation is not typing anything"*.
