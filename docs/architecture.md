# Architecture

Dictate follows a **hexagonal (ports and adapters)** layout. The rules of dictation do not know about microphones,
keyboards or Whisper; they talk to small interfaces (ports), and macOS-specific code (adapters) plugs into them. That
keeps the core testable without hardware, and makes it cheap to swap a piece (another model, another hotkey, another
OS).

```mermaid
flowchart LR
    subgraph driving["Driving adapters"]
        KEY["control_key<br/><i>pynput global hotkey</i>"]
        CLI["cli<br/><i>dictate on/off/status/run</i>"]
    end

    subgraph core["Core"]
        direction TB
        APP["application.Dictation<br/><i>use case</i>"]
        DOM["domain.PushToTalk<br/><i>hold · double-tap · cancel rules</i>"]
        APP --> DOM
    end

    subgraph driven["Driven adapters"]
        MIC["microphone<br/><i>sounddevice</i>"]
        VAD["vad<br/><i>webrtcvad</i>"]
        WHI["whisper<br/><i>mlx-whisper</i>"]
        CLIP["clipboard<br/><i>pbcopy + ⌘V</i>"]
        STATE["state_file<br/><i>~/.cache/dictate/state</i>"]
    end

    KEY -- "key events" --> APP
    CLI -- "run" --> BOOT["bootstrap<br/><i>composition root</i>"]
    BOOT -. wires .-> APP
    APP -- "Recorder" --> MIC
    APP -- "SpeechFilter" --> VAD
    APP -- "Transcriber" --> WHI
    APP -- "TextOutput" --> CLIP
    APP -- "StatusReporter" --> STATE
    CLI -- "status" --> STATE
    CLI -- "on / off" --> LD["service<br/><i>launchd agent</i>"]
```

## Layers

| Layer | Path | Depends on | Holds |
|---|---|---|---|
| Domain | `src/dictate/domain/` | nothing | `PushToTalk` state machine, `State`, audio constants |
| Application | `src/dictate/application/` | domain | `Dictation` use case and the ports (`typing.Protocol`) |
| Adapters | `src/dictate/adapters/` | application, domain, third-party libraries | One class per port, plus the hotkey listener |
| Composition root | `src/dictate/bootstrap.py` | everything | Builds the adapters and wires them into `Dictation` |
| Entry points | `src/dictate/cli.py`, `src/dictate/service.py` | config, bootstrap | Command line and launchd agent management |
| Extras | `src/dictate/integrations/` | standard library | Menu bar plugin and Claude Code skill shipped in the package, and their installers |

Dependencies point inwards only: nothing in `domain` or `application` imports an adapter or an audio, ML or keyboard
library.

## Ports

| Port | Adapter | Responsibility |
|---|---|---|
| `Recorder` | `Microphone` | Keep 16 kHz mono audio between `start()` and `stop()` |
| `SpeechFilter` | `WebRtcVad` | Return only the voiced parts of the audio |
| `Transcriber` | `MlxWhisper` | Audio to text; `warm_up()` loads the model at start |
| `TextOutput` | `ClipboardPaste` | Put the text at the cursor of the focused app |
| `StatusReporter` | `StateFile` | Publish the current `State` for `dictate status` and the menu bar |

## A phrase, end to end

```mermaid
sequenceDiagram
    actor U as You
    participant K as control_key
    participant D as Dictation
    participant P as PushToTalk
    participant M as Microphone
    participant V as WebRtcVad
    participant W as MlxWhisper
    participant C as ClipboardPaste

    U->>K: press Control
    K->>D: trigger_pressed()
    D->>P: press(now) → START
    D->>M: start()
    U->>K: release Control (after speaking)
    K->>D: trigger_released()
    D->>P: release(now) → FINISH
    D->>M: stop() → audio
    D->>V: keep_speech(audio)
    V-->>D: voiced audio (or empty → back to idle)
    D->>W: transcribe(voiced audio)
    W-->>D: "text"
    D->>C: insert("text ")
    C->>U: ⌘V into the focused app
```

## Design decisions

- **Voice filter before Whisper.** Whisper turns silence and room noise into invented text ("Thanks for watching!")
  and its own confidence scores do not flag it. `webrtcvad` (strictest level) keeps voiced 30 ms frames plus 300 ms
  around each; under 0.3 s of speech, nothing is transcribed.
- **Clipboard paste, not typing.** Typing key by key drops spaces in some terminals; ⌘V is instant and reliable. The
  previous clipboard text is restored.
- **Control, not Option.** A double Option tap is already taken by other apps.
- **Model loaded at start.** `warm_up()` runs a second of silence through Whisper, so the first phrase is as fast as
  the rest.
- **Offline by default.** `HF_HUB_OFFLINE=1` avoids a network check on every start; `dictate download` fetches the
  model once.
- **launchd, not a terminal.** The agent survives closing terminals and editors, restarts if it dies and starts at
  login. State goes to a file, so `status` and the menu bar plugin read it without talking to the process.
- **`condition_on_previous_text=False`.** Long hands-free dictations do not loop repeating an earlier segment.
