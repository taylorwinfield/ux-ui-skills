import subprocess, sys
from pathlib import Path

BOOT = Path(__file__).parent.parent / "bin" / "bootstrap.py"

def _run(*args):
    return subprocess.run([sys.executable, str(BOOT), *map(str, args)],
                           capture_output=True, text=True)

def test_detect_reports_all_missing_in_empty_repo(tmp_path):
    r = _run("--detect", tmp_path)
    assert r.returncode == 0, r.stderr
    assert "design-brief.md: MISSING" in r.stdout
    assert "ux-vocabulary.md: MISSING" in r.stdout

def test_detect_reports_present_when_file_exists(tmp_path):
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "design-brief.md").write_text("# Brief\n")
    r = _run("--detect", tmp_path)
    assert "design-brief.md: PRESENT" in r.stdout
