import importlib.util
import subprocess, sys
from pathlib import Path

BOOT = Path(__file__).parent.parent / "bin" / "bootstrap.py"


def _load_bootstrap():
    spec = importlib.util.spec_from_file_location("bootstrap", BOOT)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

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


def test_scaffold_creates_missing_files(tmp_path):
    r = _run(tmp_path)
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "docs" / "design-brief.md").exists()
    assert (tmp_path / ".claude" / "agents" / "design-system-steward.md").exists()


def test_scaffold_does_not_clobber_existing(tmp_path):
    brief = tmp_path / "docs" / "design-brief.md"
    brief.parent.mkdir(parents=True)
    brief.write_text("ORIGINAL\n")
    r = _run(tmp_path)
    assert brief.read_text() == "ORIGINAL\n"
    assert "skipped (exists): docs/design-brief.md" in r.stdout


def test_scaffold_is_idempotent(tmp_path):
    _run(tmp_path)
    r2 = _run(tmp_path)
    assert r2.returncode == 0
    assert "created:" not in r2.stdout
    assert "skipped (exists):" in r2.stdout


def test_scaffold_errors_on_missing_template(tmp_path, monkeypatch):
    m = _load_bootstrap()
    monkeypatch.setattr(m, "TEMPLATES_DIR", tmp_path / "no_templates")
    rc = m.scaffold(tmp_path / "target")
    assert rc == 1
