# Troubleshooting

Start with the status line and the log:

```bash
dictate status
tail -n 50 ~/.cache/dictate/log
```

| Symptom | Cause | Fix |
|---|---|---|
| `This process is not trusted!` in the log; Control does nothing | Accessibility / Input Monitoring missing for `uv` (or for dictate's Python if not installed with uv) | Grant both (see [Installation](installation.md#permissions)), then `dictate off && dictate on` |
| Status shows recording, but nothing is typed | Microphone permission missing, or the wrong input device | Grant Microphone; pick the input in System Settings → Sound |
| `dictate on` says *starting* and never *ready* | Model not downloaded, or still loading | `dictate download`, then `dictate off && dictate on` |
| Permissions were granted but it still fails | They are read only at start | `dictate off && dictate on`; if it persists, remove and add `uv` again |
| Names and jargon come out misspelled | Whisper has not seen those words | Set `DICTATE_PROMPT` ([Configuration](configuration.md#vocabulary-prompt)) |
| A phrase comes out in the wrong language | Per-phrase language detection | Set `DICTATE_LANGUAGE` |
| Ctrl+C or another shortcut started a recording | It did, for a moment: Control with another key cancels it | Nothing to do: nothing is typed |
| Text is typed twice | Two copies are running (agent plus `dictate run`) | `dictate off`, close the extra terminal |

To see errors live, stop the agent and run in the foreground:

```bash
dictate off && dictate run
```
