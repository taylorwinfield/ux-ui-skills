#!/usr/bin/env python3
"""Bootstrap design context into a consuming repo. Idempotent, no-clobber. stdlib only."""
import sys
from pathlib import Path

# (relative target path, template filename)
SCAFFOLD = [
    ("docs/design-brief.md", "design-brief.md.tmpl"),
    ("docs/design-tokens.md", "design-tokens.md.tmpl"),
    ("docs/interaction-system.md", "interaction-system.md.tmpl"),
    ("docs/ux-vocabulary.md", "ux-vocabulary.md.tmpl"),
    ("docs/flow-doc-convention.md", "flow-doc-convention.md.tmpl"),
    (".claude/agents/design-system-steward.md", "design-system-steward.agent.md.tmpl"),
]
TEMPLATES_DIR = Path(__file__).parent.parent / "templates"

def detect(target: Path) -> list[tuple[str, bool]]:
    return [(rel, (target / rel).exists()) for rel, _ in SCAFFOLD]

def scaffold(target: Path) -> int:
    created, skipped = [], []
    for rel, tmpl in SCAFFOLD:
        src = TEMPLATES_DIR / tmpl
        if not src.exists():
            print(f"error: missing template {tmpl}")
            return 1
        dest = target / rel
        if dest.exists():
            skipped.append(rel)
            print(f"skipped (exists): {rel}")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
        created.append(rel)
        print(f"created: {rel}")
    print(f"\n{len(created)} created, {len(skipped)} skipped. "
          f"Next: fill the scaffolded docs by interviewing the team — do NOT invent.")
    return 0

def main(argv: list[str]) -> int:
    # argv excludes the program name. Supports `--detect <target>` and `<target>`.
    detect_only = "--detect" in argv
    positionals = [a for a in argv if not a.startswith("--")]
    if not positionals:
        print("usage: bootstrap.py [--detect] <target-repo>")
        return 2
    target = Path(positionals[-1])
    if detect_only:
        for rel, present in detect(target):
            print(f"{rel.split('/')[-1]}: {'PRESENT' if present else 'MISSING'}")
        return 0
    return scaffold(target)

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
