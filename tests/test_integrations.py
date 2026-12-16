import os

from dictate.integrations import PLUGIN, SKILL, install_plugin, install_skill


def test_plugin_is_copied_executable_and_replaces_a_link(tmp_path):
    (tmp_path / PLUGIN).symlink_to(tmp_path / "gone.sh")  # stale link from an older install

    target = install_plugin(tmp_path)

    assert not target.is_symlink()
    assert os.access(target, os.X_OK)
    assert "dictate status" in target.read_text()


def test_skill_is_copied_and_replaces_an_older_copy(tmp_path):
    old = tmp_path / SKILL
    old.mkdir()
    (old / "stale.md").write_text("old")

    target = install_skill(tmp_path)

    assert (target / "SKILL.md").read_text().startswith("---\nname: dictate")
    assert not (target / "stale.md").exists()


def test_skill_folder_is_created(tmp_path):
    assert (install_skill(tmp_path / "skills") / "SKILL.md").exists()
