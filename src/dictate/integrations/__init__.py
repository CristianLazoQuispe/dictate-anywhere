"""Optional extras shipped inside the package: the SwiftBar menu bar plugin and the Claude Code skill."""

import shutil
import subprocess
from importlib.resources import as_file, files
from pathlib import Path

PLUGIN = "dictate.1s.sh"
SKILL = "dictate"
_here = files(__name__)


def swiftbar_plugin_dir() -> Path | None:
    """The folder SwiftBar loads plugins from, or None if SwiftBar has not been set up yet."""
    found = subprocess.run(
        ["defaults", "read", "com.ameba.SwiftBar", "PluginDirectory"], capture_output=True, text=True
    )
    folder = found.stdout.strip()
    return Path(folder).expanduser() if found.returncode == 0 and folder else None


def install_plugin(plugin_dir: Path) -> Path:
    """Copy the menu bar plugin into SwiftBar's plugin folder; replaces an older copy or link."""
    target = plugin_dir / PLUGIN
    target.unlink(missing_ok=True)
    with as_file(_here / "swiftbar" / PLUGIN) as source:
        shutil.copyfile(source, target)
    target.chmod(0o755)
    return target


def install_skill(skills_dir: Path) -> Path:
    """Copy the Claude Code skill into a skills folder (e.g. ~/.claude/skills); replaces an older copy or link."""
    target = skills_dir / SKILL
    if target.is_symlink() or target.is_file():
        target.unlink()
    elif target.exists():
        shutil.rmtree(target)
    skills_dir.mkdir(parents=True, exist_ok=True)
    with as_file(_here / "claude-code" / SKILL) as source:
        shutil.copytree(source, target)
    return target
