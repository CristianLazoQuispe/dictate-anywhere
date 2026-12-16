# Installation

## With the installer

```bash
git clone https://github.com/CristianLazoQuispe/dictate-anywhere.git
cd dictate-anywhere
scripts/install.sh
```

The installer:

1. Installs the `dictate` command with `uv tool install` (into `~/.local/bin`).
2. Downloads the Whisper model into the Hugging Face cache (about 1.5 GB, once).
3. Links the [SwiftBar](https://swiftbar.app) plugin, if SwiftBar is set up.
4. Links the Claude Code skill into `~/.claude/skills/dictate`, if `~/.claude` exists.

Run it again to upgrade after a `git pull`.

## From PyPI

Only the `dictate` command, without the menu bar icon or the Claude Code skill:

```bash
uv tool install dictate-anywhere
dictate download
dictate on
```

Upgrade with `uv tool upgrade dictate-anywhere`. To install the latest unreleased code, use
`uv tool install git+https://github.com/CristianLazoQuispe/dictate-anywhere.git` instead.

## Permissions

macOS asks for these once. They belong to the Python that runs dictate, not to your terminal, because the background
agent is started by launchd:

| Permission | Why |
|---|---|
| Microphone | Record while <kbd>Control</kbd> is held |
| Accessibility | Press ⌘V to paste the text |
| Input Monitoring | See <kbd>Control</kbd> presses in any app |

In **System Settings → Privacy & Security**, add the Python the installer prints, usually
`~/.local/share/uv/tools/dictate-anywhere/bin/python` (⌘⇧G in the file picker lets you paste the path). Permissions
are read when the process starts, so restart after granting them:

```bash
dictate off && dictate on
```

> If `uv` later replaces that Python (a new patch version), macOS sees a new binary and the permissions must be
> granted again.

## Menu bar icon (optional)

```bash
brew install --cask swiftbar
scripts/install.sh   # links the plugin now that SwiftBar has a plugin folder
```

## Uninstall

```bash
dictate off
rm ~/Library/LaunchAgents/io.github.cristianlazoquispe.dictate.plist
uv tool uninstall dictate-anywhere
rm -rf ~/.cache/dictate ~/.cache/huggingface/hub/models--mlx-community--whisper-large-v3-turbo
```
