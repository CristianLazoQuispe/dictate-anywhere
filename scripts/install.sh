#!/usr/bin/env bash
# Install dictate from this checkout: the CLI, the Whisper model, the SwiftBar plugin and the Claude Code skill.
# Usage: scripts/install.sh            (safe to run again to upgrade)
set -euo pipefail

repo=$(cd "$(dirname "$0")/.." && pwd)

[[ $(uname -s) == Darwin && $(uname -m) == arm64 ]] || { echo "dictate needs macOS on Apple Silicon" >&2; exit 1; }
command -v uv >/dev/null || { echo "uv is required: https://docs.astral.sh/uv/getting-started/installation/" >&2; exit 1; }

echo "==> Installing the dictate CLI"
uv tool install --force --reinstall "$repo"
dictate=$(uv tool dir --bin)/dictate

echo "==> Downloading the Whisper model (about 1.5 GB, once)"
"$dictate" download

if [[ -n $(defaults read com.ameba.SwiftBar PluginDirectory 2>/dev/null) ]]; then
  echo "==> Adding the menu bar icon"
  "$dictate" bar-on
else
  echo "==> SwiftBar not set up; for a menu bar icon: brew install --cask swiftbar, open it once, then: dictate bar-on"
fi

if [[ -d $HOME/.claude ]]; then
  echo "==> Installing the Claude Code skill"
  "$dictate" skill-install
fi

cat <<EOF

Done. Start it with:  dictate on

The first time, macOS asks for Microphone access. Then add Accessibility and Input Monitoring for this Python
in System Settings → Privacy & Security (use ⌘⇧G and paste the path):

  $(uv tool dir)/dictate-anywhere/bin/python

and restart:  dictate off && dictate on
EOF
