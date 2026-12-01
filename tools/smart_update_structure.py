"""为当前 Git 检出生成独立的 Markdown 文件清单。"""

from pathlib import Path
import subprocess


PROJECT_ROOT = Path(__file__).resolve().parents[1]
STRUCTURE_DUMP = Path("docs/PROJECT_STRUCTURE_DUMP.md")


def generate_structure(root: Path = PROJECT_ROOT) -> Path:
    raw_paths = subprocess.check_output(["git", "ls-files", "--cached", "-z"], cwd=root)
    files = sorted({path for path in raw_paths.decode("utf-8").split("\0") if path})
    lines = [
        "# AI-Bridge 文件清单",
        "",
        "由当前 Git 索引生成。模块职责见[项目结构](PROJECT_STRUCTURE.md)。",
        "",
        *(f"- `{path}`" for path in files if path != STRUCTURE_DUMP.as_posix()),
        "",
    ]
    output = root / STRUCTURE_DUMP
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines), encoding="utf-8")
    return output


if __name__ == "__main__":
    print(generate_structure().relative_to(PROJECT_ROOT).as_posix())
