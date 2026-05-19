# UX/UI Agent Skills Repo — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking. **Skill-authoring discipline per `superpowers:writing-skills`** — every SKILL.md is authored against that skill's conventions. The only executable component is the bootstrap scaffolder, which follows strict TDD (one test → one minimal impl → next test; stdlib only; no mocks needed — it touches the real filesystem in a tmp dir).

**Goal:** Build the standalone, distributable 10-skill UX/UI agent skills repository, with a tested idempotent bootstrap scaffolder, and prove it by dog-fooding the full set against Brewing Trade (must reproduce — not regress — the `design-system` / `ux-flow-designer` / `ui-builder` agents' discipline).

**Architecture:** Per `docs/superpowers/specs/2026-05-18-ux-ui-skills-design.md`. A new git repo (NOT inside `brewingtrade/.claude/`). Ten SKILL.md files in three groups (foundation / feature-design / audit-refactor). One Python scaffolder (`bin/bootstrap.py`, stdlib only) invoked by the `bootstrapping-design-context` skill — it detects existing design context in a consuming repo and scaffolds only what's missing, never clobbering. A structural linter (`bin/lint_skills.py`) enforces frontmatter + section conventions across all skills. Verification is three-layered: linter (structural), falsifier scenario per skill (behavioural intent), dog-food run against Brewing Trade (acceptance).

**Tech Stack:** Markdown (SKILL.md, Pocock/superpowers shape: `name`/`description` frontmatter → doctrine → process → red-flag table). Python 3.9+ stdlib only for `bootstrap.py` and `lint_skills.py` (no third-party deps — the repo must install into any client without a dependency burden). pytest for the scaffolder/linter tests. Git.

**Spec:** `docs/superpowers/specs/2026-05-18-ux-ui-skills-design.md` · read it first. It carries the *why* behind every skill's contract below.

**Origin memory:** 2026-05-04 session `0c8f0daf-…` / `aefb870e-…` (all structural decisions); 2026-05-18 decisions (standalone repo, 10-skill v1).

---

## Scope check

One coherent subsystem (a skill repo), not multiple independent subsystems — the 10 skills share the foundation and compose via gates, so a single phased plan is correct. Phasing produces working, testable software at each phase boundary: Phase 1 alone (bootstrap + foundation) is already independently dog-foodable.

---

## File structure

The repo is created at a path Taylor chooses at Task 1 (placeholder below: `$REPO`). Repo name TBD — proposed default `ux-ui-skills`, confirm at Task 1.

**Create (new repo `$REPO`):**

- `README.md` — what this is, install/bootstrap instructions, the 10-skill map, dog-food note
- `LICENSE` — to confirm at Task 1 (proposed: MIT)
- `CONVENTIONS.md` — the skill-authoring conventions every SKILL.md must follow (derived from `superpowers:writing-skills`); the linter enforces these
- `bin/bootstrap.py` — the scaffolder (stdlib only): detect + idempotent no-clobber scaffold
- `bin/lint_skills.py` — structural linter for all SKILL.md files
- `tests/test_bootstrap.py` — pytest for the scaffolder
- `tests/test_lint_skills.py` — pytest for the linter
- `templates/` — files the bootstrap scaffolds into a consuming repo:
  - `templates/design-brief.md.tmpl` — interview-driven brief skeleton (NOT Brewing Trade's content)
  - `templates/design-tokens.md.tmpl`
  - `templates/interaction-system.md.tmpl`
  - `templates/ux-vocabulary.md.tmpl`
  - `templates/flow-doc-convention.md.tmpl`
  - `templates/design-system-steward.agent.md.tmpl`
- `skills/foundation/bootstrapping-design-context/SKILL.md`
- `skills/foundation/grounding-before-designing/SKILL.md`
- `skills/foundation/design-judgment-references/SKILL.md`
- `skills/foundation/design-judgment-references/references/` — bundled reference distillations (Nielsen, Atlassian, Linear Method, Rauno, Atomic Design)
- `skills/feature-design/flow-doc-first/SKILL.md`
- `skills/feature-design/designing-states-not-screens/SKILL.md`
- `skills/feature-design/visual-hierarchy-and-type/SKILL.md`
- `skills/feature-design/interaction-craft/SKILL.md`
- `skills/feature-design/precision-copy-and-formatting/SKILL.md`
- `skills/audit-refactor/grilling-ui/SKILL.md`
- `skills/audit-refactor/anti-slop-audit/SKILL.md`
- `docs/dogfood-acceptance.md` — the Brewing Trade acceptance checklist + recorded result

**Modify (in `brewingtrade`, only at the very end):**
- `docs/superpowers/specs/2026-05-18-ux-ui-skills-design.md` — final status line: `shipped <date>` + link to the repo + dog-food result

**Delete (none).**

---

## Per-skill authoring contract (applies to every `skills/**/SKILL.md` task)

Every skill task follows the same five steps. The *content* differs per skill (specified in each task); the *shape* is invariant:

1. **Write the falsifier first** (TDD-shaped for prose): create `skills/<group>/<name>/ACCEPTANCE.md` containing ONE concrete scenario — an input situation + the specific output/behaviour the skill must produce — phrased so it can fail. This is the skill's reason to exist, written before the doctrine.
2. **Author `SKILL.md`** to satisfy the falsifier, following `CONVENTIONS.md`: YAML frontmatter (`name`, `description` starting with "Use when…"), then doctrine, then a process (numbered or dot-graph), then a red-flag table (rationalisation → reality). No placeholders, no "write good X here".
3. **Run the linter:** `python bin/lint_skills.py skills/<group>/<name>/SKILL.md` — Expected: `PASS`.
4. **Self-check against the falsifier:** re-read ACCEPTANCE.md; confirm the authored doctrine would actually produce that output. If not, fix the doctrine.
5. **Commit:** `git add skills/<group>/<name>/ && git commit -m "feat(skill): <name>"`.

`CONVENTIONS.md` (built in Task 3) is the single source for step 2's rules. Tasks below specify each skill's frontmatter verbatim and its mandatory doctrine points; authoring is then mechanical.

---

## Phase 0 — Repo, conventions, tooling

### Task 1: Create the standalone repo

**Files:** Create `$REPO/README.md`, `$REPO/LICENSE`, `$REPO/.gitignore`

- [ ] **Step 1: Confirm repo name + license + path with Taylor**

Ask (one message): repo name (default `ux-ui-skills`), license (default MIT), parent dir (default `/Users/taylorwinfield/Sites/`). Do not proceed until answered. Set `$REPO` to the chosen absolute path for all later tasks.

- [ ] **Step 2: Init the repo**

```bash
mkdir -p "$REPO" && cd "$REPO" && git init
```

- [ ] **Step 3: Write `README.md`**

Content: one-paragraph what-this-is (standalone UX/UI agent skill set; prevents slop + fiction; portable across repos), a "Bootstrap into a project" section (`python <path>/bin/bootstrap.py <target-repo>`), the 10-skill map (copy the tree from the spec's Architecture section), and a "Dog-fooded against Brewing Trade" line. No TBDs.

- [ ] **Step 4: Write `LICENSE` and `.gitignore`**

`LICENSE`: chosen license full text. `.gitignore`: `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.DS_Store`.

- [ ] **Step 5: Commit**

```bash
git add . && git commit -m "chore: initialise ux-ui-skills repo"
```

### Task 2: Pin the skill-authoring source-of-truth

**Files:** Read-only — `superpowers:writing-skills` skill content.

- [ ] **Step 1: Read `superpowers:writing-skills`**

Invoke the `superpowers:writing-skills` skill and read it fully. Extract its required SKILL.md structure (frontmatter keys, description phrasing rule, doctrine/process/red-flags shape, "rigid vs flexible" labelling). These rules become `CONVENTIONS.md` in Task 3 — do not invent conventions; transcribe and adapt this skill's.

- [ ] **Step 2: No commit** (read-only task; output feeds Task 3).

### Task 3: Author `CONVENTIONS.md` + structural linter (TDD)

**Files:** Create `$REPO/CONVENTIONS.md`, `$REPO/bin/lint_skills.py`, `$REPO/tests/test_lint_skills.py`

- [ ] **Step 1: Write `CONVENTIONS.md`**

Transcribe from Task 2 into a checklist the linter can enforce. Mandatory rules:
- Frontmatter is YAML between `---` fences, with exactly `name` (kebab-case, matches dir name) and `description` (starts with `Use when ` or `Use before ` or `Use after `).
- Body has, in order: `## Doctrine`, `## Process`, `## Red flags` sections (H2, exact titles).
- `## Red flags` contains a Markdown table with header row `| Rationalisation | Reality |`.
- A `<!-- type: rigid -->` or `<!-- type: flexible -->` comment immediately after frontmatter.
- No literal strings `TODO`, `TBD`, `FIXME`, `placeholder` anywhere in the file.
- File ends with a single trailing newline.

- [ ] **Step 2: Write the failing test**

```python
# tests/test_lint_skills.py
import subprocess, sys, textwrap
from pathlib import Path

LINT = Path(__file__).parent.parent / "bin" / "lint_skills.py"

def _run(p): 
    return subprocess.run([sys.executable, str(LINT), str(p)], capture_output=True, text=True)

def test_valid_skill_passes(tmp_path):
    f = tmp_path / "SKILL.md"
    f.write_text(textwrap.dedent('''\
        ---
        name: sample-skill
        description: Use when authoring a sample to prove the linter.
        ---
        <!-- type: rigid -->
        ## Doctrine
        Ground every claim.
        ## Process
        1. Do the thing.
        ## Red flags
        | Rationalisation | Reality |
        |---|---|
        | "It is fine" | It is not. |
    '''))
    r = _run(f)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "PASS" in r.stdout

def test_missing_red_flags_table_fails(tmp_path):
    f = tmp_path / "SKILL.md"
    f.write_text(textwrap.dedent('''\
        ---
        name: bad-skill
        description: Use when proving failure.
        ---
        <!-- type: rigid -->
        ## Doctrine
        x
        ## Process
        1. y
        ## Red flags
        none here
    '''))
    r = _run(f)
    assert r.returncode == 1
    assert "Red flags" in r.stdout

def test_placeholder_token_fails(tmp_path):
    f = tmp_path / "SKILL.md"
    f.write_text(textwrap.dedent('''\
        ---
        name: ph-skill
        description: Use when proving placeholder detection.
        ---
        <!-- type: rigid -->
        ## Doctrine
        TODO
        ## Process
        1. y
        ## Red flags
        | Rationalisation | Reality |
        |---|---|
        | a | b |
    '''))
    r = _run(f)
    assert r.returncode == 1
    assert "placeholder" in r.stdout.lower()
```

- [ ] **Step 3: Run it, verify it fails**

Run: `cd "$REPO" && python -m pytest tests/test_lint_skills.py -v`
Expected: FAIL — `bin/lint_skills.py` does not exist.

- [ ] **Step 4: Implement `bin/lint_skills.py` (stdlib only)**

```python
#!/usr/bin/env python3
"""Structural linter for SKILL.md files. Enforces CONVENTIONS.md. stdlib only."""
import re, sys
from pathlib import Path

PLACEHOLDERS = ("TODO", "TBD", "FIXME", "placeholder")

def lint(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errs: list[str] = []
    fm = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not fm:
        errs.append("Missing YAML frontmatter fenced by ---")
    else:
        body_after_fm = text[fm.end():]
        name_m = re.search(r"^name:\s*([a-z0-9-]+)\s*$", fm.group(1), re.MULTILINE)
        desc_m = re.search(r"^description:\s*(.+?)\s*$", fm.group(1), re.MULTILINE)
        if not name_m:
            errs.append("Frontmatter: missing kebab-case `name`")
        elif name_m.group(1) != path.parent.name:
            errs.append(f"Frontmatter: name '{name_m.group(1)}' != dir '{path.parent.name}'")
        if not desc_m:
            errs.append("Frontmatter: missing `description`")
        elif not re.match(r"Use (when|before|after) ", desc_m.group(1)):
            errs.append("Frontmatter: description must start with 'Use when/before/after '")
        if not re.match(r"\s*<!-- type: (rigid|flexible) -->", body_after_fm):
            errs.append("Missing `<!-- type: rigid|flexible -->` after frontmatter")
    for h in ("## Doctrine", "## Process", "## Red flags"):
        if h not in text:
            errs.append(f"Missing required section: {h}")
    if "## Red flags" in text:
        tail = text.split("## Red flags", 1)[1]
        if "| Rationalisation | Reality |" not in tail:
            errs.append("Red flags: missing '| Rationalisation | Reality |' table header")
    for tok in PLACEHOLDERS:
        if tok in text:
            errs.append(f"Contains placeholder token: {tok}")
    if not text.endswith("\n") or text.endswith("\n\n"):
        errs.append("File must end with exactly one trailing newline")
    return errs

def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("usage: lint_skills.py <SKILL.md> [<SKILL.md> ...]")
        return 2
    failed = False
    for arg in argv[1:]:
        p = Path(arg)
        errs = lint(p)
        if errs:
            failed = True
            print(f"FAIL {p}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"PASS {p}")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
```

- [ ] **Step 5: Run tests, verify pass**

Run: `cd "$REPO" && python -m pytest tests/test_lint_skills.py -v`
Expected: PASS (3 passed).

- [ ] **Step 6: Commit**

```bash
git add CONVENTIONS.md bin/lint_skills.py tests/test_lint_skills.py
git commit -m "feat: skill-authoring conventions + structural linter"
```

---

## Phase 1 — Foundation (bootstrap + grounding + judgment)

### Task 4: Bootstrap scaffolder — detection (TDD)

**Files:** Create `$REPO/bin/bootstrap.py`, `$REPO/tests/test_bootstrap.py`

- [ ] **Step 1: Write the failing test (detection only)**

```python
# tests/test_bootstrap.py
import subprocess, sys
from pathlib import Path

BOOT = Path(__file__).parent.parent / "bin" / "bootstrap.py"
TEMPLATES = Path(__file__).parent.parent / "templates"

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
```

- [ ] **Step 2: Run it, verify it fails**

Run: `cd "$REPO" && python -m pytest tests/test_bootstrap.py -v`
Expected: FAIL — `bin/bootstrap.py` missing.

- [ ] **Step 3: Implement detection in `bin/bootstrap.py`**

```python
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
```

(Note: `scaffold` is implemented in Task 5; reference it now only after Task 5 defines it. For this task, temporarily `def scaffold(target): return 0` so detection tests run; Task 5 replaces it.)

Add the temporary stub directly above `main`:

```python
def scaffold(target: Path) -> int:
    return 0  # replaced in Task 5
```

- [ ] **Step 4: Run tests, verify pass**

Run: `cd "$REPO" && python -m pytest tests/test_bootstrap.py -v`
Expected: PASS (2 passed).

- [ ] **Step 5: Commit**

```bash
git add bin/bootstrap.py tests/test_bootstrap.py
git commit -m "feat(bootstrap): design-context detection"
```

### Task 5: Bootstrap scaffolder — idempotent no-clobber scaffold (TDD)

**Files:** Modify `$REPO/bin/bootstrap.py`; create the six `$REPO/templates/*.tmpl`; extend `$REPO/tests/test_bootstrap.py`

- [ ] **Step 1: Write the six templates**

Each `.tmpl` is an interview-driven skeleton with `<<PROJECT>>`-style angle-bracket prompts and inline guidance — **never Brewing Trade content** (the spec's #1 implementation risk). Minimum required content per template:
- `design-brief.md.tmpl`: sections Product Definition / Users / Brand Attributes (5 max) / Voice / Constraints — each with a one-line instruction telling the agent to interview, not invent.
- `design-tokens.md.tmpl`: empty token tables (spacing, type scale, colour, radius, z-index) with "fill from the project's real CSS, do not invent" header.
- `interaction-system.md.tmpl`: form-validation / loading / destructive-action / empty-state behaviour stubs.
- `ux-vocabulary.md.tmpl`: Primary/Secondary actions + States + Surfaces empty tables with the "checklist before any visual work" header.
- `flow-doc-convention.md.tmpl`: the non-negotiable order (brainstorm → flow doc → review → spec → plan → impl) stated generically.
- `design-system-steward.agent.md.tmpl`: an agent stub whose "before answering" list points at the five scaffolded docs.

- [ ] **Step 2: Write the failing tests (scaffold behaviour)**

```python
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
    assert "created:" not in r2.stdout  # second run creates nothing
```

- [ ] **Step 3: Run, verify fail**

Run: `cd "$REPO" && python -m pytest tests/test_bootstrap.py -v`
Expected: FAIL — `test_scaffold_creates_missing_files` (stub returns 0, creates nothing).

- [ ] **Step 4: Replace the `scaffold` stub**

```python
def scaffold(target: Path) -> int:
    created, skipped = [], []
    for rel, tmpl in SCAFFOLD:
        dest = target / rel
        if dest.exists():
            skipped.append(rel)
            print(f"skipped (exists): {rel}")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text((TEMPLATES_DIR / tmpl).read_text(encoding="utf-8"),
                        encoding="utf-8")
        created.append(rel)
        print(f"created: {rel}")
    print(f"\n{len(created)} created, {len(skipped)} skipped. "
          f"Next: fill the scaffolded docs by interviewing the team — do NOT invent.")
    return 0
```

- [ ] **Step 5: Run tests, verify pass**

Run: `cd "$REPO" && python -m pytest tests/test_bootstrap.py -v`
Expected: PASS (5 passed).

- [ ] **Step 6: Commit**

```bash
git add bin/bootstrap.py templates/ tests/test_bootstrap.py
git commit -m "feat(bootstrap): idempotent no-clobber scaffold + interview-driven templates"
```

### Task 6: Skill — `bootstrapping-design-context`

**Files:** Create `$REPO/skills/foundation/bootstrapping-design-context/ACCEPTANCE.md` and `SKILL.md`

Follow the **Per-skill authoring contract**. Skill-specific content:

- **Frontmatter:** `name: bootstrapping-design-context` · `description: Use before any other UX/UI skill in a repo that has no design context — scaffolds the brief, tokens, interaction system, vocabulary, flow-doc convention, and steward agent, then stops for the human interview.`
- **Type:** rigid.
- **Falsifier (ACCEPTANCE.md):** "Invoked in a repo with no `docs/design-brief.md`. Must run `bin/bootstrap.py`, report created vs skipped, and then HALT with an explicit instruction to interview the team to fill the brief — must NOT auto-fill the brief from training data or another project."
- **Mandatory doctrine points:** (1) this runs once per repo, first; (2) it scaffolds structure, humans supply content; (3) the #1 failure is auto-filling the brief — forbid it explicitly; (4) idempotent/no-clobber, safe to re-run; (5) every downstream skill hard-fails if this hasn't run.
- **Process:** detect → scaffold → report → HALT-for-interview → handoff to `grounding-before-designing`.
- **Red flags:** "I'll just fill the brief from what I know about this domain" → that is the fiction failure this whole repo exists to prevent; "design-brief already sort of exists in the README" → run `--detect`, don't assume.

### Task 7: Skill — `grounding-before-designing`

**Files:** Create `…/foundation/grounding-before-designing/ACCEPTANCE.md` and `SKILL.md`

- **Frontmatter:** `name: grounding-before-designing` · `description: Use before producing any UI — reads the brief, tokens, real component inventory, and production data shapes; bans designing from training data or first principles.`
- **Type:** rigid.
- **Falsifier:** "Asked to design a new screen. Must first read brief + tokens + grep the real component library + check real data population, and must refuse to emit UI until every referenced component/token is verified to exist. A referenced class not found in the real CSS must be flagged as hallucination-or-new-primitive, never silently used."
- **Mandatory doctrine points:** (1) no UI from training data/first principles; (2) every component grepped against real library, every token against real token file, every data shape against real population rates; (3) unknown class ⇒ explicit choice: fix hallucination OR scope as new primitive with its own task; (4) generalises the steward agent's "do not answer from training data" rule portably.
- **Process:** locate context (brief/tokens/components/data) → read → build a verified-vocabulary list → only then design, citing only verified items.
- **Red flags:** "this component probably exists" → grep it; "I'll use a sensible default token value" → there are no default tokens, read the file.

### Task 8: Skill — `design-judgment-references` (+ bundled references)

**Files:** Create `…/foundation/design-judgment-references/ACCEPTANCE.md`, `SKILL.md`, and `references/{nielsen-heuristics,atlassian-systems,linear-method,rauno-craft,atomic-design}.md`

- [ ] **Step 0 (extra, before the standard contract): write the five reference distillations**

Each `references/*.md` is a tight, citable distillation (not a copy):
- `nielsen-heuristics.md`: all 10 with the one-line each from spec obs #1469, plus the note that AI slop most often violates H4/H6/H8.
- `atlassian-systems.md`: systems-thinking, tokens-over-subjective-rules, accessibility-as-foundational, "understand the material" (obs #1470).
- `linear-method.md`: quality-as-recovered-craft; "write issues not user stories"; opinionated defaults; speed as a feature (obs #1468).
- `rauno-craft.md`: motion communicates intent; invisible details; polish through constraint; spatial intelligence (obs #1468).
- `atomic-design.md`: atoms→molecules→organisms→templates→pages; explicitly non-linear mental model; parts↔whole (obs #1468).

- **Frontmatter:** `name: design-judgment-references` · `description: Use when making or defending a UI quality judgment — anchors every critique or decision to a named, real methodology instead of taste.`
- **Type:** flexible (doctrine reference, not a rigid process).
- **Falsifier:** "A reviewer claims a screen 'feels off'. The skill must convert that into a specific cited principle (e.g. Nielsen H8, or Atomic Design templates-vs-pages) from `references/`, with the exact source file named — a finding with no anchor is rejected by this skill."
- **Mandatory doctrine points:** (1) judgments cite a reference, never vibes; (2) the five sources and when each applies; (3) this skill is cited by `grilling-ui` and `anti-slop-audit` — it is the anti-fictitious guardrail at the judgment level.
- **Process:** symptom → match to reference → cite file + principle → state the fix in those terms.
- **Red flags:** "this is obviously bad design" → obvious to whom, under which principle; "I'll cite Nielsen generally" → cite the specific heuristic number.

**Phase 1 exit gate:** `python bin/lint_skills.py skills/foundation/*/SKILL.md` → all PASS. Phase 1 is independently dog-foodable (bootstrap + ground + judge).

---

## Phase 2 — Feature-design track

### Task 9: Skill — `flow-doc-first`

- **Frontmatter:** `name: flow-doc-first` · `description: Use when any user-facing UI is requested — forces a reviewable flow-doc artifact (real styles, real-shape content, all states) before any production code.`
- **Type:** rigid.
- **Falsifier:** "Asked to 'just add the button to the template'. The skill must refuse to touch production templates until a flow doc exists and has been reviewed — and must produce the flow doc with real styles + realistic data + every state, not a sketch."
- **Doctrine points:** (1) non-negotiable order brainstorm → flow doc → human review → spec → plan → impl; (2) flow doc uses the consuming repo's real styles + real-shape data (never lorem); (3) it gates the handoff to implementation, it does not perform implementation; (4) born from the class of bug where unseen UI shipped — state that as the why.
- **Process / Red flags:** per contract; red flag: "it's a tiny change, skip the flow doc" → tiny visual changes are exactly where unseen regressions ship.

### Task 10: Skill — `designing-states-not-screens`

- **Frontmatter:** `name: designing-states-not-screens` · `description: Use when designing any view — requires every state (empty, loading, partial, error, edge, first-run, returning, offline) to be designed, not just the populated happy path.`
- **Type:** rigid.
- **Falsifier:** "Given a list view design that only shows populated rows. The skill must reject it as incomplete and enumerate each missing state, treating empty as onboarding (Notion lesson), and must hand off copy/formatting of those states to `precision-copy-and-formatting`."
- **Doctrine points:** (1) the state inventory list; (2) empty = onboarding, not blank; (3) maps to Nielsen H1 (cite via `design-judgment-references`); (4) ownership boundary: this skill owns *which states exist*, `precision-copy-and-formatting` owns *what they say*.
- **Red flags:** "happy path is enough for v1" → the missing states are where users actually live.

### Task 11: Skill — `visual-hierarchy-and-type`

- **Frontmatter:** `name: visual-hierarchy-and-type` · `description: Use when laying out any screen — drives type scale, weight/size/colour as hierarchy, optical alignment, spacing rhythm, density and contrast discipline.`
- **Type:** flexible.
- **Falsifier:** "Given a screen where everything is the same size/weight. The skill must produce a specific hierarchy plan (what reads first/second/third and via which signal), tied to the consuming repo's real type/spacing tokens — not invented sizes."
- **Doctrine points:** (1) hierarchy is a designed signal, not an accident; (2) scale/weight/colour/space as the levers; (3) density control (Notion) + contrast discipline (Vercel/dark-mode); (4) must use real tokens (defers to `grounding-before-designing`); (5) absence of hierarchy is the most common silent slop tell.
- **Red flags:** "I'll bold the important bits" → bold is one lever of five, state the full plan.

### Task 12: Skill — `interaction-craft`

- **Frontmatter:** `name: interaction-craft` · `description: Use when a UI has motion, transitions, or perceived-latency surface — enforces motion-communicates-intent, perceived performance, deliberate optimistic/pessimistic choice, focus and keyboard paths.`
- **Type:** flexible.
- **Falsifier:** "Given a form submit with a spinner. The skill must specify the interaction model (optimistic vs pessimistic + why), the focus move, the keyboard path, and motion that signals intent — not 'add a loading spinner'."
- **Doctrine points:** (1) motion communicates intent, never decoration (cite Rauno); (2) perceived > raw performance; (3) optimistic vs pessimistic is a deliberate choice; (4) focus + keyboard are first-class; (5) restraint (Vercel/Geist).
- **Red flags:** "add a nice animation" → what does it communicate; if nothing, cut it.

### Task 13: Skill — `precision-copy-and-formatting`

- **Frontmatter:** `name: precision-copy-and-formatting` · `description: Use when a UI contains any text, number, money, date, or destructive action — enforces documentation-grade microcopy, teaching error messages, locale-correct formatting, and proportional confirmation.`
- **Type:** rigid.
- **Falsifier:** "Given the copy 'Oops! Something went wrong 😬' and a price '12.5'. The skill must rewrite the error to `[What's wrong]. [What to do].`, format the money locale-correctly with currency, and require a confirmation step proportional to blast radius for any destructive action present."
- **Doctrine points:** (1) no marketing-speak / no fake cheerfulness; (2) error structure `[What's wrong]. [What to do].`; (3) money/number/date/quantity formatting is locale-aware and exact (generalise the djmoney bug class); (4) destructive-action confirmation proportional to blast radius; (5) owns text/format wherever it appears; state inventory is `designing-states-not-screens`'s job.
- **Red flags:** "the copy is fine, it's friendly" → friendly ≠ clear; apply the structure.

**Phase 2 exit gate:** `python bin/lint_skills.py skills/feature-design/*/SKILL.md` → all PASS.

---

## Phase 3 — Audit-refactor track

### Task 14: Skill — `grilling-ui`

- **Frontmatter:** `name: grilling-ui` · `description: Use when auditing existing UI, a flow doc, or templates — deep interrogative critique that produces ranked, principle-anchored, fix-bearing findings.`
- **Type:** rigid.
- **Falsifier:** "Pointed at an existing flow doc. Must output findings ranked Blocking/Should/Consider, each tied to a specific cited principle (via `design-judgment-references`) or a concrete brief/token violation, each with the fix — and must reject its own finding if it has no anchor (no 'feels cluttered' without H8)."
- **Doctrine points:** (1) Matt Pocock grill-with-docs depth — really get in there, never surface-level (state this as the quality bar); (2) every finding anchored to a cited principle or concrete brief/token violation; (3) ranked Blocking/Should/Consider; (4) every finding carries its fix; (5) requires `grounding-before-designing` to have run.
- **Process:** ground → interrogate against brief+tokens+references+`anti-slop-audit` → rank → anchor → fix → report.
- **Red flags:** "looks mostly fine" → you have not grilled, you have glanced; "this could be cleaner" → unanchored, reject and re-derive.

### Task 15: Skill — `anti-slop-audit`

- **Frontmatter:** `name: anti-slop-audit` · `description: Use when checking UI for generic/AI-slop tells — runs an executable checklist; callable standalone as a fast pre-PR check or as a sub-routine of grilling-ui.`
- **Type:** rigid.
- **Falsifier:** "Given a centered, single-weight screen with lorem ipsum, no empty state, hover-only actions, and an invented `.btn-primary` class. The skill must flag every one of those against its checklist with the Nielsen H4/H6/H8 cross-reference, and pass cleanly on a screen that has none."
- **Doctrine points:** (1) the explicit checklist (framework-default look, no hierarchy, centered-everything, lorem/unrealistic data, missing empty/error states, hover-only, off-scale spacing, invented tokens/classes, marketing-speak, no loading affordance, cross-surface inconsistency); (2) cross-reference Nielsen H4/H6/H8 via `design-judgment-references`; (3) two modes: standalone fast check vs `grilling-ui` sub-routine.
- **Red flags:** "it passes vibes" → run the checklist item by item, vibes are not the check.

**Phase 3 exit gate:** `python bin/lint_skills.py skills/**/SKILL.md` → all 10 PASS.

---

## Phase 4 — Dog-food acceptance + ship

### Task 16: Dog-food the full set against Brewing Trade

**Files:** Create `$REPO/docs/dogfood-acceptance.md`

- [ ] **Step 1: Install the repo into Brewing Trade (consumer mode)**

From Brewing Trade, run the repo's bootstrap against a throwaway copy path first to confirm no-clobber, then against the real repo:
Run: `python "$REPO/bin/bootstrap.py" --detect /Users/taylorwinfield/Sites/brewingtrade`
Expected: every item `PRESENT` (Brewing Trade already has brief/tokens/vocabulary) — proving no-clobber is the correct behaviour here, not scaffolding over the existing system.

- [ ] **Step 2: Run the acceptance scenarios**

For each of the three checks, record input + output in `docs/dogfood-acceptance.md`:
1. **grounding** — ask for a new Brewing Trade screen; confirm `grounding-before-designing` reads `design-brief.md`/`lupulin-system.md` and refuses invented `.lp-*` classes (the exact bug class from the 2026-04-25 postmortems).
2. **grill** — point `grilling-ui` at an existing `docs/flows/*.html`; confirm findings are ranked + principle-anchored and overlap materially with what `frontend-reviewer`/`design-system` agents would flag (no regression vs the bespoke agents).
3. **states** — give `designing-states-not-screens` a populated-only list mock; confirm it enumerates the same states the `ux-flow-designer` agent's "show all states" rule requires.

- [ ] **Step 3: Pass/fail the acceptance test**

Acceptance = all three reproduce (not regress) the bespoke agents' discipline. Record verdict in `docs/dogfood-acceptance.md`. If any fails, the relevant skill's doctrine is the bug — fix that SKILL.md, re-lint, re-run. Do not proceed to Task 17 until all three pass.

- [ ] **Step 4: Commit**

```bash
cd "$REPO" && git add docs/dogfood-acceptance.md && git commit -m "test: Brewing Trade dog-food acceptance — all three scenarios pass"
```

### Task 17: Close the loop in Brewing Trade

**Files:** Modify `/Users/taylorwinfield/Sites/brewingtrade/docs/superpowers/specs/2026-05-18-ux-ui-skills-design.md`

- [ ] **Step 1: Update the spec status line**

Change `**Status:**` to `shipped <date> — standalone repo at <repo url/path>; dog-food acceptance passed (see repo docs/dogfood-acceptance.md). 10 skills.` Add a one-line audit-log entry at the bottom.

- [ ] **Step 2: Commit (in brewingtrade)**

```bash
cd /Users/taylorwinfield/Sites/brewingtrade
git add docs/superpowers/specs/2026-05-18-ux-ui-skills-design.md
git commit -m "docs(spec): ux-ui-skills shipped — dog-food acceptance passed"
```

---

## Self-review (writing-plans checklist)

**1. Spec coverage:**
- 10-skill catalogue → Tasks 6,7,8,9,10,11,12,13,14,15 (one per skill) ✅
- Bootstrap step (B+C, idempotent, no-clobber, interview-driven) → Tasks 4,5 + templates; #1 risk (no auto-fill) encoded as Task 6 falsifier + red flag ✅
- Standalone repo from day 1 → Task 1 ✅
- Two-pronged structure → Phase 2 (feature-design) / Phase 3 (audit-refactor) directory split ✅
- Anti-slop guardrail → Task 15; anti-fictitious at data level → Task 7; at judgment level → Task 8 ✅
- Grill-with-docs critique depth → Task 14 doctrine point 1 + falsifier ✅
- Reference foundation (Nielsen/Atlassian/Linear/Rauno/Atomic) → Task 8 Step 0 bundled `references/` ✅
- Skill gates (bootstrap-first, grounding precondition, grill must cite references) → encoded in each skill's doctrine points + Phase exit gates ✅
- Dog-food = v1 acceptance test (reproduce not regress the 3 agents) → Task 16 ✅
- Validation alignment (Stripe → Task 13, Vercel/Linear type → Task 11) ✅
No gaps.

**2. Placeholder scan:** `$REPO` and repo-name/license are intentional Task-1 parameters, resolved before any later task runs — not placeholders in the prohibited sense (they're inputs, gated at Step 1). Skill doctrine is specified as concrete mandatory points + verbatim frontmatter + a falsifier each, not "write good doctrine" — authoring is mechanical. No prohibited placeholders.

**3. Type consistency:** `scaffold(target: Path) -> int` and `detect(target) -> list[tuple[str,bool]]` and `SCAFFOLD`/`TEMPLATES_DIR` are defined in Task 4 and reused unchanged in Task 5. `lint(path) -> list[str]` / `main(argv) -> int` consistent in Task 3. `bin/bootstrap.py --detect <target>` invocation form is identical in Tasks 4, 5, and 16. Linter invocation `python bin/lint_skills.py <path>` identical across all phase gates. Consistent.

One fix applied during review: Task 4's argparse was simplified to a robust `--detect in argv` check (mixed argparse + manual parsing would have been a bug); the test invocations in Tasks 4/16 use `--detect <target>` and the bare `<target>` form, both handled.

---

## Execution handoff

Plan complete and saved to `docs/superpowers/plans/2026-05-18-ux-ui-skills-repo.md`.
