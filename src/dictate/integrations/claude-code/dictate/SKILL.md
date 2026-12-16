---
name: dictate
description: Start, stop, check or troubleshoot local voice dictation (the `dictate` CLI, Whisper on this Mac). Use when the user asks to turn dictation or voice input on or off, asks whether it is running, says dictation is not typing, pastes wrong words or the wrong language, or wants to add words to its vocabulary.
---

# dictate

`dictate` is a local push-to-talk dictation agent for macOS. Hold **Control**, speak, release: the text is pasted at
the cursor of the focused app. Double-tap **Control** for hands-free; tap once more to stop. Audio never leaves the
machine.

## Commands

| Goal | Run |
|---|---|
| Is it running, and what is it doing? | `dictate status` |
| Start it (background agent, survives terminals and reboots) | `dictate on` |
| Stop it until the next start | `dictate off` |
| Run it in the foreground to see errors | `dictate off && dictate run` |
| Download the model on a new machine | `dictate download` |

Always run `dictate status` first and report its line as is.

## Troubleshooting

Read the log: `tail -n 50 ~/.cache/dictate/log`.

- `This process is not trusted!` in the log, or keys are ignored: the Python that runs dictate lacks **Accessibility**
  (and **Input Monitoring**). Tell the user to add it in System Settings → Privacy & Security, then run
  `dictate off && dictate on`. Permissions are read only at start. You cannot grant them yourself.
- Nothing is recorded: **Microphone** permission is missing for the same Python.
- Model not found / offline error: run `dictate download`, then `dictate off && dictate on`.
- Wrong spelling of names or jargon: set `DICTATE_PROMPT` in the user's shell profile to a sentence that uses those
  words, then `dictate off && dictate on` (the agent copies `DICTATE_*` variables when it starts).
- Phrases come out in the wrong language: set `DICTATE_LANGUAGE` (e.g. `es`, `en`), then restart.

Never edit the launchd plist by hand; `dictate on` rewrites it.
