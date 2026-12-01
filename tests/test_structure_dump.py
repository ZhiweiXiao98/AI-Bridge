"""文件清单从指定 Git 检出生成，并保留手工导航。"""

import subprocess

from tools.smart_update_structure import generate_structure


def test_structure_dump_preserves_navigation_and_excludes_untracked_files(tmp_path, monkeypatch):
    root = tmp_path / "checkout"
    docs = root / "docs"
    docs.mkdir(parents=True)
    navigation = docs / "PROJECT_STRUCTURE.md"
    navigation.write_text("手工导航", encoding="utf-8")
    (root / "server.py").write_text("pass\n", encoding="utf-8")
    (root / "user_data.db").write_bytes(b"local fixture")
    subprocess.run(["git", "init", "-q"], cwd=root, check=True)
    subprocess.run(["git", "add", "--", "server.py", "docs/PROJECT_STRUCTURE.md"], cwd=root, check=True)
    monkeypatch.chdir(tmp_path)

    output = generate_structure(root)
    first = output.read_text(encoding="utf-8")
    assert output == docs / "PROJECT_STRUCTURE_DUMP.md"
    assert generate_structure(root).read_text(encoding="utf-8") == first
    assert "`server.py`" in first
    assert "user_data.db" not in first
    assert navigation.read_text(encoding="utf-8") == "手工导航"
