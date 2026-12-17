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
3. Adds the menu bar icon with `dictate bar-on`, if [SwiftBar](https://swiftbar.app) is set up.
4. Installs the Claude Code skill with `dictate skill-install`, if `~/.claude` exists.

Run it again to upgrade after a `git pull`.

## From PyPI

```bash
uv tool install dictate-anywhere
dictate download
dictate on
dictate bar-on          # optional: menu bar icon (needs SwiftBar, see below)
dictate skill-install   # optional: Claude Code skill
```

Upgrade with `uv tool upgrade dictate-anywhere`. To install the latest unreleased code, use
`uv tool install git+https://github.com/CristianLazoQuispe/dictate-anywhere.git` instead.

## Permissions

macOS asks for these once. They belong to the program launchd starts, not to your terminal, because dictate runs as
a background agent. With a `uv tool install` (the installer and PyPI instructions) that program is `uv`:

| Permission | Why |
|---|---|
| Microphone | Record while <kbd>Control</kbd> is held |
| Accessibility | Press ⌘V to paste the text |
| Input Monitoring | See <kbd>Control</kbd> presses in any app |

macOS shows the Microphone prompt itself. For the other two, open **System Settings → Privacy & Security** and add
`uv`, usually `~/.local/bin/uv` (`which uv` prints it; ⌘⇧G in the file picker lets you paste the path). If `uv` is
already in both lists, there is nothing to do. Permissions are read when the process starts, so restart after
granting them:

```bash
dictate off && dictate on
```

> Installed some other way (pip in a virtual environment, for example), the agent runs that environment's Python, and
> that Python is what you add.

## Menu bar icon (optional)

```bash
brew install --cask swiftbar
open -a SwiftBar     # once: choose a folder for plugins
dictate bar-on
```

Run `dictate bar-on` again after upgrading to refresh the plugin.

## Uninstall

```bash
dictate off
rm ~/Library/LaunchAgents/io.github.cristianlazoquispe.dictate.plist
uv tool uninstall dictate-anywhere
rm -rf ~/.cache/dictate ~/.cache/huggingface/hub/models--mlx-community--whisper-large-v3-turbo
```
