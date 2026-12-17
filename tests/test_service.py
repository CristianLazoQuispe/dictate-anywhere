import sys

from dictate import service


def test_uv_tool_install_runs_through_uv(tmp_path, monkeypatch):
    (tmp_path / "uv-receipt.toml").write_text("[tool]\n")
    monkeypatch.setattr(sys, "prefix", str(tmp_path))
    monkeypatch.setattr(service.shutil, "which", lambda *a, **k: "/bin/uv")

    assert service.launch_command() == [
        "/bin/uv",
        "tool",
        "run",
        "--offline",
        "--from",
        "dictate-anywhere",
        "dictate",
        "run",
    ]


def test_other_installs_run_their_python(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "prefix", str(tmp_path))  # no uv receipt: pip, a venv or the repo
    monkeypatch.setattr(service.shutil, "which", lambda *a, **k: "/bin/uv")

    assert service.launch_command() == [sys.executable, "-m", "dictate", "run"]


def test_without_uv_it_runs_python(tmp_path, monkeypatch):
    (tmp_path / "uv-receipt.toml").write_text("[tool]\n")
    monkeypatch.setattr(sys, "prefix", str(tmp_path))
    monkeypatch.setattr(service.shutil, "which", lambda *a, **k: None)

    assert service.launch_command() == [sys.executable, "-m", "dictate", "run"]
